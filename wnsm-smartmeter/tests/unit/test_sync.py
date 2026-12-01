"""Unit tests for the sync orchestrator."""

import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from wnsm_sync.api.client import WNSMApiClient
from wnsm_sync.config.loader import WNSMConfig
from wnsm_sync.core.sync import WNSMSync


def test_mock_mode_skips_authentication():
    cfg = WNSMConfig(
        client_id="x",
        client_secret="x",
        api_key="x",
        zp="AT0000000000000000000000000000001",
        mqtt_host="localhost",
        use_mock_data=True,
        retry_count=0,
        retry_delay=0,
    )
    with patch.object(WNSMApiClient, "authenticate") as auth:
        points = WNSMSync(cfg).fetch_measurements()
    auth.assert_not_called()
    assert points
