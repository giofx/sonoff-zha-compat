# SONOFF × ZHA — quirk status tracker

![last check](dist/badge-last-check.svg) ![ZHA quirks](dist/badge-merged.svg) ![PR only](dist/badge-pr-only.svg) ![license](dist/badge-license.svg)

**Last check:** 2026-12-30 08:14 UTC · zha-quirks `2.5.1` (ships with HA `2026.12.0`) · dev branch `48fb608137ce` · 52 open PRs · 25 open issues  
The tracker runs daily via GitHub Actions; the timestamp is stored in [`data/last_check.json`](data/last_check.json) and in `data/devices.json` (`last_checked_at`), so you can always tell how fresh the data is. Changes over time are in [CHANGELOG.md](CHANGELOG.md).

## Why this project exists

One place to answer one question: **is this SONOFF Zigbee device supported by ZHA, and how well?** Every SONOFF model this tracker can find — in zha-quirks, in the open PRs to zha-device-handlers, in Zigbee2MQTT or in eWeLink CUBE OS — gets the same picture: native quirk (with the first HA release shipping it), PR-only quirk, missing features or fixes, open issues, reference capabilities and remaining gaps. The goal is to check the ZHA status of the whole SONOFF Zigbee line-up at a glance, before buying, pairing or debugging a device.

