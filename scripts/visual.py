#!/usr/bin/env python3
"""Plan one SkillPX shot. Only --run makes a request. Python 3.10+, stdlib."""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import sys
from urllib import error, parse, request

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://api.skillpx.com/v1"
PIXELS = {"1K": 1024, "2K": 2048, "4K": 4096, "8K": 8192}
MIB = 1024 * 1024


def catalog():
    records = {}
    for path in sorted(ROOT.glob("*/*/SKILL.md")):
        md = path.read_text(encoding="utf-8")
        fields = dict(re.findall(r"^- (\w+): (.+)$", md, re.M))
        fields["check"] = md.split("## 交付检查\n\n")[1].split("\n")[0]
        fields["conflict"] = md.split("## 冲突处理\n\n")[1].split("\n")[0]
        fields["path"] = path.relative_to(ROOT).as_posix()
        records[path.parent.name] = fields
    return records


def select(records, name, brief):
    if name:
        if name not in records:
            raise ValueError("Unknown workflow. Try --list.")
        return name
    # Explicit aliases only. Never guess a paid route from a tie.
    def normalize(text):
        return " ".join(text.casefold().split())

    text = normalize(brief)
    matches = [slug for slug, info in records.items()
               if any(all(normalize(part) in text for part in cue.split(" & "))
                      for cue in info["Match"].split(" | "))]
    if "prompt-reconstruction" in matches:
        return "prompt-reconstruction"
    if len(matches) != 1:
        raise ValueError("Choose a workflow explicitly: " + (", ".join(matches) or "see --list"))
    return matches[0]


def origin(url):
    url = url.rstrip("/")
    parts = parse.urlsplit(url)
    local = parts.hostname in {"127.0.0.1", "localhost", "::1"}
    if (not parts.hostname or parts.username is not None or parts.query or parts.fragment
            or "\\" in url or any(c.isspace() for c in url)
            or not (parts.scheme == "https" or (local and parts.scheme == "http"))):
        raise ValueError("Use an HTTPS base URL without credentials or a local test server.")
    return url


def frame_size(ratio, tier):
    x, y = map(int, ratio.split(":"))
    edge = PIXELS[tier]
    return f"{edge * x // max(x,y)}x{edge * y // max(x,y)}"


def file_form(params, refs, fingerprint):
    boundary = secrets.token_hex(24)
    body = bytearray()
    field = "image" if len(refs) == 1 else "image[]"
    for name, value in params.items():
        body.extend((f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"'
                     f'\r\n\r\n{value}\r\n').encode())
    for i, ref in enumerate(refs):
        path = Path(ref)
        if not path.is_file() or not 0 < path.stat().st_size <= 15 * MIB:
            raise ValueError(f"Check reference {i+1}. Use a nonempty file up to 15 MiB.")
        with path.open("rb") as src:
            data = src.read(15 * MIB + 1)
        if len(data) > 15 * MIB:
            raise ValueError("File too large.")
        fingerprint.update(hashlib.sha256(data).digest())
        if data.startswith(b"\x89PNG\r\n\x1a\n"):
            kind = "png"
        elif data.startswith(b"\xff\xd8\xff"):
            kind = "jpeg"
        elif data[:4] == b"RIFF" and data[8:12] == b"WEBP":
            kind = "webp"
        else:
            raise ValueError(f"Reference {i+1} must be PNG, JPEG or WebP.")
        header = (f'--{boundary}\r\nContent-Disposition: form-data; name="{field}"; '
                  f'filename="ref{i+1}.{kind}"\r\nContent-Type: image/{kind}\r\n\r\n')
        if len(body) + len(data) + len(header) + 64 > 64 * MIB:
            raise ValueError("The upload exceeds 64 MiB.")
        body.extend(header.encode())
        body.extend(data)
        body.extend(b"\r\n")
    body.extend(f"--{boundary}--\r\n".encode())
    return bytes(body), "multipart/form-data; boundary=" + boundary


def encode(params, refs, remote, fingerprint):
    if refs and not remote:
        return file_form(params, refs, fingerprint)
    if refs:
        params = dict(params, **({"image_url": refs[0]} if len(refs) == 1 else {"images": refs}))
    return json.dumps(params, ensure_ascii=False).encode(), "application/json"


