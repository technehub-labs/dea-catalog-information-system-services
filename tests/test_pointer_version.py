import copy

from scripts.check_pointer import EXPECTED_ROOT_MODEL_VERSION, validate_pointer


VALID_POINTER = {
    "metamodel": {
        "version": EXPECTED_ROOT_MODEL_VERSION,
        "entity_id": "dea:entity-information-system-service",
        "class_alias": "ISS",
        "layer": "L5",
        "building_block": "L5-integration",
        "status": "planned",
        "viewer_url": "https://technehub-labs.github.io/metamodel/?entity=ISS",
    },
    "catalog": {
        "name": "Information System Service",
        "repo": "technehub-labs/dea-catalog-information-system-services",
        "status": "populated",
        "rename": {"status": "not-required"},
    },
}


def test_accepts_current_root_model_release():
    assert validate_pointer(VALID_POINTER) == []


def test_rejects_stale_root_model_release():
    pointer = copy.deepcopy(VALID_POINTER)
    pointer["metamodel"]["version"] = "v0.7.0"
    findings = validate_pointer(pointer)
    assert any("metamodel.version" in finding for finding in findings)


def test_rejects_missing_root_model_release():
    pointer = copy.deepcopy(VALID_POINTER)
    pointer["metamodel"].pop("version")
    findings = validate_pointer(pointer)
    assert any("metamodel.version" in finding for finding in findings)
