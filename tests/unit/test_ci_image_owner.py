"""reusable-preflight.yml takes ufawkes-ci from its two addresses and nowhere else."""

import os
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
DIGEST = "@sha256:" + "a" * 64
JOB = yaml.safe_load(
    (ROOT / ".github" / "workflows" / "reusable-preflight.yml").read_text()
)["jobs"]["preflight"]


def accepted(image):
    step = next(s for s in JOB["steps"] if s["name"].startswith("Require a digest"))
    env = {**os.environ, "CI_IMAGE": image}
    return subprocess.run(["bash", "-e", "-c", step["run"]], env=env).returncode == 0


@pytest.mark.unit
@pytest.mark.parametrize("owner", ["ufawkes", "paruff"])
def test_both_addresses_are_accepted_and_become_the_container(owner):
    image = f"ghcr.io/{owner}/ufawkes-ci"
    assert accepted(image + DIGEST)
    assert f"startsWith(inputs.ci-image, '{image}@sha256:')" in JOB["container"]


@pytest.mark.unit
@pytest.mark.parametrize(
    "image",
    [
        "ghcr.io/someone/ufawkes-ci" + DIGEST,
        "ghcr.io/ufawkes/ufawkes-ci:latest",
        "ghcr.io/ufawkes/fawkes-core" + DIGEST,
    ],
)
def test_anything_else_is_rejected(image):
    assert not accepted(image)
