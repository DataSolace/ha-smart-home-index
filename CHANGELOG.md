# Changelog

## 0.1.4 (2026-12-19)

Checked against Home Assistant 2026.12.2, the latest release. Still works on 2026.10 and 2026.11.

- With the sidebar page turned off, reloading or removing the integration no longer logs "Removing unknown panel smart-home-index" as a warning.
- Tests now run on Home Assistant 2026.12.2. The old harness, `pytest-homeassistant-custom-component`, stopped at 2026.10.4 and its maintainer has retired it, so the tests moved to `pytest-homeassistant`, the test package Home Assistant now publishes with each release. `home-assistant-frontend` goes from 20260930.5 to 20261125.5 to match.
- A new test sets up the whole integration, with and without the sidebar page, unloads it and checks that nothing logs a warning.
- The move to 2026.12 brings Pillow 13.0.0, which fixes the 37 advisories against Pillow 12.3.0 noted in 0.1.1.
- Not fixed yet: Home Assistant 2026.12.2 pins orjson 3.13.0, which has four open advisories (GHSA-8w9h-qcf8-jg86, GHSA-gxwc-9pfr-x84p, GHSA-xx49-6mph-j9xm, GHSA-x24x-6cph-g679). No fixed orjson release is on PyPI yet. This integration installs no Python packages of its own, so it adds nothing to that.

## 0.1.3 (2026-11-04)

- The alias table drops `WoTHP`. Home Assistant 2026.10 reported SwitchBot Indoor/Outdoor Meters under that code, but from 2026.11 they report `WoIOSensorTH`, which 0.1.2 already maps. pySwitchbot names `WoTHP` the Meter Pro, which Smart Home Index doesn't list, so on 2026.11 that row would have matched a Meter Pro to the wrong record. On 2026.10, Indoor/Outdoor Meters now show under "Not in SHI yet", where Link still works.

## 0.1.2 (2026-11-04)

Ready for Home Assistant 2026.11, where HACS became the built-in Marketplace. Still works on 2026.10.

- SwitchBot Indoor/Outdoor Meters match again on 2026.11. Its SwitchBot integration now reports them as `WoIOSensorTH` instead of `WoTHP`, so the alias table has a row for each code. Both point at the record that was checked by hand in October.
- Each release now carries `smart_home_index.zip`, and the Marketplace installs from it. The Marketplace shows that file's download count on the repository page.
- `manifest.json` lists the integration's category, `productivity_information`. The Marketplace catalog reads it from there.
- The sidebar page no longer paints its own background. On 2026.11 the theme's panel background shows through, as on Home Assistant's own pages.
- On 2026.11, each end-of-life Repairs issue names its config entry. Disabling the integration now hides them; before, they stayed in Repairs until the next restart. Issues you ignored stay ignored.
- The README explains how to add the repository from the Marketplace, with a my.home-assistant.io button.
- Tests still run on Home Assistant 2026.10.4. The test harness for 2026.11 isn't published yet, so 0.1.2 was checked by hand on a 2026.11.0 install.

## 0.1.1 (2026-10-26)

Dependency and CI maintenance. The integration's code is the same as 0.1.0, and it still installs no Python packages of its own, so none of the advisories below reached a Home Assistant install through it.

- Test harness: `pytest-homeassistant-custom-component` 0.13.371 to 0.13.375 (Home Assistant 2026.10.0 to 2026.10.4) and `home-assistant-frontend` 20260930.2 to 20260930.5.
- The test environment gets `certifi` 2026.10.19 or newer, which drops the emSign root CAs whose intermediate keys were compromised (GHSA-6q48-6c7w-9gw2, critical). Moving to HA 2026.10.4 also brings `uv` 0.13.5, fixing the same CA problem in uv's own store (GHSA-hq85-5cpj-mr62, critical).
- CI: `actions/checkout` v5 to v7 and `actions/setup-python` v6 to v7.
- Not fixed yet: Home Assistant 2026.10.x pins Pillow 12.3.0, which has 37 open advisories (CVE-2026-96636 and others, fixed in Pillow 13.0.0). Our tests never open an image. HA's development branch already pins Pillow 13.0.0, so the test pin moves with HA 2026.11.

## 0.1.0 (2026-10-10)

First release candidate, for install as a HACS custom repository.

- Downloads the catalog from `smarthomeindex.com/api/catalog-lite` once a day, revalidating with the ETag. The last good copy stays in Home Assistant's storage, so the integration keeps working offline after the first setup.
- One Repairs issue per end-of-life model, with a short title that fits the Settings card and the full name, the devices and the successor in the description. Both links go to Smart Home Index.
- A sidebar page with four tabs: overview, your devices, ideas for categories your home lacks, and the devices it couldn't match, with Link and Ignore.
- Four diagnostic sensors on the integration's own page: matched, unmatched, ignored and end-of-life counts.
- A diagnostics download listing unmatched model strings and the links you made.
- Brand icon and logo, with light variants for dark themes.
- Removed from the prototype: the bundled catalog snapshot, the region option (links do not take one) and the telemetry checkbox (nothing was built behind it).
