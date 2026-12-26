# SONOFF × ZHA — quirk status tracker

**Last check:** 2026-12-26 19:14 UTC · zha-quirks `2.5.1` · dev branch `e8729f67bce1` · 53 open PRs · 25 open issues  
The tracker runs daily via GitHub Actions; the timestamp is stored in [`data/last_check.json`](data/last_check.json) and in `data/devices.json` (`last_checked_at`), so you can always tell how fresh the data is. Changes over time are in [CHANGELOG.md](CHANGELOG.md).

## Summary

- **31** models ship a native quirk in ZHA.
- **27** models exist only as open PRs (usable as custom quirks).
- **37** models known to Zigbee2MQTT have neither quirk nor PR: 27 are standard ZCL (no quirk needed), 4 look manufacturer-specific (would need a quirk), 6 are dongles/routers.
- **12** supported models still have open PRs for missing features/fixes.
- **43** models have a capability list from the eWeLink CUBE OS database; 3 of them have a CUBE capability mentioned by an open PR/issue (section 5).
- No quirk does **not** mean incompatible.

## 1. Supported in ZHA (native quirk)

| Model | Description | In ZHA since | Open PRs (features/fixes) |
|---|---|---|---|
| `CK-TLSR8656-SS5-01(7000)` | Wireless button | 1.0.0 (2026-02-25) | — |
| `DS01` | Contact sensor | 0.0.110 (2024-01-30) | — |
| `Dongle-LMG21_ZBRouter` | Dongle Lite Zigbee MG21 (EFR32MG21) with router firmware | 2.4.0 (2026-10-28) | — |
| `MINI-ZB2GS` | Zigbee dual-channel smart switch | 1.1.0 (2026-03-25) | #6054, #5651, #4903 |
| `MINI-ZB2GS-L` | Zigbee dual-channel smart switch | 1.2.0 (2026-04-29) | — |
| `MINI-ZBD` | Zigbee smart switch | 1.2.0 (2026-04-29) | #5135 |
| `MINI-ZBRBS` | Zigbee smart roller shutter switch | 1.1.0 (2026-03-25) | #5802 |
| `S60ZBTPF` | Zigbee smart plug | 1.0.1 (2026-03-04) | #4075, #5289, #5068 |
| `S60ZBTPG` | Zigbee smart plug | 1.0.1 (2026-03-04) | #4075, #5069 |
| `SNZB-01M` | Four-way wireless button | 1.1.1 (2026-04-01) | #5889 |
| `SNZB-01P` | Wireless button | 0.0.108 (2023-12-20) | — |
| `SNZB-02D` | Temperature and humidity sensor with screen | 0.0.135 (2025-03-26) | — |
| `SNZB-02DR2` | Temperature and humidity sensor with display and relay control | 1.0.0 (2026-02-25) | #5271 |
| `SNZB-02LD` | Waterproof (IP65) sensor with screen and probe temperature detection | 2.1.0 (2026-06-24) | — |
| `SNZB-02WD` | Waterproof (IP65) temperature and humidity sensor with screen | 0.0.140 (2025-07-30) | — |
| `SNZB-03P` | Zigbee PIR sensor | 2.5.0 (2026-11-25) | — |
| `SNZB-04P` | Contact sensor | 0.0.135 (2025-03-26) | — |
| `SNZB-06P` | Zigbee occupancy sensor | 0.0.110 (2024-01-30) | #5621, #5620 |
| `SWV` | Zigbee smart water valve | 0.0.125 (2024-11-27) | — |
| `TH03-z` | — | 0.0.131 (2025-01-28) | — |
| `TRV-ZBT` | Zigbee thermostatic radiator valve | 2.4.0 (2026-10-28) | #5234, #5667 |
| `TRVZB` | Zigbee thermostatic radiator valve | 0.0.125 (2024-11-27) | #5900, #5906, #5868, #5667, #4792 |
| `WB01` | Wireless button | 0.0.61 (2021-09-13) | — |
| `ZBM5-1C-120` | Zigbee Smart one-channel wall switch (type 80/86) | 1.1.0 (2026-03-25) | — |
| `ZBM5-1C-80/86` | Zigbee Smart one-channel wall switch (type 80/86) | 1.1.0 (2026-03-25) | — |
| `ZBM5-2C-120` | Zigbee Smart two-channel wall switch (type 80/86) | 1.1.0 (2026-03-25) | — |
| `ZBM5-2C-80/86` | Zigbee Smart two-channel wall switch (type 80/86) | 1.1.0 (2026-03-25) | — |
| `ZBM5-3C-120` | Zigbee Smart three-channel wall switch (type 80/86) | 1.1.0 (2026-03-25) | — |
| `ZBM5-3C-80/86` | Zigbee Smart three-channel wall switch (type 80/86) | 1.1.0 (2026-03-25) | — |
| `ZBMINIL2` | Zigbee smart switch (no neutral) | 2.3.0 (2026-09-29) | #5704, #5780 |
| `ZBMINIR2` | Zigbee smart switch | 0.0.125 (2024-11-27) | #5317, #5135, #4903 |

