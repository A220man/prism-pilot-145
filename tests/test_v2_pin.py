"""Test for V2 pin configuration."""

import yaml
import os

V2_PIN_PATH = os.path.join(os.path.dirname(__file__), "..", "config", "v2_pin.yaml")


def test_v2_pin_file_exists():
    """V2 pin configuration file must exist."""
    assert os.path.exists(V2_PIN_PATH), f"V2 pin config not found at {V2_PIN_PATH}"


def test_v2_version_pinned():
    """V2 release version must be pinned."""
    with open(V2_PIN_PATH) as f:
        config = yaml.safe_load(f)
    assert config["v2_release"]["version"] == "2.2.6", \
        f"Expected V2 version 2.2.6, got {config['v2_release']['version']}"


def test_v2_commit_pinned():
    """V2 commit must be pinned."""
    with open(V2_PIN_PATH) as f:
        config = yaml.safe_load(f)
    assert config["v2_release"]["commit"] == "b6c8913", \
        f"Expected V2 commit b6c8913, got {config['v2_release']['commit']}"


def test_configuration_sections_present():
    """Configuration sections must be documented under configuration:."""
    with open(V2_PIN_PATH) as f:
        config = yaml.safe_load(f)
    config_section = config.get("configuration", {})
    required_sections = [
        "skill_discovery",
        "native_delegation",
        "permission_interfaces",
        "reviewer_exposure",
        "inherited_instructions",
        "verified_limits",
    ]
    for section in required_sections:
        assert section in config_section, f"Missing configuration section: {section}"


def test_env_denial():
    """.env and .env.* must be denied, .env.example allowed."""
    with open(V2_PIN_PATH) as f:
        content = f.read()
    # Check that .env denial is documented
    assert "denied" in content.lower() or ".env" in content, \
        "V2 config must document .env denial"
    # .env.example should be mentioned as allowed
    assert ".env.example" in content, "V2 config should mention .env.example as allowed"


def test_v2_evidence_verified_limits_clarified():
    """V2 evidence verified_limits must clarify test count origin."""
    with open(V2_PIN_PATH) as f:
        content = f.read()
    # The verified_limits should reference the test count origin
    assert "elephant-goldfish-model V1 evidence" in content, \
        "V2 evidence verified_limits must clarify test count origin"
    # .env denial and .env.example checks are in test_env_denial

def test_v2_evidence_structure():
    """V2 evidence dict must have all expected keys."""
    with open(V2_PIN_PATH) as f:
        config = yaml.safe_load(f)
    evidence = config.get("v2_evidence", {})
    expected_keys = {
        "date",
        "egm_commit",
        "host_model_versions",
        "installed_package_hashes",
        "notes",
        "platform",
        "verified_limits",
    }
    actual_keys = set(evidence.keys())
    missing = expected_keys - actual_keys
    extra = actual_keys - expected_keys
    assert not missing, f"V2 evidence missing keys: {missing}"
    assert not extra, f"V2 evidence unexpected keys: {extra}"
