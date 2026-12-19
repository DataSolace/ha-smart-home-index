"""Setting up and unloading the whole integration against a real Home Assistant core. Skipped when pytest-homeassistant is absent."""

import json
import logging

import pytest

pytest.importorskip("homeassistant")
pytest.importorskip("pytest_homeassistant")

from homeassistant.components import frontend  # noqa: E402
from homeassistant.config_entries import ConfigEntryState  # noqa: E402
from pytest_homeassistant.common import MockConfigEntry  # noqa: E402

from custom_components.smart_home_index.const import DOMAIN, FEED_URL, PANEL_URL  # noqa: E402

DEVICE = {
    "id": "a", "name": "Widget (W-1000)", "manufacturer": "Acme", "category": ["Sensor"], "connectivity": ["Zigbee"],
    "ecosystem": [], "endOfLife": False, "eolReplacements": [], "requiredDevices": [], "spousalApprovalRating": 3,
    "hasSelfHostingNotes": False, "selfhostingRepoUrl": None, "modelTokens": ["W-1000"],
}
CATALOG = json.dumps({"version": 1, "count": 1, "devices": [DEVICE]})


@pytest.mark.parametrize("show_panel", [True, False])
async def test_setup_and_unload_log_no_warnings(hass, aioclient_mock, caplog, show_panel):
    aioclient_mock.get(FEED_URL, text=CATALOG, headers={"ETag": '"abc"', "Content-Type": "application/json"})
    entry = MockConfigEntry(domain=DOMAIN, title="Smart Home Index", options={"show_panel": show_panel})
    entry.add_to_hass(hass)

    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    assert entry.state is ConfigEntryState.LOADED
    assert (PANEL_URL in hass.data.get(frontend.DATA_PANELS, {})) is show_panel

    caplog.clear()
    assert await hass.config_entries.async_unload(entry.entry_id)
    await hass.async_block_till_done()
    assert entry.state is ConfigEntryState.NOT_LOADED
    assert PANEL_URL not in hass.data.get(frontend.DATA_PANELS, {})
    assert [r.getMessage() for r in caplog.records if r.levelno >= logging.WARNING] == []