class NoRedirect(request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def send(endpoint, data, mime, key, job, output):
    if output and output.exists():
        raise ValueError("Output already exists. Choose a new file.")
    req = request.Request(endpoint, data=data, headers={
        "Authorization": "Bearer " + key, "Content-Type": mime,
        "Idempotency-Key": job, "Accept": "application/json",
    })
    print("Idempotency-Key: " + job, file=sys.stderr, flush=True)
    with request.build_opener(NoRedirect).open(req, timeout=180) as response:
        item = json.load(response)["data"][0]
    if item.get("url"):
        return {"url": item["url"], "idempotency_key": job}
    path = output or Path("image-" + secrets.token_hex(6) + ".bin")
    binary = base64.b64decode(item["b64_json"], validate=True)
    if not binary:
        raise ValueError("Empty image. Check the job before resubmitting.")
    with path.open("xb") as dest:
        dest.write(binary)
    return {"file": str(path), "idempotency_key": job}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workflow", nargs="?", help="slug from --list, or match --brief")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--brief", default="", help="approved brief or reconstructed prompt")
    parser.add_argument("--ref", action="append", default=[], help="PNG/JPEG/WebP or public HTTPS URL, repeat in order")
    parser.add_argument("--concept", action="store_true", help="allow a described substitute for missing references")
    parser.add_argument("--recreate", action="store_true", help="render a reviewed reverse prompt")
    parser.add_argument("--mode", choices=["api", "mcp", "prompt"], default="api")
    parser.add_argument("--base-url", default=BASE)
    parser.add_argument("--model", default="image-2.6")
    parser.add_argument("--tier", choices=PIXELS, default="1K")
    parser.add_argument("--ratio", choices=["1:1", "3:4", "4:3", "16:9", "9:16"])
    parser.add_argument("--size", help="exact WxH for another API")
    parser.add_argument("--idempotency-key", help="one stable key per intended output")
    parser.add_argument("--output", type=Path, help="save base64 results here. URL results are printed")
    parser.add_argument("--run", action="store_true", help="send one billable API request")
    a = parser.parse_args(argv)
    records = catalog()
    if a.list:
        return {k: v["Match"].split(" | ")[:2] for k, v in records.items()}
    name = select(records, a.workflow, a.brief)
    s = records[name]
    if a.run and a.mode != "api":
        raise ValueError("Only API mode accepts --run. Hand other plans to your agent.")
    if a.base_url != BASE and a.mode != "api":
        raise ValueError("--base-url applies to API mode only.")
    plan = {"workflow": name, "guide": s["path"], "check": s["check"], "conflict": s["conflict"]}
    if s["Input"] == "inspect" and not a.recreate:
        if a.run:
            raise ValueError("Analyze the source in a vision agent first. Use --recreate with a reviewed prompt.")
        return dict(plan, task="inspect", reference_count=len(a.ref),
                    instructions=s["Preserve"] + " " + s["Direction"], brief=a.brief)
    if a.recreate and s["Input"] != "inspect":
        raise ValueError("--recreate belongs to prompt-reconstruction only.")
    if not a.brief.strip():
        raise ValueError("Supply --brief with the subject and approved change.")
    need = {"pair": 2, "edit": 1}.get(s["Input"], 0)
    if len(a.ref) < need and not a.concept:
        raise ValueError(f"Supply {need} reference(s) in guide order or explicitly allow --concept.")
    if len(a.ref) > 6:
        raise ValueError("At most six references per job.")
    remote = any("://" in r for r in a.ref)
    if remote:
        for r in a.ref:
            u = parse.urlsplit(r)
            if u.scheme != "https" or not u.hostname or u.username is not None:
                raise ValueError("Use all local files or all public HTTPS URLs without credentials.")
    ratio = a.ratio or s["Frame"]
    if a.size and (a.mode == "mcp" or a.ratio or a.tier != "1K"
                   or not re.fullmatch(r"[1-9]\d{1,4}x[1-9]\d{1,4}", a.size)):
        raise ValueError("Use --size WxH alone, or --tier and --ratio.")
    size = a.size or frame_size(ratio, a.tier)
    prompt = a.brief.strip()
    if not a.recreate:
        preserve = s["Preserve"] if len(a.ref) >= need else "Illustrative concept. Omitted references are described in the brief."
        prompt = "\n".join(["Brief: " + prompt, "Preserve: " + preserve,
                            "Art direction: " + s["Direction"],
                            "Respect explicit changes in the brief. Exclude unrequested text, marks and objects."])
    plan.update(prompt=prompt, size=size, reference_count=len(a.ref))
    if a.mode == "prompt":
        return dict(plan, task="edit" if a.ref else "generate")
    base = origin(a.base_url)
    if base == BASE and a.model == "image-2.6" and max(map(int, size.split("x"))) > 1024:
        raise ValueError("Image 2.6 is 1K. Choose a supported model for larger frames.")
    if base == BASE and a.tier == "8K" and a.model != "nano-banana-3":
        raise ValueError("Select nano-banana-3 for 8K.")
    if a.mode == "mcp":
        if a.ref and not remote:
            raise ValueError("Use an approved public URL for MCP, or upload the local file via API mode.")
        args = dict(model=a.model, prompt=prompt, aspect_ratio=ratio, resolution=a.tier, count=1)
        if a.ref:
            args["reference_images"] = a.ref
        return dict(plan, tool="generate_image", arguments=args)
    endpoint = base + ("/images/edits" if a.ref else "/images/generations")
    params = dict(model=a.model, prompt=prompt, size=size, n=1)
    if base == BASE:
        params["response_format"] = "url"
    # Hash the same bytes we upload. Renaming an input should not produce a new job.
    identity = [endpoint, params, a.ref if remote else []]
    fingerprint = hashlib.sha256(json.dumps(identity, sort_keys=True).encode())
    data, mime = encode(params, a.ref, remote, fingerprint)
    job = a.idempotency_key or fingerprint.hexdigest()
    if not re.fullmatch(r"[a-zA-Z0-9_.:-]{1,128}", job):
        raise ValueError("Use a 1–128 character alphanumeric job key with . _ : - only.")
    variable = "SKILLPX_API_KEY" if base == BASE else "OPENAI_API_KEY"
    if not a.run:
        return dict(plan, endpoint=endpoint, key_env=variable, idempotency_key=job, sent=False)
    key = os.environ.get(variable)
    if not key:
        raise ValueError("Set " + variable + " in the environment.")
    return send(endpoint, data, mime, key, job, a.output)


if __name__ == "__main__":
    try:
        print(json.dumps(main(), ensure_ascii=False, indent=2))
    except error.HTTPError as exc:
        sys.exit(f"HTTP {exc.code}. No retry. Check inputs, budget and usage before resubmitting.")
    except (ValueError, OSError, KeyError, TypeError, IndexError) as exc:
        sys.exit(str(exc) if type(exc) is ValueError else
                 f"{type(exc).__name__}. Check local files and job status. No automatic retry.")
