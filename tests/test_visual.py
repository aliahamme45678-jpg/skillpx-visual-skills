"""Run with python -m unittest discover -s tests. No account or external network."""
import contextlib
import io
import json
from pathlib import Path
import re
import secrets
import shlex
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import Request

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import visual


class Workflows(unittest.TestCase):
    def test_spoken_briefs_and_guide_commands(self):
        guides = visual.catalog()
        for name, guide in guides.items():
            if guide["Input"] == "inspect":
                continue
            md = (visual.ROOT / guide["path"]).read_text(encoding="utf-8")
            command = re.search(r"```bash\n([^\n]+)", md).group(1)
            args = shlex.split(command)[2:]
            self.assertEqual(visual.main(args)["workflow"], name)
            self.assertEqual(visual.select(guides, None, args[args.index("--brief") + 1]), name)
        test = visual.main(["--brief", "反推这张白底商品图的提示词"])
        self.assertEqual(test["task"], "inspect")
        self.assertEqual(visual.main(["--brief", "把背景改成白色", "--ref", "a.png",
                                     "--mode", "prompt"])["workflow"], "white-sweep")

    def test_every_guide_in_all_modes(self):
        guides = visual.catalog()
        self.assertEqual(len(guides), 27)
        index = (visual.ROOT / "SKILL.md").read_text(encoding="utf8")
        for name, row in guides.items():
            with self.subTest(name=name):
                self.assertIn("(" + row["path"] + ")", index)
                for title in row["Match"].split(" | ")[:2]:
                    self.assertEqual(visual.select(guides, None, title), name)
                args = [name, "--brief", "A studio shot in side light"]
                if row["Input"] == "inspect":
                    args.append("--recreate")
                if row["Input"] in ("edit", "pair"):
                    args.extend(["--ref", "https://example.org/subject.png"])
                if row["Input"] == "pair":
                    args.extend(["--ref", "https://example.org/material.png"])
                plan = visual.main(args)
                self.assertFalse(plan["sent"])
                expected = "edits" if "--ref" in args else "generations"
                self.assertTrue(plan["endpoint"].endswith("/" + expected))
                mcp = visual.main(args + ["--mode", "mcp"])
                native = visual.main(args + ["--mode", "prompt"])
                self.assertEqual(mcp["arguments"]["prompt"], native["prompt"])
                self.assertEqual(native["prompt"], plan["prompt"])
                self.assertEqual(mcp["arguments"]["count"], 1)

    def test_conflicts_stop_before_charge(self):
        for args in [
            ["--brief", "白底商品图和海报设计"],
            ["--brief", "something else"],
            ["prompt-reconstruction", "--brief", "inspect only"],
            ["virtual-try-on", "--brief", "dress", "--ref", "one.png"],
            ["logo-design", "--brief", "bookshop", "--mode", "prompt"],
            ["logo-design", "--brief", "bookshop", "--mode", "mcp"],
            ["logo-design", "--brief", "bookshop", "--tier", "8K"],
            ["logo-design", "--brief", "bookshop", "--base-url", "http://example.org/v1"],
        ]:
            with self.subTest(args=args), self.assertRaises(ValueError), patch.object(
                    visual, "send", side_effect=AssertionError):
                visual.main(args + ["--run"])

    def test_reference_roles_and_analysis(self):
        result = visual.main(["--brief", "反推提示词", "--ref", "photo.png"])
        self.assertEqual(result["task"], "inspect")
        self.assertNotIn("endpoint", result)
        item = visual.main(["white-sweep", "--brief", "illustrative mug", "--concept"])
        self.assertTrue(item["endpoint"].endswith("/generations"))
        args = ["fabric-swap", "--brief", "linen", "--ref", "https://example.org/a.png",
                "--ref", "https://example.org/b.png"]
        mcp = visual.main(args + ["--mode", "mcp"])
        self.assertEqual(mcp["arguments"]["reference_images"], [args[4], args[6]])
        with self.assertRaises(ValueError):
            visual.main(args[:-1] + ["local.png"])

    def test_upload_identity_and_file_bounds(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder) / "photo.png"
            opts = ["white-sweep", "--brief", "camera", "--ref"]
            p.write_bytes(b"\x89PNG\r\n\x1a\nheader")
            one = visual.main(opts + [str(p)])
            p = p.rename(p.with_name("renamed.png"))
            two = visual.main(opts + [str(p)])
            self.assertEqual(one["idempotency_key"], two["idempotency_key"])
            p.write_bytes(p.read_bytes() + b"x")
            self.assertNotEqual(one["idempotency_key"], visual.main(opts + [str(p)])["idempotency_key"])
            p.write_bytes(b"not an image")
            with self.assertRaises(ValueError):
                visual.main(opts + [str(p)])
            with p.open("wb") as f:
                f.truncate(15 * visual.MIB + 1)
            with self.assertRaises(ValueError):
                visual.main(opts + [str(p)])


