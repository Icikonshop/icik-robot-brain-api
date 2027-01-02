import json
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator
from mock_api import request

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = json.loads((ROOT / "openapi.json").read_text())
FIXTURE = json.loads((ROOT / "examples/demo-manifest.json").read_text())

class ApiTests(unittest.TestCase):
    def test_capabilities(self):
        status, body = request("GET", "/v0/capabilities")
        self.assertEqual(status, 200)
        self.assertTrue(Draft202012Validator(CONTRACT["components"]["schemas"]["Capabilities"]).is_valid(body))
    def test_valid_manifest_response(self):
        status, body = request("POST", "/v0/packages/validate", FIXTURE)
        self.assertEqual(status, 200)
        self.assertIs(body["valid"], True)
        self.assertTrue(Draft202012Validator(CONTRACT["components"]["schemas"]["Validation"]).is_valid(body))
    def test_invalid_manifest_response(self):
        status, body = request("POST", "/v0/packages/validate", {**FIXTURE, "memory": "not allowed"})
        self.assertEqual(status, 400)
        self.assertIs(body["valid"], False)
        self.assertTrue(Draft202012Validator(CONTRACT["components"]["schemas"]["Validation"]).is_valid(body))
    def test_missing_body(self):
        self.assertEqual(request("POST", "/v0/packages/validate")[0], 400)
    def test_unknown_endpoint(self):
        self.assertEqual(request("POST", "/physical/control")[0], 404)
    def test_wrong_method(self):
        self.assertEqual(request("GET", "/v0/packages/validate")[0], 405)
    def test_schema_ref_resolves(self):
        ref = CONTRACT["paths"]["/v0/packages/validate"]["post"]["requestBody"]["content"]["application/json"]["schema"]["$ref"]
        schema = json.loads((ROOT / ref).read_text())
        self.assertTrue(Draft202012Validator(schema).is_valid(FIXTURE))

if __name__ == "__main__":
    unittest.main()
