"""Configure test isolation for Townlight Library tests."""

import os
import tempfile
from pathlib import Path

import pytest

os.environ.pop("TOWNLIGHT_PROFILE_ROOT", None)
os.environ.pop("CIVICLIBRARY_WORKPAPER_DB_URL", None)
os.environ.pop("CIVICLIBRARY_STAFF_API_KEY", None)
os.environ.pop("CIVICLIBRARY_PUBLIC_AGENTS_ENABLED", None)
os.environ.pop("CIVICLIBRARY_AI_TRAINING_ALLOWED", None)
os.environ.pop("CIVICLIBRARY_DELEGATED_AGENTS_ENABLED", None)
os.environ.pop("CIVICLIBRARY_AGENT_RATE_LIMIT_PER_MINUTE", None)
os.environ["CIVICLIBRARY_AGENT_ACCESS_PATH"] = str(
    Path(tempfile.gettempdir())
    / "townlight-agent-access"
    / f"civiclibrary-test-{os.getpid()}.json"
)
os.environ["CIVICLIBRARY_TESTING"] = "1"

import civiclibrary.main as main_module


@pytest.fixture(autouse=True)
def _reset_public_rate_limiter():
    limiter = getattr(main_module.app.state, "public_rate_limiter", None)
    if limiter is not None:
        limiter.reset()
    yield
