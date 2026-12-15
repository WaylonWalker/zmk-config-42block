"""Local configurator API contract; fake native renderer, no executable required."""
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch

CAD = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("configurator_server", CAD / "configurator/serve.py")
server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server)


class ConfiguratorServer(unittest.TestCase):
    def setUp(self):
        self.params = json.loads(server.DEFAULT.read_text())

    def test_rejects_arbitrary_source_and_bad_kind(self):
        for payload in (
            {"kind": "standard", "parameters": self.params, "source": "malicious"},
            {"kind": "../other", "parameters": self.params},
            {"kind": "standard", "parameters": {}},
        ):
            with patch.object(server, "sculta_binary") as binary:
                with self.assertRaises(ValueError):
                    server.build_candidate(payload)
                binary.assert_not_called()

    def test_strict_build_returns_real_outputs_from_runner(self):
        def fake_run(command, **kwargs):
            self.assertIn("--strict", command)
            self.assertEqual(kwargs["timeout"], server.BUILD_TIMEOUT)
            self.assertTrue(Path(command[-1]).is_file())
            Path(command[command.index("--out")+1]).write_bytes(b"glTF")
            Path(command[command.index("--render")+1]).write_bytes(b"PNG")
            return SimpleNamespace(returncode=0, stdout="OK", stderr="")
        with patch.object(server, "sculta_binary", return_value="sculta"), patch.object(server.subprocess, "run", side_effect=fake_run):
            code, response = server.build_candidate({"kind":"standard","parameters":self.params})
        self.assertEqual(code, 200)
        self.assertEqual(response["status"], "STRICT_PASS")
        self.assertEqual(response["glb_base64"], "Z2xURg==")
        self.assertEqual(len(response["source_sha256"]), 64)
        self.assertIn("not certified", response["scope"])

    def test_failed_build_returns_no_artifacts(self):
        with patch.object(server, "sculta_binary", return_value="sculta"), patch.object(
            server.subprocess, "run", return_value=SimpleNamespace(returncode=3,stdout="",stderr="Boolean failed")
        ):
            code, response = server.build_candidate({"kind":"saddle","parameters":self.params})
        self.assertEqual(code, 422)
        self.assertEqual(response["status"], "FAIL")
        self.assertNotIn("glb_base64", response)
        self.assertIn("Boolean failed", response["log"])


if __name__ == "__main__":
    unittest.main()
