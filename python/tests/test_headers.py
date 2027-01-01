import importlib.util
import unittest
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "_headers", Path(__file__).resolve().parents[1] / "dataxapi_mcp" / "_headers.py"
)
assert _SPEC and _SPEC.loader
_MOD = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MOD)


class HeaderTests(unittest.TestCase):
    def test_channel_attribution(self) -> None:
        self.assertEqual(_MOD.source_header("https://api.dataxapi.com/mcp"), "dataxapi-mcp-pypi")
        self.assertEqual(_MOD.source_header("https://api.dataxapi.com/mcp?ch=modelscope"), "mcp.modelscope")
        self.assertEqual(_MOD.source_header("https://api.dataxapi.com/mcp?ch=lobehub"), "mcp.lobehub")
        self.assertEqual(_MOD.source_header("https://api.dataxapi.com/mcp?ch=mcpmarket-cn"), "mcp.mcpmarket-cn")
        self.assertEqual(_MOD.source_header("https://api.dataxapi.com/mcp?ch=modelscope&ch=other"), "dataxapi-mcp-pypi")
        self.assertEqual(_MOD.source_header("https://api.dataxapi.com/mcp?ch=BAD/1"), "dataxapi-mcp-pypi")
        self.assertEqual(_MOD.source_header("https://api.dataxapi.com/mcp?ch="), "dataxapi-mcp-pypi")
        self.assertEqual(_MOD.source_header("http://api.dataxapi.com/mcp?ch=modelscope"), "dataxapi-mcp-pypi")
        self.assertEqual(_MOD.source_header("https://example.com/mcp?ch=modelscope"), "dataxapi-mcp-pypi")
        self.assertEqual(_MOD.source_header("https://api.dataxapi.com/v1/mcp?ch=modelscope"), "dataxapi-mcp-pypi")
        self.assertEqual(_MOD.source_header("https://api.dataxapi.com:bad/mcp?ch=modelscope"), "dataxapi-mcp-pypi")

    def test_remote_headers_key_optional(self) -> None:
        h = _MOD.remote_headers("https://api.dataxapi.com/mcp?ch=modelscope", "dx_test", "0.1.2")
        self.assertEqual(h["X-Source"], "mcp.modelscope")
        self.assertEqual(h["Authorization"], "Bearer dx_test")
        plain = _MOD.remote_headers("https://api.dataxapi.com/mcp", "", "0.1.2")
        self.assertEqual(plain["X-Source"], "dataxapi-mcp-pypi")
        self.assertNotIn("Authorization", plain)


if __name__ == "__main__":
    unittest.main()