class Transport(unittest.TestCase):
    def setUp(self):
        self.env = patch.dict(visual.os.environ, {"SKILLPX_API_KEY": secrets.token_hex(8)}, clear=True)
        self.env.start()
        self.addCleanup(self.env.stop)
        factory = patch.object(visual.request, "build_opener")
        self.opener = factory.start().return_value.open
        self.addCleanup(factory.stop)

    def send(self, args):
        self.opener.return_value = io.BytesIO(b'{"data":[{"url":"https://example.org/result.png"}]}')
        with contextlib.redirect_stderr(io.StringIO()):
            r = visual.main(args + ["--run"])
        self.assertEqual(r["url"], "https://example.org/result.png")
        self.opener.assert_called_once()
        self.assertEqual(self.opener.call_args.kwargs["timeout"], 180)
        req = self.opener.call_args.args[0]
        self.assertEqual(req.get_header("Idempotency-key"), r["idempotency_key"])
        return req

    def test_generation_8k(self):
        req = self.send(["poster-design", "--brief", "dunes", "--model", "nano-banana-3",
                         "--tier", "8K", "--ratio", "1:1"])
        self.assertEqual(req.full_url, visual.BASE + "/images/generations")
        data = json.loads(req.data)
        self.assertEqual((data["n"], data["size"], data["response_format"]), (1, "8192x8192", "url"))

    def test_public_edit(self):
        url = "https://example.org/pack.jpg"
        req = self.send(["white-sweep", "--brief", "glass", "--ref", url])
        self.assertEqual(req.full_url, visual.BASE + "/images/edits")
        self.assertEqual(json.loads(req.data)["image_url"], url)

    def test_multipart(self):
        with tempfile.TemporaryDirectory() as folder:
            photo = Path(folder) / "private-name.jpg"
            photo.write_bytes(b"\xff\xd8\xffsample")
            req = self.send(["virtual-try-on", "--brief", "fit", "--ref", str(photo), "--ref", str(photo)])
            self.assertTrue(req.full_url.endswith("/edits"))
            boundary = req.get_header("Content-type").split("boundary=")[1].encode()
            self.assertTrue(req.data.endswith(b"--" + boundary + b"--\r\n"))
            self.assertEqual(req.data.count(b'name="image[]"'), 2)
            self.assertNotIn(b"private-name", req.data)

    def test_provider_key_isolation(self):
        args = ["logo-design", "--brief", "wave", "--base-url", "https://example.org/v1"]
        with self.assertRaises(ValueError):
            visual.main(args + ["--run"])
        self.opener.assert_not_called()
        alternate = secrets.token_hex(8)
        with patch.dict(visual.os.environ, OPENAI_API_KEY=alternate):
            req = self.send(args)
        self.assertEqual(req.get_header("Authorization"), "Bearer " + alternate)
        self.assertNotIn("response_format", json.loads(req.data))
        self.assertIsNone(visual.NoRedirect().redirect_request(Request(visual.BASE), None, 307, "", {}, "https://example.org"))

    def test_duplicate_not_retried(self):
        self.opener.side_effect = HTTPError(visual.BASE, 409, "duplicate", {}, None)
        with self.assertRaises(HTTPError), contextlib.redirect_stderr(io.StringIO()):
            visual.main(["poster-design", "--brief", "night market", "--run"])
        self.opener.assert_called_once()

    def test_base64_saved_once(self):
        self.opener.return_value = io.BytesIO(b'{"data":[{"b64_json":"YWJj"}]}')
        with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stderr(io.StringIO()):
            out = Path(folder) / "result.bin"
            args = ["avatar-design", "--brief", "owl", "--output", str(out), "--run"]
            visual.main(args)
            self.assertEqual(out.read_bytes(), b"abc")
            with self.assertRaises(ValueError):
                visual.main(args)
            self.opener.assert_called_once()
