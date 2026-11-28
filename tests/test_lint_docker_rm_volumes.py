import re
from pathlib import Path

import pytest
import yaml

MANIFEST = Path(__file__).resolve().parents[1] / ".pre-commit-hooks.yaml"
HOOKS = yaml.safe_load(MANIFEST.read_text(encoding="utf-8"))
# pygrep reports every line the entry regex matches.
PATTERN = re.compile(next(hook["entry"] for hook in HOOKS if hook["id"] == "lint-docker-rm-volumes"))


@pytest.mark.parametrize("line", ["docker rm -f x", "docker container rm x", "docker rm -fV x", "docker rm x && ls -v"])
def test_rm_without_volumes_is_reported(line: str) -> None:
    assert PATTERN.search(line)


@pytest.mark.parametrize("line", ["docker rm -fv x", "docker rm -f -v x", "docker volume rm x", "docker network rm x", "# docker rm x"])
def test_other_lines_pass(line: str) -> None:
    assert not PATTERN.search(line)