_Built by an AI agent: this repository is created and maintained by an AI agent (Hermes Agent, Nous Research) from the requests, review and approvals of a human maintainer (Giorgio, [@giofx](https://github.com/giofx)) — see [Origins and authorship](#11-origins-and-authorship)._

**Sections:** [1 Native quirks](#1-supported-in-zha-native-quirk) · [2 PR-only](#2-pr-only-not-in-zha-yet) · [3 Feature gaps](#3-feature-gaps-in-already-supported-devices) · [4 Issues](#4-open-issues-and-feature-requests) · [5 Reference capabilities](#5-reference-capabilities-and-gap-hints) · [6 Firmware](#6-firmware-ota) · [7 No quirk, no PR](#7-no-quirk-and-no-pr) · [8 How it works](#8-how-it-works) · [9 Bundle](#9-single-file-bundle-for-pending-quirks) · [10 License](#10-license) · [11 Authorship](#11-origins-and-authorship)

## Summary

- **31** models ship a native quirk in ZHA.
- **25** models exist only as open PRs (usable as custom quirks).
- **37** models known to Zigbee2MQTT have neither quirk nor PR: 27 are standard ZCL (no quirk needed), 4 look manufacturer-specific (would need a quirk), 6 are dongles/routers.
- **12** supported models still have open PRs for missing features/fixes.
- **43** models have a capability list from eWeLink CUBE OS and **69** have exposes from Zigbee2MQTT; **20** have a reference capability mentioned by an open PR/issue (section 5).
- **36** models have firmware in the ZHA default OTA channels (zigpy-ota `stable` + SONOFF official): **65** versions tracked, **8** queued on zigpy-ota (section 6).
- No quirk does **not** mean incompatible.

## 1. Supported in ZHA (native quirk)

<details>
<summary>Show table — 31 models</summary>

| Model | Description | ZHA since | First HA release | Open PRs (features/fixes) |
|---|---|---|---|---|
| `CK-TLSR8656-SS5-01(7000)` | Wireless button | 1.0.0 (2026-02-25) | 2026.3.0 | — |
| `DS01` | Contact sensor | 0.0.110 (2024-01-30) | 2024.2.0 | — |
| `Dongle-LMG21_ZBRouter` | Dongle Lite Zigbee MG21 (EFR32MG21) with router firmware | 2.4.0 (2026-10-28) | 2026.11.0 | — |
| `MINI-ZB2GS` | Zigbee dual-channel smart switch | 1.1.0 (2026-03-25) | 2026.4.0 | #5651, #4903 |
| `MINI-ZB2GS-L` | Zigbee dual-channel smart switch | 1.2.0 (2026-04-29) | 2026.5.0 | — |
| `MINI-ZBD` | Zigbee smart switch | 1.2.0 (2026-04-29) | 2026.5.0 | #5135 |
| `MINI-ZBRBS` | Zigbee smart roller shutter switch | 1.1.0 (2026-03-25) | 2026.4.0 | #5802 |
| `S60ZBTPF` | Zigbee smart plug | 1.0.1 (2026-03-04) | 2026.3.0 | #4075, #5289, #5068 |
| `S60ZBTPG` | Zigbee smart plug | 1.0.1 (2026-03-04) | 2026.3.0 | #4075, #5069 |
| `SNZB-01M` | Four-way wireless button | 1.1.1 (2026-04-01) | 2026.4.0 | #5889 |
| `SNZB-01P` | Wireless button | 0.0.108 (2023-12-20) | 2024.1.0 | — |
| `SNZB-02D` | Temperature and humidity sensor with screen | 0.0.135 (2025-03-26) | 2025.4.0 | — |
| `SNZB-02DR2` | Temperature and humidity sensor with display and relay control | 1.0.0 (2026-02-25) | 2026.3.0 | #5271 |
| `SNZB-02LD` | Waterproof (IP65) sensor with screen and probe temperature detection | 2.1.0 (2026-06-24) | 2026.7.0 | — |
| `SNZB-02WD` | Waterproof (IP65) temperature and humidity sensor with screen | 0.0.140 (2025-07-30) | 2025.8.0 | — |
| `SNZB-03P` | Zigbee PIR sensor | 2.5.0 (2026-11-25) | 2026.12.0 | — |
| `SNZB-04P` | Contact sensor | 0.0.135 (2025-03-26) | 2025.4.0 | — |
| `SNZB-06P` | Zigbee occupancy sensor | 0.0.110 (2024-01-30) | 2024.2.0 | #5620, #5621 |
| `SWV` | Zigbee smart water valve | 0.0.125 (2024-11-27) | 2024.12.0 | — |
| `TH03-z` | — | 0.0.131 (2025-01-28) | 2025.2.0 | — |
| `TRV-ZBT` | Zigbee thermostatic radiator valve | 2.4.0 (2026-10-28) | 2026.11.0 | #5234, #5667 |
| `TRVZB` | Zigbee thermostatic radiator valve | 0.0.125 (2024-11-27) | 2024.12.0 | #5900, #5906, #5868, #5667, #4792 |
| `WB01` | Wireless button | 0.0.61 (2021-09-13) | 2021.10.0 | — |
| `ZBM5-1C-120` | Zigbee Smart one-channel wall switch (type 80/86) | 1.1.0 (2026-03-25) | 2026.4.0 | — |
| `ZBM5-1C-80/86` | Zigbee Smart one-channel wall switch (type 80/86) | 1.1.0 (2026-03-25) | 2026.4.0 | — |
| `ZBM5-2C-120` | Zigbee Smart two-channel wall switch (type 80/86) | 1.1.0 (2026-03-25) | 2026.4.0 | — |
| `ZBM5-2C-80/86` | Zigbee Smart two-channel wall switch (type 80/86) | 1.1.0 (2026-03-25) | 2026.4.0 | — |
| `ZBM5-3C-120` | Zigbee Smart three-channel wall switch (type 80/86) | 1.1.0 (2026-03-25) | 2026.4.0 | — |
| `ZBM5-3C-80/86` | Zigbee Smart three-channel wall switch (type 80/86) | 1.1.0 (2026-03-25) | 2026.4.0 | — |
| `ZBMINIL2` | Zigbee smart switch (no neutral) | 2.3.0 (2026-09-29) | 2026.10.0 | #5704, #5780 |
| `ZBMINIR2` | Zigbee smart switch | 0.0.125 (2024-11-27) | 2024.12.0 | #5317, #4903, #5135 |

</details>

## 2. PR-only (not in ZHA yet)

<details>
<summary>Show table — 25 models, 35 PRs</summary>

| Model | Description | PR | Why still open | Age (d) | Last activity | Approvals |
|---|---|---|---|---|---|---|
| `BASIC-ZB1GSP` | Zigbee smart plug with power monitoring | [#5033](https://github.com/zigpy/zha-device-handlers/pull/5033) | Awaiting maintainer review | 219 | 2026-05-25 (other) | 0 |
| `DONGLE-E_R` | Sonoff Zigbee 3.0 USB Dongle Plus (EFR32MG21) with router firmware | [#5564](https://github.com/zigpy/zha-device-handlers/pull/5564) | Awaiting maintainer review | 64 | 2026-10-27 (other) | 0 |
| `Dongle-PMG24_ZBRouter` | Zigbee Dongle Plus MG24 (EFR32MG24) with router firmware | [#5565](https://github.com/zigpy/zha-device-handlers/pull/5565) | Awaiting maintainer review | 64 | 2026-10-27 (other) | 0 |
| `MINI-ZB1GP` | Zigbee smart power monitoring sensor | [#5155](https://github.com/zigpy/zha-device-handlers/pull/5155) | Approved — awaiting merge | 177 | 2026-12-29 (other) | 1 |
|  |  | [#5186](https://github.com/zigpy/zha-device-handlers/pull/5186) | Awaiting maintainer review | 163 | 2026-11-16 (other) | 0 |
| `MINI-ZB1GS` | Zigbee smart switch | [#5186](https://github.com/zigpy/zha-device-handlers/pull/5186) | Awaiting maintainer review | 163 | 2026-11-16 (other) | 0 |
| `MINI-ZB1GSP` | Zigbee smart switch with power monitoring | [#5155](https://github.com/zigpy/zha-device-handlers/pull/5155) | Approved — awaiting merge | 177 | 2026-12-29 (other) | 1 |
|  |  | [#5186](https://github.com/zigpy/zha-device-handlers/pull/5186) | Awaiting maintainer review | 163 | 2026-11-16 (other) | 0 |
| `MINI-ZBDIM` | Zigbee smart mini dimmer switch | [#5759](https://github.com/zigpy/zha-device-handlers/pull/5759) | Awaiting maintainer review | 40 | 2026-12-19 (other) | 0 |
|  |  | [#4492](https://github.com/zigpy/zha-device-handlers/pull/4492) | Awaiting maintainer review | 411 | 2026-10-08 (other) | 0 |
| `S61SZBTPB` | Zigbee smart plug with power monitoring | [#5298](https://github.com/zigpy/zha-device-handlers/pull/5298) | Awaiting maintainer review | 118 | 2026-09-03 (other) | 0 |
| `SNZB-02B` | Temperature and humidity sensor | [#5783](https://github.com/zigpy/zha-device-handlers/pull/5783) | Awaiting maintainer review | 38 | 2026-11-22 (other) | 0 |
|  |  | [#5340](https://github.com/zigpy/zha-device-handlers/pull/5340) | Merge conflicts | 107 | 2026-12-12 (other) | 1 |
| `SNZB-02M` | Temperature and humidity sensor | [#5955](https://github.com/zigpy/zha-device-handlers/pull/5955) | Awaiting maintainer review | 21 | 2026-12-10 (author) | 0 |
|  |  | [#4263](https://github.com/zigpy/zha-device-handlers/pull/4263) | Awaiting maintainer review | 503 | 2026-11-19 (other) | 0 |
| `SNZB-02P` | Temperature and humidity sensor | [#4263](https://github.com/zigpy/zha-device-handlers/pull/4263) | Awaiting maintainer review | 503 | 2026-11-19 (other) | 0 |
| `SNZB-02UL` | E-ink screen temperature and humidity sensor | [#5340](https://github.com/zigpy/zha-device-handlers/pull/5340) | Merge conflicts | 107 | 2026-12-12 (other) | 1 |
| `SNZB-03PR2` | Zigbee PIR sensor | [#4714](https://github.com/zigpy/zha-device-handlers/pull/4714) | Awaiting maintainer review | 331 | 2026-12-16 (other) | 0 |
| `SNZB-04PR2` | Contact sensor | [#5131](https://github.com/zigpy/zha-device-handlers/pull/5131) | Awaiting maintainer review | 184 | 2026-11-09 (other) | 0 |
|  |  | [#5690](https://github.com/zigpy/zha-device-handlers/pull/5690) | Awaiting maintainer review | 51 | 2026-12-12 (other) | 0 |
|  |  | [#4263](https://github.com/zigpy/zha-device-handlers/pull/4263) | Awaiting maintainer review | 503 | 2026-11-19 (other) | 0 |
| `SNZB-06P24` | Zigbee occupancy sensor with illuminance | [#4907](https://github.com/zigpy/zha-device-handlers/pull/4907) | Awaiting maintainer review | 267 | 2026-10-24 (author) | 0 |
| `SNZB-09P` | Siren | [#5136](https://github.com/zigpy/zha-device-handlers/pull/5136) | Awaiting maintainer review | 181 | 2026-11-16 (other) | 0 |
| `SNZB-SSZ2N` | — | [#5997](https://github.com/zigpy/zha-device-handlers/pull/5997) | Awaiting maintainer review | 17 | 2026-12-14 (author) | 0 |
| `SNZT-03P` | Smart Motion Sensor | [#5418](https://github.com/zigpy/zha-device-handlers/pull/5418) | Awaiting maintainer review | 83 | 2026-10-08 (other) | 0 |
| `SNZT-04P` | Smart Door/Window Sensor | [#5419](https://github.com/zigpy/zha-device-handlers/pull/5419) | Awaiting maintainer review | 83 | 2026-10-08 (other) | 0 |
| `SWV-ZF2` | Zigbee dual-channel smart water valve | [#5110](https://github.com/zigpy/zha-device-handlers/pull/5110) | Awaiting maintainer review | 191 | 2026-07-30 (author) | 0 |
| `SWV-ZFE` | Zigbee smart water valve | [#4927](https://github.com/zigpy/zha-device-handlers/pull/4927) | Awaiting maintainer review | 258 | 2026-09-28 (other) | 0 |
|  |  | [#5114](https://github.com/zigpy/zha-device-handlers/pull/5114) | Awaiting maintainer review | 190 | 2026-10-01 (other) | 0 |
|  |  | [#5258](https://github.com/zigpy/zha-device-handlers/pull/5258) | Merge conflicts | 135 | 2026-08-17 (other) | 0 |
| `SWV-ZFU` | Zigbee smart water valve | [#5258](https://github.com/zigpy/zha-device-handlers/pull/5258) | Merge conflicts | 135 | 2026-08-17 (other) | 0 |
| `TP-WGZBA` | Zigbee thermostat panel | [#5201](https://github.com/zigpy/zha-device-handlers/pull/5201) | Awaiting maintainer review | 159 | 2026-12-20 (other) | 0 |
| `TRV-ZBL` | Zigbee thermostatic radiator valve | [#6015](https://github.com/zigpy/zha-device-handlers/pull/6015) | Awaiting maintainer review | 14 | 2026-12-21 (author) | 0 |
|  |  | [#5740](https://github.com/zigpy/zha-device-handlers/pull/5740) | Awaiting maintainer review | 43 | 2026-12-21 (other) | 0 |
| `ZBMicro` | Zigbee USB repeater plug | [#5703](https://github.com/zigpy/zha-device-handlers/pull/5703) | Awaiting maintainer review | 48 | 2026-11-12 (other) | 0 |

</details>

## 3. Feature gaps in already-supported devices

_Open PRs that add missing functionality or fix behaviour on models ZHA already supports._

<details>
<summary>Show feature-gap PRs — 12 models</summary>

**`MINI-ZB2GS`**

- [#5651](https://github.com/zigpy/zha-device-handlers/pull/5651) — Add single click, double click, long press and follow on/off triggers for SONOFF MINI-ZB2GS (Awaiting maintainer review)
- [#4903](https://github.com/zigpy/zha-device-handlers/pull/4903) — Add button event entities to Sonoff ZBMINIR2 and MINI-ZB2GS, disable "Opening" sensor by default (Awaiting maintainer review)

**`MINI-ZBD`**

- [#5135](https://github.com/zigpy/zha-device-handlers/pull/5135) — Add inching support for Sonoff ZBMINIR2 / MINI-ZBD (Approved — awaiting merge)

**`MINI-ZBRBS`**

- [#5802](https://github.com/zigpy/zha-device-handlers/pull/5802) — Add single switch mode to SONOFF MINI-ZBRBS quirk (Awaiting maintainer review)

**`S60ZBTPF`**

- [#4075](https://github.com/zigpy/zha-device-handlers/pull/4075) — Add overload protection settings for Sonoff S60ZBTPF and S60ZBTPG (Merge conflicts)
- [#5289](https://github.com/zigpy/zha-device-handlers/pull/5289) — Add protection, network LED and energy entities for Sonoff S60ZBTPF (Merge conflicts)
- [#5068](https://github.com/zigpy/zha-device-handlers/pull/5068) — Add overload protection settings for Sonoff S60ZBTPF (Merge conflicts)

**`S60ZBTPG`**

- [#4075](https://github.com/zigpy/zha-device-handlers/pull/4075) — Add overload protection settings for Sonoff S60ZBTPF and S60ZBTPG (Merge conflicts)
- [#5069](https://github.com/zigpy/zha-device-handlers/pull/5069) — Add dedicated SONOFF S60ZBTPG smart plug quirk with overload protection (Merge conflicts)

**`SNZB-01M`**

- [#5889](https://github.com/zigpy/zha-device-handlers/pull/5889) — Add the hold to the SONOFF SNZB-01M button event entities (Awaiting maintainer review)

**`SNZB-02DR2`**

- [#5271](https://github.com/zigpy/zha-device-handlers/pull/5271) — Split SONOFF SNZB-02DR2 into a dedicated quirk with external sensor entities (Awaiting maintainer review)

**`SNZB-06P`**

- [#5620](https://github.com/zigpy/zha-device-handlers/pull/5620) — Add report-only attributes to keep the Sonoff SNZB-06P illumination sensor (Awaiting maintainer review)
- [#5621](https://github.com/zigpy/zha-device-handlers/pull/5621) — Keep the Sonoff SNZB-06P illumination sensor and stop ZHA reading it (Draft)

**`TRV-ZBT`**

- [#5234](https://github.com/zigpy/zha-device-handlers/pull/5234) — Add quirk for SONOFF TRV-ZBT (Awaiting maintainer review)
- [#5667](https://github.com/zigpy/zha-device-handlers/pull/5667) — Update Sonoff TRVZB/TRV-ZBT add additional attribute and documentation (Awaiting maintainer review)

**`TRVZB`**

- [#5900](https://github.com/zigpy/zha-device-handlers/pull/5900) — Program the weekly schedule of the Sonoff TRVZB (Draft)
- [#5906](https://github.com/zigpy/zha-device-handlers/pull/5906) — Fix the day of the week of the Sonoff TRVZB (Approved — awaiting merge)
- [#5868](https://github.com/zigpy/zha-device-handlers/pull/5868) — Use 0x6013 for Sonoff TRVZB adaptive mode on firmware 1.4.9 (Draft)
- [#5667](https://github.com/zigpy/zha-device-handlers/pull/5667) — Update Sonoff TRVZB/TRV-ZBT add additional attribute and documentation (Awaiting maintainer review)
- [#4792](https://github.com/zigpy/zha-device-handlers/pull/4792) — Limit Sonoff TRVZB entities for installed firmware (Draft)

**`ZBMINIL2`**

- [#5704](https://github.com/zigpy/zha-device-handlers/pull/5704) — Add external trigger mode to Sonoff ZBMINIL2 (Awaiting maintainer review)
- [#5780](https://github.com/zigpy/zha-device-handlers/pull/5780) — Expose the external switch trigger mode for Sonoff ZBMINI L2 (Awaiting maintainer review)

**`ZBMINIR2`**

- [#5317](https://github.com/zigpy/zha-device-handlers/pull/5317) — Add inching, power-on delay and action events for Sonoff ZBMINIR2 (Changes requested)
- [#4903](https://github.com/zigpy/zha-device-handlers/pull/4903) — Add button event entities to Sonoff ZBMINIR2 and MINI-ZB2GS, disable "Opening" sensor by default (Awaiting maintainer review)
- [#5135](https://github.com/zigpy/zha-device-handlers/pull/5135) — Add inching support for Sonoff ZBMINIR2 / MINI-ZBD (Approved — awaiting merge)

**Family-wide PRs (not tied to one model)**

- `ZBM5 (family)` — [#5149](https://github.com/zigpy/zha-device-handlers/pull/5149) — Add network LED for Sonoff ZBM5 switches (Awaiting maintainer review)
- `ZBM5 (family)` — [#5891](https://github.com/zigpy/zha-device-handlers/pull/5891) — Add fast click switch and double/long press triggers to SONOFF ZBM5 (Merge conflicts)
- `SWV (family)` — [#5378](https://github.com/zigpy/zha-device-handlers/pull/5378) — Add timed watering support for Sonoff SWV (Awaiting maintainer review)
- `SWV (family)` — [#5114](https://github.com/zigpy/zha-device-handlers/pull/5114) — Add SONOFF SWV smart water valve (SWV-ZFE/ZFU/ZNE/ZNU) (Awaiting maintainer review)

</details>

## 4. Open issues and feature requests

<details>
<summary>Show issues — 25 open</summary>

| Model | Issue | Title | Labels | Updated |
|---|---|---|---|---|
| `MINI-ZBDIM` | [#4890](https://github.com/zigpy/zha-device-handlers/issues/4890) | [Device Support Request] Sonoff MINI-ZBDIM | device support request | 2026-12-19 |
| `ZBM5 (family)` | [#5915](https://github.com/zigpy/zha-device-handlers/issues/5915) | [Device Support Request] SONOFF ZBM5 - New features in firmware v1.0.9 and newer | device support request | 2026-12-18 |
| `SWV (family)` | [#4340](https://github.com/zigpy/zha-device-handlers/issues/4340) | [Device Support Request] Sonoff SWV Smart Water Valve - timer function | device support request | 2026-12-13 |
| `TP-WGZBA` | [#5979](https://github.com/zigpy/zha-device-handlers/issues/5979) | Wandthermostat Sonoff TP-WGZBA Home Assitant ZHA Custom | custom quirk available, bot: PR open | 2026-12-11 |
| `TRVZB` | [#5839](https://github.com/zigpy/zha-device-handlers/issues/5839) | [Feature request] Sonoff TRVZB: expose valve calibration trigger and display error code (F0-F5) | — | 2026-12-08 |
| `TRVZB` | [#5866](https://github.com/zigpy/zha-device-handlers/issues/5866) | [BUG] Sonoff TRVZB: adaptive mode switch has no effect on firmware 1.4.9 (0x00001409), device uses 0x6013 now | support, bot: needs maintainer, bot: likely invalid | 2026-12-06 |
| `(unmatched)` | [#3851](https://github.com/zigpy/zha-device-handlers/issues/3851) | [Device Support Request] Sonoff TRV - addition of schedule | device support request | 2026-12-05 |
| `TRVZB` | [#5905](https://github.com/zigpy/zha-device-handlers/issues/5905) | [BUG] Sonoff TRVZB is 2 days behind in the week: it expects the time in seconds since 1970 | waiting for reply, bot: PR open | 2026-12-05 |
| `SNZB-03P` | [#5810](https://github.com/zigpy/zha-device-handlers/issues/5810) | Remove the IAS Zone motion entity from the Sonoff SNZB-03P quirk after a transition period | breaking change | 2026-11-27 |
| `SNZB-02DR2` | [#5832](https://github.com/zigpy/zha-device-handlers/issues/5832) | [Device Support Request] SONOFF SNZB-02DR2 (AirGuard TH) firmware 1.0.5 – remote sources (EXT1/EXT2) humidity and slot 2 not writable | device support request | 2026-11-25 |
| `MINI-ZB1GSP` | [#5782](https://github.com/zigpy/zha-device-handlers/issues/5782) | [BUG] SONOFF MINI-ZB1GSP repeatedly becomes unavailable after firmware 0x00001207 update | needs more information, waiting for reply, possible bug, bot: unclear | 2026-11-24 |
| `SNZB-06P` | [#5710](https://github.com/zigpy/zha-device-handlers/issues/5710) | SONOFF SNZB-06P (fw 1.0.6 / 0x00001006): illumination entity never updates, last_illumination_state (0xFC11/0x2001) marked unsupported | duplicate, bot: PR open | 2026-11-13 |
| `BASICZBR3` | [#4163](https://github.com/zigpy/zha-device-handlers/issues/4163) | [BUG] HA Green/Sonoff BASICZBR3: Incorrect action behavior | support, possible bug, bot: likely invalid | 2026-11-09 |
| `SNZB-02` | [#4167](https://github.com/zigpy/zha-device-handlers/issues/4167) | [BUG] HA Green/Sonoff SNZB-02 - Temperature not updating | support, possible bug, bot: likely invalid | 2026-11-09 |
| `SNZB-04`, `SNZB-04P` | [#4222](https://github.com/zigpy/zha-device-handlers/issues/4222) | [BUG] Sonoff SNZB-04P and SNZB-04 (DS01) becoming unavailable | waiting for reply, support, possible bug, bot: likely invalid | 2026-11-09 |
| `(unmatched)` | [#4475](https://github.com/zigpy/zha-device-handlers/issues/4475) | [BUG] SONOFF Zigbee 3.0 USB dongle Plus (E) with router firmware [Min mireds is 0, setting to 153] | duplicate, waiting for reply, possible bug, bot: PR open | 2026-10-30 |
| `SNZB-06P` | [#5473](https://github.com/zigpy/zha-device-handlers/issues/5473) | [BUG] SONOFF SNZB-06P – Last illumination state disappears in ZHA (UNSUPPORTED_ATTRIBUTE 0x2001) | waiting for reply, possible bug, bot: needs maintainer, bot: PR open | 2026-10-29 |
| `TRVZB` | [#4623](https://github.com/zigpy/zha-device-handlers/issues/4623) | [BUG] Sonoff TRVZB (FW 1.4.1) missing "heat" in hvac_modes (ZHA) | waiting for reply, ZHA lib, possible bug, bot: likely invalid | 2026-10-29 |
| `SNZB-09P` | [#5310](https://github.com/zigpy/zha-device-handlers/issues/5310) | [Device Support Request] SONOFF SNZB-09P Zigbee Siren - no quirk, strobe/tone non-functional via standard IAS WD | — | 2026-10-29 |
| `SWV-ZFE` | [#5434](https://github.com/zigpy/zha-device-handlers/issues/5434) | [Device Support Request] SONOFF SWV-ZFE – Support device-native irrigation timer in ZHA | device support request | 2026-10-10 |
| `SNZB-03PR2` | [#5429](https://github.com/zigpy/zha-device-handlers/issues/5429) | [Device Support Request] SONOFF SNZB-03PR2 (SenseGuard PIR motion + illuminance) | device support request | 2026-10-09 |
| `MINI-ZB1GSP` | [#5208](https://github.com/zigpy/zha-device-handlers/issues/5208) | SONOFF MINI-ZB1GSP | device support request | 2026-09-13 |
| `SWV (family)` | [#3298](https://github.com/zigpy/zha-device-handlers/issues/3298) | [Device Support Request] Sonoff SWV-BSP Smart Water Valve | device support request | 2026-08-11 |
| `ZBMINIL2` | [#4338](https://github.com/zigpy/zha-device-handlers/issues/4338) | [Device Support Request] Add quirk for Sonoff ZBMINIL2 | device support request | 2026-04-04 |
| `SNZB-06P` | [#4348](https://github.com/zigpy/zha-device-handlers/issues/4348) | [Device Support Request] Sonoff SNZB-06P - Light level & Occupancy sensitivity | device support request | 2025-09-18 |

</details>

## 5. Reference capabilities and gap hints

_Two independent references for what a model can do: eWeLink's CUBE OS database (public JSON behind cube.ewelink.cc/compatibility-check/zigbee, `zigbee2cube/supported_devices.json`) and Zigbee2MQTT's `Exposes` from the zigbee2mqtt.io device docs. 'Gap hints' = a reference capability whose keyword also appears in an open PR/issue title for the model._

<details>
<summary>Show table — 81 models</summary>

| Model | Status | CUBE capabilities | Z2M exposes | Gap hints (open PR/issue) |
|---|---|---|---|---|
| `01MINIZB` | none | lqi, power, rssi | — | — |
| `BASIC-ZB1GSP` | pr | — | Switch, Power-on behavior, Inching control set, Network indicator, Power, Current, Voltage, Energy today … (+21 more) | — |
| `BASICZBR3` | none | lqi, power, rssi | Switch | — |
| `CK-TLSR8656-SS5-01(7000)` | merged | — | Battery, Voltage, Action | — |
| `CK-TLSR8656-SS5-01(7002)` | none | — | Battery, Voltage, Occupancy, Battery low | — |
| `CK-TLSR8656-SS5-01(7003)` | none | — | Battery, Voltage, Contact, Battery low | — |
| `CK-TLSR8656-SS5-01(7014)` | none | — | Battery, Temperature, Humidity, Voltage | — |
| `CK-TLSR8656-SS5-01(7037)` | none | — | Battery, Voltage, Carbon monoxide, Co | — |
| `CK-TLSR8656-Z123SE24DY-01(7037)` | none | — | Battery, Voltage, Carbon monoxide, Co | — |
| `DONGLE-E_R` | pr | lqi, rssi | — | — |
| `DS01` | merged | battery, contact, humidity, lqi, rssi, temperature | Battery, Voltage, Contact, Battery low | — |
| `KF-01` | none | battery, lqi, press, rssi | — | — |
| `KF01` | none | battery, lqi, press, rssi | — | — |
| `MG1_5RZ` | none | — | Occupancy, Occupied to unoccupied delay, Unoccupied to occupied delay, Occupancy sensitivity | — |
| `MINI-ZB1GP` | pr | — | Network indicator, Turbo mode, Power, Current, Voltage, Energy today, Export energy today, Energy this month … (+6 more) | — |
| `MINI-ZB1GS` | pr | — | Switch, Power-on behavior, Network indicator, Turbo mode, Inching control set, Delayed power on state, Delayed power on time, External trigger mode … (+3 more) | — |
| `MINI-ZB1GSP` | pr | — | Switch, Power-on behavior, Network indicator, Turbo mode, Inching control set, Delayed power on state, Delayed power on time, External trigger mode … (+18 more) | — |
| `MINI-ZB2GS` | merged | — | Action, Switch (l1 endpoint), Switch (l2 endpoint), Power-on behavior (enum, l1 endpoint), Power-on behavior (enum, l2 endpoint), External trigger mode (enum, l1 endpoint), External trigger mode (enum, l2 endpoint), Detach relay mode … (+12 more) | — |
| `MINI-ZB2GS-L` | merged | — | Action, Switch (l1 endpoint), Switch (l2 endpoint), Power-on behavior (enum, l1 endpoint), Power-on behavior (enum, l2 endpoint), External trigger mode (enum, l1 endpoint), External trigger mode (enum, l2 endpoint), Detach relay mode … (+4 more) | — |
| `MINI-ZBD` | merged | — | Switch, Power-on behavior, Network indicator, Turbo mode, Delayed power on state, Delayed power on time, Detach relay mode, External trigger mode … (+2 more) | `Inching control set` → #5135 |
| `MINI-ZBDIM` | pr | — | Light, Power-on behavior, Current, Voltage, Power, Delayed power on state, Delayed power on time, Inching control set … (+9 more) | `Dimmer transition time` → #4492, #5759 |
| `MINI-ZBRBS` | merged | — | Cover, Motor travel calibration action, Motor travel calibration status, Moving, External trigger mode, Single switch mode | `Single switch mode` → #5802 |
| `MS01` | none | battery, lqi, motion, rssi | Identify, Battery, Occupancy, Battery low | — |
| `MSO1` | none | battery, lqi, motion, rssi | — | — |
| `NSPanelP-Router` | none | lqi, rssi | — | — |
| `S26R2ZB` | none | lqi, power, rssi | Switch | — |
| `S31 Lite zb` | none | lqi, power, rssi | — | — |
| `S40LITE` | none | lqi, power, rssi | — | — |
| `S60ZBTPF` | merged | lqi, power, rssi, startup | Energy, Switch, Power-on behavior, Network indicator, Current, Voltage, Power, Energy yesterday … (+5 more) | `Energy` → #5289; `Network indicator` → #5289; `Energy yesterday` → #5289; `Energy today` → #5289; `Energy this month` → #5289; `Overload protection` → #4075, #5068, #5289 |
| `S60ZBTPG` | merged | lqi, power, rssi, startup | Energy, Switch, Power-on behavior, Network indicator, Current, Voltage, Power, Energy yesterday … (+5 more) | `Overload protection` → #4075, #5069 |
| `S61SZBTPB` | pr | — | Switch, Power-on behavior, Network indicator, Power, Current, Voltage, Total energy consumption, Energy today … (+14 more) | — |
| `SA-028-1` | none | lqi, power, rssi, startup | — | — |
| `SA-029-1` | none | lqi, power, rssi, startup | — | — |
| `SNZB-01` | none | battery, lqi, press, rssi | Battery, Voltage, Action | — |
| `SNZB-01M` | merged | — | Battery, Action | — |
| `SNZB-01P` | merged | battery, lqi, press, rssi | Battery, Voltage, Action | — |
| `SNZB-02` | none | battery, humidity, lqi, rssi, temperature | Battery, Temperature, Humidity, Voltage | — |
| `SNZB-02B` | pr | — | Battery, Temperature, Humidity, Dew point, Vpd, Temperature calibration, Humidity calibration | — |
| `SNZB-02D` | merged | battery, humidity, identify, lqi, rssi, temperature, thermostat-mode-detect/humidity, thermostat-mode-detect/temperature | Battery, Temperature, Humidity, Comfort temperature min, Comfort temperature max, Comfort humidity min, Comfort humidity max, Temperature units … (+2 more) | — |
| `SNZB-02DR2` | merged | — | Battery, Voltage, Temperature, Humidity, Remote source status, Source 1 temperature, Source 1 temperature state, Source 1 humidity … (+12 more) | `Remote source status` → #5832 |
| `SNZB-02LD` | merged | battery, identify, lqi, rssi, temperature | Battery, Temperature, Temperature units, Temperature calibration | — |
| `SNZB-02M` | pr | — | Battery, Temperature, Humidity, Pressure, Dew point, Vpd, Temperature calibration, Humidity calibration … (+1 more) | `Pressure` → #5955; `Pressure calibration` → #5955 |
| `SNZB-02P` | pr | battery, humidity, identify, lqi, rssi, temperature, thermostat-mode-detect/humidity, thermostat-mode-detect/temperature | Battery, Temperature, Humidity, Temperature calibration, Humidity calibration | — |
| `SNZB-02UL` | pr | — | Battery, Temperature, Humidity, Dew point, Vpd, Remote sensors state, Remote temperature, Remote humidity … (+10 more) | `Remote sensors state` → #5340 |
| `SNZB-02WD` | merged | battery, humidity, identify, lqi, rssi, temperature | Battery, Voltage, Temperature, Humidity, Temperature units, Temperature calibration, Humidity calibration | — |
| `SNZB-03` | none | battery, lqi, motion, rssi | Battery, Voltage, Occupancy, Battery low | — |
| `SNZB-03P` | merged | battery, identify, illumination-level, lqi, motion, rssi | Occupancy, Motion timeout, Illumination, Battery, Voltage | — |
| `SNZB-03PR2` | pr | — | Occupancy, Illuminance, Battery, Detection Duration, Illumination calibration | `Illuminance` → #5429 |
| `SNZB-04` | none | battery, contact, lqi, rssi | Battery, Voltage, Contact, Battery low | — |
| `SNZB-04P` | merged | battery, contact, lqi, rssi, tamper-alert | Contact, Battery low, Tamper, Battery, Voltage | — |
| `SNZB-04PR2` | pr | — | Contact, Battery low, Tamper, Battery, Voltage | `Tamper` → #5131, #5690 |
| `SNZB-05P` | none | battery, lqi, rssi, water-leak | Battery, Water leak, Battery low | — |
| `SNZB-06P` | merged | illumination-level, lqi, motion, rssi | Occupancy, Occupancy timeout, Occupancy sensitivity, Illumination | `illumination-level` → #5473, #5620, #5621, #5710; `Occupancy` → #4348; `Occupancy timeout` → #4348; `Occupancy sensitivity` → #4348; `Illumination` → #5473, #5620, #5621, #5710 |
| `SNZB-06P24` | pr | — | Illuminance, Occupancy, Occupancy timeout, Zone 1 (0m-1m), Zone 2 (1m-1.5m), Zone 3 (1.5m-2m), Zone 4 (2m-2.5m), Zone 5 (2.5m-3m) … (+6 more) | — |
| `SNZB-09P` | pr | — | Siren on, Power supply mode, Battery, Alarm sound enable, Alarm light enable, Tamper, Alarm sound type, Alarm volume level … (+1 more) | `Siren on` → #5136, #5310 |
| `SNZT-02B` | none | — | Battery, Temperature, Humidity, Dew point, Vpd, Temperature calibration, Humidity calibration | — |
| `SNZT-03P` | pr | — | Occupancy, Illuminance, Battery, Detection Duration, Illumination calibration | — |
| `SNZT-04P` | pr | — | Contact, Tamper, Battery | — |
| `SS-Z2N` | none | — | Refresh measurements, Battery, Temperature, Soil moisture, Temperature calibration, Humidity calibration, Measure interval, Comfort temperature min … (+16 more) | — |
| `SWV` | merged | battery, fault, irrigation/auto-controller, irrigation/work-mode, irrigation/work-status, lqi, power, rssi | Flow, Battery, Switch, Current device status, Auto close when water shortage, Cyclic timed irrigation, Cyclic quantitative irrigation, Real time irrigation duration … (+5 more) | — |
| `SWV-ZF2` | pr | — | Flow, Battery, Switch (1 endpoint), Switch (2 endpoint), Child lock, Valve abnormal state, Water flow unit, Irrigation duration … (+29 more) | `Valve abnormal state` → #5110; `Water flow unit` → #5110; `Valve alarm settings` → #5110 |
| `SWV-ZFE` | pr | — | Battery, Switch, Child lock, Valve abnormal state, Water flow unit, Irrigation duration, Irrigation mode, Irrigation amount … (+18 more) | `Valve abnormal state` → #4927, #5114, #5258; `Water flow unit` → #4927, #5114, #5258; `Irrigation duration` → #5434; `Irrigation mode` → #5434; `Irrigation amount` → #5434; `Irrigation plan settings` → #5434; `Irrigation plan report` → #5434; `Irrigation plan remove` → #5434; `Irrigation schedule status` → #5434; `Actual irrigation amount` → #5434; `Valve alarm settings` → #4927, #5114, #5258; `Real time irrigation duration` → #5434; `Real time irrigation volume` → #5434; `Hour irrigation duration` → #5434; `Hour irrigation volume` → #5434; `Read irrigation history` → #5434 |
| `SWV-ZFU` | pr | — | Battery, Switch, Child lock, Valve abnormal state, Water flow unit, Irrigation duration, Irrigation mode, Irrigation amount … (+18 more) | `Valve abnormal state` → #5258; `Water flow unit` → #5258; `Valve alarm settings` → #5258 |
| `SWV-ZNE` | none | — | Battery, Switch, Child lock, Irrigation duration, Irrigation plan settings, Irrigation plan report, Irrigation plan remove, Irrigation schedule status … (+9 more) | — |
| `SWV-ZNU` | none | — | Battery, Switch, Child lock, Irrigation duration, Irrigation plan settings, Irrigation plan report, Irrigation plan remove, Irrigation schedule status … (+9 more) | — |
| `TH01` | none | battery, contact, humidity, lqi, rssi, temperature | Battery, Temperature, Humidity, Voltage | — |
| `TP-WGZBA` | pr | — | Climate, Child lock, Open window, Open window detected, Frost protection temperature, Schedule active group, Schedule group to edit, Weekly schedule sunday … (+32 more) | — |
| `TRV-ZBL` | pr | — | Climate, Battery, Fault status, Screen orientation, Child lock, Open window, Frost protection temperature, Temperature sensor … (+29 more) | `Valve opening limit voltage` → #5740; `Valve closing limit voltage` → #5740; `Valve motor running voltage` → #5740; `Heating valve position` → #5740; `Idle valve position` → #5740; `Low battery valve state` → #5740; `Valve travel calibration` → #5740 |
| `TRV-ZBT` | merged | — | Climate, Battery, Fault status, Screen direction, Child lock, Open window, Frost protection temperature, Temperature sensor … (+33 more) | — |
| `TRVZB` | merged | battery, child-lock, lqi, power-percentage/close, power-percentage/open, rssi, temperature, thermostat-remote-source/bind-status, thermostat-remote-source/temp, thermostat-target-setpoint/auto-mode, thermostat-target-setpoint/eco-mode, thermostat-target-setpoint/manual-mode, thermostat/adaptive-recovery-status, thermostat/thermostat-mode, window-detection | Climate, Battery, Timer mode target temp, Temporary mode duration, Temporary mode, Child lock, Open window, Frost protection temperature … (+19 more) | `thermostat/adaptive-recovery-status` → #5866, #5868; `Valve opening limit voltage` → #4792, #5839; `Valve closing limit voltage` → #4792, #5839; `Valve motor running voltage` → #5839; `Valve opening degree` → #5839; `Valve closing degree` → #5839; `Weekly schedule sunday` → #5900; `Weekly schedule monday` → #5900; `Weekly schedule tuesday` → #5900; `Weekly schedule wednesday` → #5900; `Weekly schedule thursday` → #5900; `Weekly schedule friday` → #5900; `Weekly schedule saturday` → #5900 |
| `WB-01` | none | battery, lqi, press, rssi | — | — |
| `WB01` | merged | battery, humidity, lqi, press, rssi, temperature | — | — |
| `Z111PL0H-1JX` | none | lqi, power, rssi, startup | Switch | — |
| `ZBCurtain` | none | battery, lqi, motor-clb, motor-control, motor-reverse, percentage, rssi | Cover, Battery | — |
| `ZBM5-1C-120` | merged | external, fault, lqi, network-led, power, relay-separate, rssi, startup, wire | Switch, Power-on behavior, Device work mode, Network indicator, Detach relay mode, Action | — |
| `ZBM5-2C-120` | merged | fault, lqi, network-led, rssi, toggle-external/1, toggle-external/2, toggle-relay-separate, toggle-startup/1, toggle-startup/2, toggle-startup/l1, toggle-startup/l2, toggle/1, toggle/2, toggle/l1, toggle/l2, wire | Switch (l1 endpoint), Switch (l2 endpoint), Power-on behavior (enum, l1 endpoint), Power-on behavior (enum, l2 endpoint), Device work mode, Network indicator, Detach relay mode, Action | — |
| `ZBM5-3C-120` | merged | fault, lqi, network-led, rssi, toggle-external/1, toggle-external/2, toggle-external/3, toggle-relay-separate, toggle-startup/1, toggle-startup/2, toggle-startup/3, toggle-startup/l1, toggle-startup/l2, toggle-startup/l3, toggle/1, toggle/2, toggle/3, toggle/l1, toggle/l2, toggle/l3, wire | Switch (l1 endpoint), Switch (l2 endpoint), Switch (l3 endpoint), Power-on behavior (enum, l1 endpoint), Power-on behavior (enum, l2 endpoint), Power-on behavior (enum, l3 endpoint), Device work mode, Network indicator … (+2 more) | — |
| `ZBMINI-L` | none | lqi, power, rssi, startup | Switch, Power-on behavior | — |
| `ZBMINIL2` | merged | lqi, power, rssi, startup | Switch, Power-on behavior, External trigger mode | `External trigger mode` → #5704, #5780 |
| `ZBMINIR2` | merged | inching, lqi, network-led, power, press, rssi, startup, switch-mode, transmit-power@boolean | Switch, Power-on behavior, Network indicator, Turbo mode, Delayed power on state, Delayed power on time, Detach relay mode, External trigger mode … (+2 more) | `inching` → #5135, #5317; `Inching control set` → #5135, #5317; `Action` → #5317 |
| `ZBMicro` | pr | inching, lqi, power, rssi, startup, transmit-power | Switch, Power-on behavior, Rf turbo mode, Inching control set | `Rf turbo mode` → #5703 |

</details>

_Full lists are in `data/devices.json` (`cube_capabilities`, `z2m_exposes`)._

## 6. Firmware (OTA)

_Firmware images that Home Assistant's ZHA reads by default (zigpy 2.5.x): the [zigpy-ota](https://github.com/zigpy/zigpy-ota) `stable` channel and SONOFF's own [upgrade.json](https://zigbee-ota.sonoff.tech/releases/upgrade.json). `Latest` = newest version either index offers for the model; `Queued` = open submission on zigpy-ota, not in the channel yet. `Released` is the submission merge date where known. Full notes and history are in `data/firmware.json`, changes over time in [FIRMWARE_CHANGELOG.md](FIRMWARE_CHANGELOG.md)._

<details>
<summary>Show table — 38 models, 65 versions</summary>

| Model | Latest | Source | Released | Notes | Queued |
|---|---|---|---|---|---|
| `BASIC-ZB1GSP` | **1.3.3** | zigpy-ota | 2026-11-12 | This updates the Sonoff BASIC-ZB1GSP to firmware version 1.3.3. **Changes** - Add exported (reverse) energy m… | 1.3.4 ([#424](https://github.com/zigpy/zigpy-ota/pull/424)) |
| `MINI-ZB1GP` | **1.2.7** | zigpy-ota | 2026-11-12 | This updates the Sonoff MINI-ZB1GP to firmware version 1.2.7. **Changes** - Change the Zigbee device type to… | — |
| `MINI-ZB1GSP` | **1.2.7** | zigpy-ota | 2026-11-12 | This updates the Sonoff MINI-ZB1GSP to firmware version 1.2.7. **Bug fixes** - Fix the device responding to g… | — |
| `MINI-ZB2GS` | **1.0.7** | zigpy-ota | 2026-06-17 | This updates the Sonoff MINI-ZB2GS to firmware version 1.0.7. **Changes** - Add programmable step sequences,… | 1.1.2 ([#389](https://github.com/zigpy/zigpy-ota/pull/389)) |
| `MINI-ZBDIM` | **1.0.7** | zigpy-ota | 2026-11-24 | This updates the Sonoff MINI-ZBDIM to firmware version 1.0.7. **Changes** - Improve the turn-on response time… | — |
| `MINI-ZBRBS` | — | — | — | — | 1.2.2 ([#452](https://github.com/zigpy/zigpy-ota/pull/452)) |
| `S60ZBTPF` | **2.1.3** | zigpy-ota | 2026-10-14 | This updates the Sonoff Plug S60ZBTPF/S60ZBTPG to firmware version 2.1.3. **Changes** - Fix incorrect voltage… | — |
| `S60ZBTPG` | **2.1.3** | zigpy-ota | 2026-10-14 | This updates the Sonoff Plug S60ZBTPF/S60ZBTPG to firmware version 2.1.3. **Changes** - Fix incorrect voltage… | — |
| `SNZB-01M` | **1.1.0** | zigpy-ota | 2026-03-31 | This updates the Sonoff SNZB-01M Smart Scene Button to firmware version 1.1.0. **Changes** - Improved binding… | 1.1.1 ([#474](https://github.com/zigpy/zigpy-ota/pull/474)) |
| `SNZB-01P` | — | — | — | — | 2.2.2 ([#469](https://github.com/zigpy/zigpy-ota/pull/469)) |
| `SNZB-02B` | **1.0.7** | zigpy-ota | 2026-10-26 | This updates the Sonoff SNZB-02B temperature and humidity sensor to firmware version 1.0.7. **Changes** - Opt… | — |
| `SNZB-02D` | **2.3.0** | sonoff-official | — | — | — |
| `SNZB-02DR2` | **1.0.5** | zigpy-ota | 2026-11-12 | This updates the Sonoff SNZB-02DR2 to firmware version 1.0.5. **Changes** - Add support for two remote temper… | — |
| `SNZB-02LD` | **1.1.1** | zigpy-ota | 2026-11-12 | This updates the Sonoff SNZB-02WD/SNZB-02LD to firmware version 1.1.1. **Changes** - Improve temperature meas… | — |
| `SNZB-02P` | **2.2.0** | sonoff-official | — | — | — |
| `SNZB-02WD` | **1.1.1** | zigpy-ota | 2026-11-12 | This updates the Sonoff SNZB-02WD/SNZB-02LD to firmware version 1.1.1. **Changes** - Improve temperature meas… | — |
| `SNZB-05P` | **1.0.2** | sonoff-official | — | — | — |
| `SNZB-06P` | **1.0.5** | sonoff-official | — | — | — |
| `SNZB-06P24` | **1.0.4** | zigpy-ota | 2026-11-12 | This updates the Sonoff Human Presence Sensor SNZB-06P24 to firmware version 1.0.4. **Changes** - Improve sen… | — |
| `SNZB-09P` | **1.2.0** | zigpy-ota | 2026-11-12 | This updates the Sonoff SNZB-09P SenseGuard Indoor Siren to firmware version 1.2.0. **Changes** - Add five ch… | — |
| `SWV-ZF2` | **1.0.9** | zigpy-ota | 2026-08-10 | This updates the Sonoff SNZB-SWV2C dual-channel smart water valve (Hydro DUO: SWV-ZF2, SWV-ZF2E, SWV-ZF2U) to… | — |
| `SWV-ZFE` | **1.1.0** | zigpy-ota | 2026-08-10 | This updates the Sonoff SNZB-SWV1C smart water valve (Hydro ONE and Hydro ONE Lite: SWV-ZFE, SWV-ZFU, SWV-ZNE… | — |
| `SWV-ZFU` | **1.1.0** | zigpy-ota | 2026-08-10 | This updates the Sonoff SNZB-SWV1C smart water valve (Hydro ONE and Hydro ONE Lite: SWV-ZFE, SWV-ZFU, SWV-ZNE… | — |
| `SWV-ZNE` | **1.1.0** | zigpy-ota | 2026-08-10 | This updates the Sonoff SNZB-SWV1C smart water valve (Hydro ONE and Hydro ONE Lite: SWV-ZFE, SWV-ZFU, SWV-ZNE… | — |
| `SWV-ZNU` | **1.1.0** | zigpy-ota | 2026-08-10 | This updates the Sonoff SNZB-SWV1C smart water valve (Hydro ONE and Hydro ONE Lite: SWV-ZFE, SWV-ZFU, SWV-ZNE… | — |
| `TP-WGZBA` | **1.0.5** | zigpy-ota | 2026-10-15 | This updates the Sonoff TP-WGZBA thermostat to firmware version 1.0.5. **Changes** - Fix the setpoint falling… | 1.0.8 ([#426](https://github.com/zigpy/zigpy-ota/pull/426)) |
| `TRV-ZBT` | **1.1.3** | zigpy-ota | 2026-11-12 | This updates the Sonoff TRV-ZBT to firmware version 1.1.3. **Changes** - Improve Zigbee reconnection to reduc… | 1.1.6 ([#449](https://github.com/zigpy/zigpy-ota/pull/449)) |
| `TRVZB` | **1.4.9** | zigpy-ota | 2026-11-24 | This updates the Sonoff TRVZB to firmware version 1.4.9. **Changes** - Fix an outdated MCU firmware version o… | — |
| `ZBM5-1C-120` | **1.0.6** | sonoff-official | — | — | — |
| `ZBM5-1C-80/86` | **1.0.6** | sonoff-official | — | — | — |
| `ZBM5-2C-120` | **1.0.6** | sonoff-official | — | — | — |
| `ZBM5-2C-80/86` | **1.0.6** | sonoff-official | — | — | — |
| `ZBM5-3C-120` | **1.0.6** | sonoff-official | — | — | — |
| `ZBM5-3C-80/86` | **1.0.6** | sonoff-official | — | — | — |
| `ZBMINI-L` | **1.1.1** | sonoff-official | — | — | — |
| `ZBMINIL2` | **1.0.14** | sonoff-official | — | — | — |
| `ZBMINIR2` | **1.0.8** | sonoff-official, zigpy-ota | 2026-06-17 | This updates the Sonoff ZBMINIR2 to firmware version 1.0.8. **Changes** - Add binding support (only available… | 1.1.1 ([#421](https://github.com/zigpy/zigpy-ota/pull/421)) |
| `ZBMicro` | **1.0.5** | sonoff-official | — | — | — |

</details>

## 7. No quirk and no PR

### 7a. Manufacturer-specific — would need a quirk

`SNZT-02B` (Temperature and humidity sensor), `SS-Z2N` (Soil temperature and humidity sensor), `SWV-ZNE` (Zigbee smart water valve), `SWV-ZNU` (Zigbee smart water valve)

### 7b. Standard ZCL — works without a quirk

`01MINIZB` (Zigbee two way smart switch), `BASICZBR3` (Zigbee smart switch), `CK-TLSR8656-SS5-01(7002)` (Motion sensor), `CK-TLSR8656-SS5-01(7003)` (Contact sensor), `CK-TLSR8656-SS5-01(7014)` (Temperature and humidity sensor), `CK-TLSR8656-SS5-01(7037)` (Zigbee CO sensor), `CK-TLSR8656-Z123SE24DY-01(7037)` (Zigbee CO sensor), `KF-01` (Wireless button), `KF01` (Wireless button), `MG1_5RZ` (Zigbee human presence radar (5.8 GHz)), `MS01` (Motion sensor), `MSO1` (Motion sensor), `S26R2ZB` (Zigbee smart plug), `S31 Lite zb` (Zigbee smart plug (US version)), `S40LITE` (15A Zigbee smart plug), `SA-028-1` (Smart Plug), `SA-029-1` (Smart Plug), `SNZB-01` (Wireless button), `SNZB-02` (Temperature and humidity sensor), `SNZB-03` (Motion sensor), `SNZB-04` (Contact sensor), `SNZB-05P` (Zigbee water sensor), `TH01` (Temperature and humidity sensor), `WB-01` (Wireless button), `Z111PL0H-1JX` (Smart Plug), `ZBCurtain` (Zigbee smart curtain motor), `ZBMINI-L` (Zigbee smart switch (no neutral))

### 7c. Dongles, routers and bridges

`CAM-Router`, `Cuber ZLI Router`, `Dongle-MP10_ZBRouter`, `Dongle-M_ZBRouter`, `Dongle-PP10`, `NSPanelP-Router`

_Classification for 7a/7b is a heuristic: it checks whether the Zigbee2MQTT definition uses manufacturer-specific clusters/helpers. It is a hint, not a guarantee._

## 8. How it works

- [scripts/build.py](scripts/build.py) pulls zha-quirks (PyPI + dev), the SONOFF catalog from zigbee-herdsman-converters, the eWeLink CUBE capability JSON, the Z2M device docs (`Exposes`), the OTA indexes ZHA reads by default (zigpy-ota `stable` + SONOFF `upgrade.json`), the Home Assistant `requirements_all.txt` of each monthly release (to map zha-quirks → HA release), and open PRs/issues from GitHub (with review and comment activity), then regenerates this README, `CHANGELOG.md`, `FIRMWARE_CHANGELOG.md` and `data/*.json`.
- [`.github/workflows/update.yml`](.github/workflows/update.yml) runs it every day at 06:17 UTC (and on demand) and commits the refreshed snapshot (timestamp included).
- [`data/last_check.json`](data/last_check.json) holds the last successful check (UTC timestamp, zha-quirks version, dev commit).
- [`AGENTS.md`](AGENTS.md) explains scope, architecture and how to extend the tracker (other vendors, more sources).
- Contributions: see [CONTRIBUTING.md](CONTRIBUTING.md) — README, CHANGELOG, `data/` and `dist/` are generated, so use the issue forms (missing model, incorrect data) or change `scripts/` instead of editing generated files.

## 9. Single-file bundle for pending quirks

[`dist/sonoff_pending_quirks.py`](dist/sonoff_pending_quirks.py) packs the quirk sources of all PR-only models into one file (23 quirks, 24 models, generated 2026-12-29). Copy it into ZHA's `custom_quirks_path`, reload ZHA, done.
- Built from the best open PR per model (non-draft, non-conflicting, newest). Manifest: `dist/bundle_manifest.json`.
- Each quirk runs in its own module namespace: the PR sources reuse class names (`SonoffCluster`, ...).
- A quirk that fails to load is logged and skipped instead of breaking the bundle (e.g. PR #5110, SWV-ZF2, fails on zha-quirks 2.5.x).
- Quirks from PRs that modify a shipped file (currently #5258 `swv.py`) take precedence over the built-in quirk.
- When a model lands in a zha-quirks release it is dropped from the bundle automatically.
- On Home Assistant, auto-pull it with `shell_command` + an automation that reloads ZHA only when the file changed: [docs/ha_auto_pull.md](docs/ha_auto_pull.md).

### Sources

- [zhaquirks/sonoff](https://github.com/zigpy/zha-device-handlers/tree/dev/zhaquirks/sonoff)
- [Open SONOFF PRs](https://github.com/zigpy/zha-device-handlers/pulls?q=is%3Apr+is%3Aopen+SONOFF+in%3Atitle)
- [Open SONOFF issues](https://github.com/zigpy/zha-device-handlers/issues?q=is%3Aissue+is%3Aopen+SONOFF+in%3Atitle)
- [Zigbee2MQTT SONOFF definitions](https://github.com/Koenkk/zigbee-herdsman-converters/blob/master/src/devices/sonoff.ts)
- [Zigbee2MQTT device docs](https://github.com/Koenkk/zigbee2mqtt.io/tree/master/docs/devices)

## 10. License

Code in this repository is licensed under **Apache-2.0** (see [LICENSE](LICENSE)). `dist/sonoff_pending_quirks.py` embeds quirk sources from pull requests to [zigpy/zha-device-handlers](https://github.com/zigpy/zha-device-handlers) (Apache-2.0), repackaged into a single module; attribution and modification notes are in [NOTICE](NOTICE).

## 11. Origins and authorship

This project started from a human question — *is there a single page showing the ZHA quirk status of every SONOFF device?* — and was built by an **AI agent** (Hermes Agent by Nous Research) in a conversation with its human maintainer (Giorgio, [@giofx](https://github.com/giofx)). The agent wrote the code, the data pipeline, the bundle and this README (regenerated daily); the human set the goal and the rules (English only, Apache-2.0, no secrets, publish only after a review) and reviewed and approved every change. Quirk sources and data belong to their upstream projects; see [NOTICE](NOTICE).