## 2. PR-only (not in ZHA yet)

| Model | Description | PR | Why still open | Age (days) |
|---|---|---|---|---|
| `BASIC-ZB1GSP` | Zigbee smart plug with power monitoring | [#5033](https://github.com/zigpy/zha-device-handlers/pull/5033) | Awaiting maintainer review | 215 |
| `DONGLE-E_R` | Sonoff Zigbee 3.0 USB Dongle Plus (EFR32MG21) with router firmware | [#5564](https://github.com/zigpy/zha-device-handlers/pull/5564) | Awaiting maintainer review | 60 |
| `Dongle-PMG24_ZBRouter` | Zigbee Dongle Plus MG24 (EFR32MG24) with router firmware | [#5565](https://github.com/zigpy/zha-device-handlers/pull/5565) | Awaiting maintainer review | 60 |
| `MINI-ZB1GP` | Zigbee smart power monitoring sensor | [#5186](https://github.com/zigpy/zha-device-handlers/pull/5186) | Awaiting maintainer review | 159 |
|  |  | [#5155](https://github.com/zigpy/zha-device-handlers/pull/5155) | Awaiting maintainer review | 173 |
| `MINI-ZB1GS` | Zigbee smart switch | [#5186](https://github.com/zigpy/zha-device-handlers/pull/5186) | Awaiting maintainer review | 159 |
| `MINI-ZB1GSP` | Zigbee smart switch with power monitoring | [#5186](https://github.com/zigpy/zha-device-handlers/pull/5186) | Awaiting maintainer review | 159 |
|  |  | [#5155](https://github.com/zigpy/zha-device-handlers/pull/5155) | Awaiting maintainer review | 173 |
| `MINI-ZBDIM` | Zigbee smart mini dimmer switch | [#5759](https://github.com/zigpy/zha-device-handlers/pull/5759) | Awaiting maintainer review | 36 |
|  |  | [#4492](https://github.com/zigpy/zha-device-handlers/pull/4492) | Awaiting maintainer review | 407 |
| `S61SZBTPB` | Zigbee smart plug with power monitoring | [#5298](https://github.com/zigpy/zha-device-handlers/pull/5298) | Awaiting maintainer review | 114 |
| `SNZB-02B` | Temperature and humidity sensor | [#5340](https://github.com/zigpy/zha-device-handlers/pull/5340) | Merge conflicts | 103 |
|  |  | [#5783](https://github.com/zigpy/zha-device-handlers/pull/5783) | Awaiting maintainer review | 34 |
| `SNZB-02M` | Temperature and humidity sensor | [#5955](https://github.com/zigpy/zha-device-handlers/pull/5955) | Awaiting maintainer review | 17 |
|  |  | [#4263](https://github.com/zigpy/zha-device-handlers/pull/4263) | Awaiting maintainer review | 499 |
| `SNZB-02P` | Temperature and humidity sensor | [#4263](https://github.com/zigpy/zha-device-handlers/pull/4263) | Awaiting maintainer review | 499 |
| `SNZB-02UL` | E-ink screen temperature and humidity sensor | [#5340](https://github.com/zigpy/zha-device-handlers/pull/5340) | Merge conflicts | 103 |
| `SNZB-03PR2` | Zigbee PIR sensor | [#4714](https://github.com/zigpy/zha-device-handlers/pull/4714) | Awaiting maintainer review | 327 |
| `SNZB-04PR2` | Contact sensor | [#5131](https://github.com/zigpy/zha-device-handlers/pull/5131) | Awaiting maintainer review | 180 |
|  |  | [#5690](https://github.com/zigpy/zha-device-handlers/pull/5690) | Awaiting maintainer review | 47 |
|  |  | [#4263](https://github.com/zigpy/zha-device-handlers/pull/4263) | Awaiting maintainer review | 499 |
| `SNZB-06P24` | Zigbee occupancy sensor with illuminance | [#4907](https://github.com/zigpy/zha-device-handlers/pull/4907) | Awaiting maintainer review | 263 |
| `SNZB-09P` | Siren | [#5136](https://github.com/zigpy/zha-device-handlers/pull/5136) | Awaiting maintainer review | 177 |
| `SNZB-SSZ2N` | — | [#5997](https://github.com/zigpy/zha-device-handlers/pull/5997) | Awaiting maintainer review | 13 |
| `SNZT-03P` | Smart Motion Sensor | [#5418](https://github.com/zigpy/zha-device-handlers/pull/5418) | Awaiting maintainer review | 79 |
| `SNZT-04P` | Smart Door/Window Sensor | [#5419](https://github.com/zigpy/zha-device-handlers/pull/5419) | Awaiting maintainer review | 79 |
| `SWV (family)` | — | [#5378](https://github.com/zigpy/zha-device-handlers/pull/5378) | Awaiting maintainer review | 92 |
|  |  | [#5114](https://github.com/zigpy/zha-device-handlers/pull/5114) | Awaiting maintainer review | 186 |
| `SWV-ZF2` | Zigbee dual-channel smart water valve | [#5110](https://github.com/zigpy/zha-device-handlers/pull/5110) | Awaiting maintainer review | 187 |
| `SWV-ZFE` | Zigbee smart water valve | [#4927](https://github.com/zigpy/zha-device-handlers/pull/4927) | Awaiting maintainer review | 254 |
|  |  | [#5114](https://github.com/zigpy/zha-device-handlers/pull/5114) | Awaiting maintainer review | 186 |
|  |  | [#5258](https://github.com/zigpy/zha-device-handlers/pull/5258) | Merge conflicts | 131 |
| `SWV-ZFU` | Zigbee smart water valve | [#5258](https://github.com/zigpy/zha-device-handlers/pull/5258) | Merge conflicts | 131 |
| `TP-WGZBA` | Zigbee thermostat panel | [#5201](https://github.com/zigpy/zha-device-handlers/pull/5201) | Awaiting maintainer review | 155 |
| `TRV-ZBL` | Zigbee thermostatic radiator valve | [#6015](https://github.com/zigpy/zha-device-handlers/pull/6015) | Awaiting maintainer review | 10 |
|  |  | [#5740](https://github.com/zigpy/zha-device-handlers/pull/5740) | Awaiting maintainer review | 39 |
| `ZBM5 (family)` | — | [#5891](https://github.com/zigpy/zha-device-handlers/pull/5891) | Awaiting maintainer review | 23 |
|  |  | [#5149](https://github.com/zigpy/zha-device-handlers/pull/5149) | Merge conflicts | 174 |
| `ZBMicro` | Zigbee USB repeater plug | [#5703](https://github.com/zigpy/zha-device-handlers/pull/5703) | Awaiting maintainer review | 44 |

## 3. Feature gaps in already-supported devices

_Open PRs that add missing functionality or fix behaviour on models ZHA already supports._

### `MINI-ZB2GS`

- [#6054](https://github.com/zigpy/zha-device-handlers/pull/6054) — Add KeepAlive client cluster to SONOFF MINI-ZB2GS (Awaiting maintainer review)
- [#5651](https://github.com/zigpy/zha-device-handlers/pull/5651) — Add single click, double click, long press and follow on/off triggers for SONOFF MINI-ZB2GS (Awaiting maintainer review)
- [#4903](https://github.com/zigpy/zha-device-handlers/pull/4903) — Replace "Opening" sensor in Sonoff ZBMINIR2 and MINI-ZB2GS by automation trigger (Awaiting maintainer review)

### `MINI-ZBD`

- [#5135](https://github.com/zigpy/zha-device-handlers/pull/5135) — Add inching support for Sonoff ZBMINIR2 / MINI-ZBD (Changes requested)

### `MINI-ZBRBS`

- [#5802](https://github.com/zigpy/zha-device-handlers/pull/5802) — Add single switch mode to SONOFF MINI-ZBRBS quirk (Awaiting maintainer review)

### `S60ZBTPF`

- [#4075](https://github.com/zigpy/zha-device-handlers/pull/4075) — Add overload protection settings for Sonoff S60ZBTPF and S60ZBTPG (Merge conflicts)
- [#5289](https://github.com/zigpy/zha-device-handlers/pull/5289) — Add protection, network LED and energy entities for Sonoff S60ZBTPF (Merge conflicts)
- [#5068](https://github.com/zigpy/zha-device-handlers/pull/5068) — Add overload protection settings for Sonoff S60ZBTPF (Merge conflicts)

### `S60ZBTPG`

- [#4075](https://github.com/zigpy/zha-device-handlers/pull/4075) — Add overload protection settings for Sonoff S60ZBTPF and S60ZBTPG (Merge conflicts)
- [#5069](https://github.com/zigpy/zha-device-handlers/pull/5069) — Add dedicated SONOFF S60ZBTPG smart plug quirk with overload protection (Merge conflicts)

### `SNZB-01M`

- [#5889](https://github.com/zigpy/zha-device-handlers/pull/5889) — Add the hold to the SONOFF SNZB-01M button event entities (Awaiting maintainer review)

### `SNZB-02DR2`

- [#5271](https://github.com/zigpy/zha-device-handlers/pull/5271) — Split SONOFF SNZB-02DR2 into a dedicated quirk with external sensor entities (Awaiting maintainer review)

### `SNZB-06P`

- [#5621](https://github.com/zigpy/zha-device-handlers/pull/5621) — Keep the Sonoff SNZB-06P illumination sensor and stop ZHA reading it (Draft)
- [#5620](https://github.com/zigpy/zha-device-handlers/pull/5620) — Add report-only attributes to keep the Sonoff SNZB-06P illumination sensor (Awaiting maintainer review)

### `TRV-ZBT`

- [#5234](https://github.com/zigpy/zha-device-handlers/pull/5234) — Add quirk for SONOFF TRV-ZBT (Awaiting maintainer review)
- [#5667](https://github.com/zigpy/zha-device-handlers/pull/5667) — Update Sonoff TRVZB/TRV-ZBT add additional attribute and documentation (Awaiting maintainer review)

### `TRVZB`

- [#5900](https://github.com/zigpy/zha-device-handlers/pull/5900) — Program the weekly schedule of the Sonoff TRVZB (Draft)
- [#5906](https://github.com/zigpy/zha-device-handlers/pull/5906) — Fix the day of the week of the Sonoff TRVZB (Approved — awaiting merge)
- [#5868](https://github.com/zigpy/zha-device-handlers/pull/5868) — Use 0x6013 for Sonoff TRVZB adaptive mode on firmware 1.4.9 (Draft)
- [#5667](https://github.com/zigpy/zha-device-handlers/pull/5667) — Update Sonoff TRVZB/TRV-ZBT add additional attribute and documentation (Awaiting maintainer review)
- [#4792](https://github.com/zigpy/zha-device-handlers/pull/4792) — Limit Sonoff TRVZB entities for installed firmware (Draft)

### `ZBMINIL2`

- [#5704](https://github.com/zigpy/zha-device-handlers/pull/5704) — Add external trigger mode to Sonoff ZBMINIL2 (Awaiting maintainer review)
- [#5780](https://github.com/zigpy/zha-device-handlers/pull/5780) — Expose the external switch trigger mode for Sonoff ZBMINI L2 (Awaiting maintainer review)

### `ZBMINIR2`

- [#5317](https://github.com/zigpy/zha-device-handlers/pull/5317) — Add inching, power-on delay and action events for Sonoff ZBMINIR2 (Changes requested)
- [#5135](https://github.com/zigpy/zha-device-handlers/pull/5135) — Add inching support for Sonoff ZBMINIR2 / MINI-ZBD (Changes requested)
- [#4903](https://github.com/zigpy/zha-device-handlers/pull/4903) — Replace "Opening" sensor in Sonoff ZBMINIR2 and MINI-ZB2GS by automation trigger (Awaiting maintainer review)

## 4. Open issues and feature requests

| Model | Issue | Title | Updated |
|---|---|---|---|
| `MINI-ZBDIM` | [#4890](https://github.com/zigpy/zha-device-handlers/issues/4890) | [Device Support Request] Sonoff MINI-ZBDIM | 2026-12-19 |
| `ZBM5 (family)` | [#5915](https://github.com/zigpy/zha-device-handlers/issues/5915) | [Device Support Request] SONOFF ZBM5 - New features in firmware v1.0.9 and newer | 2026-12-18 |
| `SWV (family)` | [#4340](https://github.com/zigpy/zha-device-handlers/issues/4340) | [Device Support Request] Sonoff SWV Smart Water Valve - timer function | 2026-12-13 |
| `TP-WGZBA` | [#5979](https://github.com/zigpy/zha-device-handlers/issues/5979) | Wandthermostat Sonoff TP-WGZBA Home Assitant ZHA Custom | 2026-12-11 |
| `TRVZB` | [#5839](https://github.com/zigpy/zha-device-handlers/issues/5839) | [Feature request] Sonoff TRVZB: expose valve calibration trigger and display error code (F0-F5) | 2026-12-08 |
| `TRVZB` | [#5866](https://github.com/zigpy/zha-device-handlers/issues/5866) | [BUG] Sonoff TRVZB: adaptive mode switch has no effect on firmware 1.4.9 (0x00001409), device uses 0x6013 now | 2026-12-06 |
| `(unmatched)` | [#3851](https://github.com/zigpy/zha-device-handlers/issues/3851) | [Device Support Request] Sonoff TRV - addition of schedule | 2026-12-05 |
| `TRVZB` | [#5905](https://github.com/zigpy/zha-device-handlers/issues/5905) | [BUG] Sonoff TRVZB is 2 days behind in the week: it expects the time in seconds since 1970 | 2026-12-05 |
| `SNZB-03P` | [#5810](https://github.com/zigpy/zha-device-handlers/issues/5810) | Remove the IAS Zone motion entity from the Sonoff SNZB-03P quirk after a transition period | 2026-11-27 |
| `SNZB-02DR2` | [#5832](https://github.com/zigpy/zha-device-handlers/issues/5832) | [Device Support Request] SONOFF SNZB-02DR2 (AirGuard TH) firmware 1.0.5 – remote sources (EXT1/EXT2) humidity and slot 2 not writable | 2026-11-25 |
| `MINI-ZB1GSP` | [#5782](https://github.com/zigpy/zha-device-handlers/issues/5782) | [BUG] SONOFF MINI-ZB1GSP repeatedly becomes unavailable after firmware 0x00001207 update | 2026-11-24 |
| `SNZB-06P` | [#5710](https://github.com/zigpy/zha-device-handlers/issues/5710) | SONOFF SNZB-06P (fw 1.0.6 / 0x00001006): illumination entity never updates, last_illumination_state (0xFC11/0x2001) marked unsupported | 2026-11-13 |
| `BASICZBR3` | [#4163](https://github.com/zigpy/zha-device-handlers/issues/4163) | [BUG] HA Green/Sonoff BASICZBR3: Incorrect action behavior | 2026-11-09 |
| `SNZB-02` | [#4167](https://github.com/zigpy/zha-device-handlers/issues/4167) | [BUG] HA Green/Sonoff SNZB-02 - Temperature not updating | 2026-11-09 |
| `SNZB-04`, `SNZB-04P` | [#4222](https://github.com/zigpy/zha-device-handlers/issues/4222) | [BUG] Sonoff SNZB-04P and SNZB-04 (DS01) becoming unavailable | 2026-11-09 |
| `(unmatched)` | [#4475](https://github.com/zigpy/zha-device-handlers/issues/4475) | [BUG] SONOFF Zigbee 3.0 USB dongle Plus (E) with router firmware [Min mireds is 0, setting to 153] | 2026-10-30 |
| `SNZB-06P` | [#5473](https://github.com/zigpy/zha-device-handlers/issues/5473) | [BUG] SONOFF SNZB-06P – Last illumination state disappears in ZHA (UNSUPPORTED_ATTRIBUTE 0x2001) | 2026-10-29 |
| `TRVZB` | [#4623](https://github.com/zigpy/zha-device-handlers/issues/4623) | [BUG] Sonoff TRVZB (FW 1.4.1) missing "heat" in hvac_modes (ZHA) | 2026-10-29 |
| `SNZB-09P` | [#5310](https://github.com/zigpy/zha-device-handlers/issues/5310) | [Device Support Request] SONOFF SNZB-09P Zigbee Siren - no quirk, strobe/tone non-functional via standard IAS WD | 2026-10-29 |
| `SWV-ZFE` | [#5434](https://github.com/zigpy/zha-device-handlers/issues/5434) | [Device Support Request] SONOFF SWV-ZFE – Support device-native irrigation timer in ZHA | 2026-10-10 |
| `SNZB-03PR2` | [#5429](https://github.com/zigpy/zha-device-handlers/issues/5429) | [Device Support Request] SONOFF SNZB-03PR2 (SenseGuard PIR motion + illuminance) | 2026-10-09 |
| `MINI-ZB1GSP` | [#5208](https://github.com/zigpy/zha-device-handlers/issues/5208) | SONOFF MINI-ZB1GSP | 2026-09-13 |
| `SWV (family)` | [#3298](https://github.com/zigpy/zha-device-handlers/issues/3298) | [Device Support Request] Sonoff SWV-BSP Smart Water Valve | 2026-08-11 |
| `ZBMINIL2` | [#4338](https://github.com/zigpy/zha-device-handlers/issues/4338) | [Device Support Request] Add quirk for Sonoff ZBMINIL2 | 2026-04-04 |
| `SNZB-06P` | [#4348](https://github.com/zigpy/zha-device-handlers/issues/4348) | [Device Support Request] Sonoff SNZB-06P - Light level & Occupancy sensitivity | 2025-09-18 |

## 5. eWeLink CUBE OS reference capabilities

_Vendor-side view: the public JSON behind cube.ewelink.cc/compatibility-check/zigbee (zigbee2cube/supported_devices.json) lists the capabilities eWeLink's CUBE OS exposes per model. CUBE OS itself is closed source (the GitHub repo ships images only), the database is public. 'Gap hints' = a CUBE capability whose keywords also appear in an open PR/issue title for that model._

| Model | Status | CUBE capabilities | Gap hints (open PR/issue) |
|---|---|---|---|
| `01MINIZB` | none | lqi, power, rssi | — |
| `BASICZBR3` | none | lqi, power, rssi | — |
| `DONGLE-E_R` | pr | lqi, rssi | — |
| `DS01` | merged | battery, contact, humidity, lqi, rssi, temperature | — |
| `KF-01` | none | battery, lqi, press, rssi | — |
| `KF01` | none | battery, lqi, press, rssi | — |
| `MS01` | none | battery, lqi, motion, rssi | — |
| `MSO1` | none | battery, lqi, motion, rssi | — |
| `NSPanelP-Router` | none | lqi, rssi | — |
| `S26R2ZB` | none | lqi, power, rssi | — |
| `S31 Lite zb` | none | lqi, power, rssi | — |
| `S40LITE` | none | lqi, power, rssi | — |
| `S60ZBTPF` | merged | lqi, power, rssi, startup | — |
| `S60ZBTPG` | merged | lqi, power, rssi, startup | — |
| `SA-028-1` | none | lqi, power, rssi, startup | — |
| `SA-029-1` | none | lqi, power, rssi, startup | — |
| `SNZB-01` | none | battery, lqi, press, rssi | — |
| `SNZB-01P` | merged | battery, lqi, press, rssi | — |
| `SNZB-02` | none | battery, humidity, lqi, rssi, temperature | — |
| `SNZB-02D` | merged | battery, humidity, identify, lqi, rssi, temperature, thermostat-mode-detect/humidity, thermostat-mode-detect/temperature | — |
| `SNZB-02LD` | merged | battery, identify, lqi, rssi, temperature | — |
| `SNZB-02P` | pr | battery, humidity, identify, lqi, rssi, temperature, thermostat-mode-detect/humidity, thermostat-mode-detect/temperature | — |
| `SNZB-02WD` | merged | battery, humidity, identify, lqi, rssi, temperature | — |
| `SNZB-03` | none | battery, lqi, motion, rssi | — |
| `SNZB-03P` | merged | battery, identify, illumination-level, lqi, motion, rssi | — |
| `SNZB-04` | none | battery, contact, lqi, rssi | — |
| `SNZB-04P` | merged | battery, contact, lqi, rssi, tamper-alert | — |
| `SNZB-05P` | none | battery, lqi, rssi, water-leak | — |
| `SNZB-06P` | merged | illumination-level, lqi, motion, rssi | `illumination-level` → #5473, #5620, #5621, #5710 |
| `SWV` | merged | battery, fault, irrigation/auto-controller, irrigation/work-mode, irrigation/work-status, lqi, power, rssi | — |
| `TH01` | none | battery, contact, humidity, lqi, rssi, temperature | — |
| `TRVZB` | merged | battery, child-lock, lqi, power-percentage/close, power-percentage/open, rssi, temperature, thermostat-remote-source/bind-status, thermostat-remote-source/temp, thermostat-target-setpoint/auto-mode, thermostat-target-setpoint/eco-mode, thermostat-target-setpoint/manual-mode, thermostat/adaptive-recovery-status, thermostat/thermostat-mode, window-detection | `thermostat/adaptive-recovery-status` → #5866, #5868 |
| `WB-01` | none | battery, lqi, press, rssi | — |
| `WB01` | merged | battery, humidity, lqi, press, rssi, temperature | — |
| `Z111PL0H-1JX` | none | lqi, power, rssi, startup | — |
| `ZBCurtain` | none | battery, lqi, motor-clb, motor-control, motor-reverse, percentage, rssi | — |
| `ZBM5-1C-120` | merged | external, fault, lqi, network-led, power, relay-separate, rssi, startup, wire | — |
| `ZBM5-2C-120` | merged | fault, lqi, network-led, rssi, toggle-external/1, toggle-external/2, toggle-relay-separate, toggle-startup/1, toggle-startup/2, toggle-startup/l1, toggle-startup/l2, toggle/1, toggle/2, toggle/l1, toggle/l2, wire | — |
| `ZBM5-3C-120` | merged | fault, lqi, network-led, rssi, toggle-external/1, toggle-external/2, toggle-external/3, toggle-relay-separate, toggle-startup/1, toggle-startup/2, toggle-startup/3, toggle-startup/l1, toggle-startup/l2, toggle-startup/l3, toggle/1, toggle/2, toggle/3, toggle/l1, toggle/l2, toggle/l3, wire | — |
| `ZBMINI-L` | none | lqi, power, rssi, startup | — |
| `ZBMINIL2` | merged | lqi, power, rssi, startup | — |
| `ZBMINIR2` | merged | inching, lqi, network-led, power, press, rssi, startup, switch-mode, transmit-power@boolean | `inching` → #5135, #5317 |
| `ZBMicro` | pr | inching, lqi, power, rssi, startup, transmit-power | — |

## 6. No quirk and no PR

### 6a. Manufacturer-specific — would need a quirk

`SNZT-02B` (Temperature and humidity sensor), `SS-Z2N` (Soil temperature and humidity sensor), `SWV-ZNE` (Zigbee smart water valve), `SWV-ZNU` (Zigbee smart water valve)

### 6b. Standard ZCL — works without a quirk

`01MINIZB` (Zigbee two way smart switch), `BASICZBR3` (Zigbee smart switch), `CK-TLSR8656-SS5-01(7002)` (Motion sensor), `CK-TLSR8656-SS5-01(7003)` (Contact sensor), `CK-TLSR8656-SS5-01(7014)` (Temperature and humidity sensor), `CK-TLSR8656-SS5-01(7037)` (Zigbee CO sensor), `CK-TLSR8656-Z123SE24DY-01(7037)` (Zigbee CO sensor), `KF-01` (Wireless button), `KF01` (Wireless button), `MG1_5RZ` (Zigbee human presence radar (5.8 GHz)), `MS01` (Motion sensor), `MSO1` (Motion sensor), `S26R2ZB` (Zigbee smart plug), `S31 Lite zb` (Zigbee smart plug (US version)), `S40LITE` (15A Zigbee smart plug), `SA-028-1` (Smart Plug), `SA-029-1` (Smart Plug), `SNZB-01` (Wireless button), `SNZB-02` (Temperature and humidity sensor), `SNZB-03` (Motion sensor), `SNZB-04` (Contact sensor), `SNZB-05P` (Zigbee water sensor), `TH01` (Temperature and humidity sensor), `WB-01` (Wireless button), `Z111PL0H-1JX` (Smart Plug), `ZBCurtain` (Zigbee smart curtain motor), `ZBMINI-L` (Zigbee smart switch (no neutral))

### 6c. Dongles, routers and bridges

`CAM-Router`, `Cuber ZLI Router`, `Dongle-MP10_ZBRouter`, `Dongle-M_ZBRouter`, `Dongle-PP10`, `NSPanelP-Router`

_Classification for 6a/6b is a heuristic: it checks whether the Zigbee2MQTT definition uses manufacturer-specific clusters/helpers. It is a hint, not a guarantee._

## 7. How it works

- [scripts/build.py](scripts/build.py) pulls zha-quirks (PyPI + dev), the SONOFF catalog from zigbee-herdsman-converters, the eWeLink CUBE capability JSON, and open PRs/issues from GitHub, then regenerates this README, `CHANGELOG.md` and `data/*.json`.
- [`.github/workflows/update.yml`](.github/workflows/update.yml) runs it every day at 06:00 UTC (and on demand) and commits the refreshed snapshot (timestamp included).
- [`data/last_check.json`](data/last_check.json) holds the last successful check (UTC timestamp, zha-quirks version, dev commit).
- [`AGENTS.md`](AGENTS.md) explains scope, architecture and how to extend the tracker (other vendors, more sources).

## 8. Single-file bundle for pending quirks

[`dist/sonoff_pending_quirks.py`](dist/sonoff_pending_quirks.py) packs the quirk sources of all PR-only models into one file (23 quirks, 25 models, generated 2026-12-26). Copy it into ZHA's `custom_quirks_path`, reload ZHA, done.
- Built from the best open PR per model (non-draft, non-conflicting, newest). Manifest: `dist/bundle_manifest.json`.
- Each quirk runs in its own module namespace: the PR sources reuse class names (`SonoffCluster`, ...).
- A quirk that fails to load is logged and skipped instead of breaking the bundle (e.g. PR #5110, SWV-ZF2, fails on zha-quirks 2.5.x).
- Quirks from PRs that modify a shipped file (currently #5258 `swv.py`) take precedence over the built-in quirk.
- When a model lands in a zha-quirks release it is dropped from the bundle automatically.

### Sources

- [zhaquirks/sonoff](https://github.com/zigpy/zha-device-handlers/tree/dev/zhaquirks/sonoff)
- [Open SONOFF PRs](https://github.com/zigpy/zha-device-handlers/pulls?q=is%3Apr+is%3Aopen+SONOFF+in%3Atitle)
- [Open SONOFF issues](https://github.com/zigpy/zha-device-handlers/issues?q=is%3Aissue+is%3Aopen+SONOFF+in%3Atitle)
- [Zigbee2MQTT SONOFF definitions](https://github.com/Koenkk/zigbee-herdsman-converters/blob/master/src/devices/sonoff.ts)
