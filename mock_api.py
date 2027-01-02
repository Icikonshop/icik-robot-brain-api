"""In-process Robot Brain API mock. Does not listen on a network."""
import json
from pathlib import Path
from jsonschema import Draft202012Validator

SCHEMA = Path(__file__).resolve().parent / "schema" / "brain-package-manifest.schema.json"

def request(method, path, body=None):
    if path == "/v0/capabilities" and method == "GET":
        return 200, {"api_version": "0.1.0", "mode": "synthetic-only",
                     "capabilities": ["manifest-shape-validation"]}
    if path == "/v0/packages/validate" and method == "POST":
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        valid = Draft202012Validator(schema).is_valid(body)
        return (200 if valid else 400), {"valid": valid, "scope": "synthetic-manifest-shape-only"}
    if path in {"/v0/capabilities", "/v0/packages/validate"}:
        return 405, {"error": "method-not-allowed"}
    return 404, {"error": "not-found"}
