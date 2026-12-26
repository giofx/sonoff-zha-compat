# SONOFF × ZHA — stato dei quirk

_Aggiornato: 2026-12-26 · zha-quirks `2.5.1` (incluse in HA) · [ramo dev](https://github.com/zigpy/zha-device-handlers/tree/dev) · PR aperte: 53_

## In breve

- **25** modelli hanno un quirk nativo in ZHA.
- **27** esistono solo come PR aperte (usabili come custom quirk).
- **43** non hanno né quirk né PR: molti sono ZCL standard e funzionano senza.
- L'assenza di quirk **non** equivale a incompatibilità.

## Quirk già inclusi in ZHA

| Modello | In dev | PR aperte |
|---|---|---|
| `Dongle-LMG21_ZBRouter` | sì | — |
| `MINI-ZB2GS` | sì | #6054, #5651, #4903 |
| `MINI-ZB2GS-L` | sì | — |
| `MINI-ZBD` | sì | #5135 |
| `MINI-ZBRBS` | sì | #5802 |
| `S60ZBTPF` | sì | #4075, #5289, #5068 |
| `S60ZBTPG` | sì | #4075, #5069 |
| `SNZB-01M` | sì | #5889 |
| `SNZB-02D` | sì | — |
| `SNZB-02DR2` | sì | #5271 |
| `SNZB-02LD` | sì | — |
| `SNZB-02WD` | sì | — |
| `SNZB-06P` | sì | #5621, #5620 |
| `SWV` | sì | — |
| `TH03-z` | sì | — |
| `TRV-ZBT` | sì | #5234, #5667 |
| `TRVZB` | sì | #5900, #5906, #5868, #5667, #4792 |
| `ZBM5-1C-120` | sì | — |
| `ZBM5-1C-80/86` | sì | — |
| `ZBM5-2C-120` | sì | — |
| `ZBM5-2C-80/86` | sì | — |
| `ZBM5-3C-120` | sì | — |
| `ZBM5-3C-80/86` | sì | — |
| `ZBMINIL2` | sì | #5704, #5780 |
| `ZBMINIR2` | sì | #5317, #5135, #4903 |

## Solo PR aperte (non ancora in ZHA)

| Modello | PR | Ultimo update |
|---|---|---|
| `BASIC-ZB1GSP` | [#5033](https://github.com/zigpy/zha-device-handlers/pull/5033) | 2026-11-06 |
| `DONGLE-E_R` | [#5564](https://github.com/zigpy/zha-device-handlers/pull/5564) | 2026-11-14 |
| `Dongle-PMG24_ZBRouter` | [#5565](https://github.com/zigpy/zha-device-handlers/pull/5565) | 2026-11-17 |
| `MINI-ZB1GP` | [#5186](https://github.com/zigpy/zha-device-handlers/pull/5186), [#5155](https://github.com/zigpy/zha-device-handlers/pull/5155) | 2026-12-23 |
| `MINI-ZB1GS` | [#5186](https://github.com/zigpy/zha-device-handlers/pull/5186) | 2026-12-23 |
| `MINI-ZB1GSP` | [#5186](https://github.com/zigpy/zha-device-handlers/pull/5186), [#5155](https://github.com/zigpy/zha-device-handlers/pull/5155) | 2026-12-23 |
| `MINI-ZBDIM` | [#5759](https://github.com/zigpy/zha-device-handlers/pull/5759), [#4492](https://github.com/zigpy/zha-device-handlers/pull/4492) | 2026-12-19 |
| `S61SZBTPB` | [#5298](https://github.com/zigpy/zha-device-handlers/pull/5298) | 2026-11-25 |
| `SNZB-02B` | [#5340](https://github.com/zigpy/zha-device-handlers/pull/5340), [#5783](https://github.com/zigpy/zha-device-handlers/pull/5783) | 2026-12-12 |
| `SNZB-02M` | [#5955](https://github.com/zigpy/zha-device-handlers/pull/5955), [#4263](https://github.com/zigpy/zha-device-handlers/pull/4263) | 2026-12-10 |
| `SNZB-02P` | [#4263](https://github.com/zigpy/zha-device-handlers/pull/4263) | 2026-11-19 |
| `SNZB-02UL` | [#5340](https://github.com/zigpy/zha-device-handlers/pull/5340) | 2026-12-12 |
| `SNZB-03PR2` | [#4714](https://github.com/zigpy/zha-device-handlers/pull/4714) | 2026-12-17 |
| `SNZB-04PR2` | [#5131](https://github.com/zigpy/zha-device-handlers/pull/5131), [#5690](https://github.com/zigpy/zha-device-handlers/pull/5690), [#4263](https://github.com/zigpy/zha-device-handlers/pull/4263) | 2026-12-20 |
| `SNZB-06P24` | [#4907](https://github.com/zigpy/zha-device-handlers/pull/4907) | 2026-12-08 |
| `SNZB-09P` | [#5136](https://github.com/zigpy/zha-device-handlers/pull/5136) | 2026-12-08 |
| `SNZB-SSZ2N` | [#5997](https://github.com/zigpy/zha-device-handlers/pull/5997) | 2026-12-18 |
| `SNZT-03P` | [#5418](https://github.com/zigpy/zha-device-handlers/pull/5418) | 2026-10-08 |
| `SNZT-04P` | [#5419](https://github.com/zigpy/zha-device-handlers/pull/5419) | 2026-10-08 |
| `SWV (famiglia)` | [#5378](https://github.com/zigpy/zha-device-handlers/pull/5378), [#5114](https://github.com/zigpy/zha-device-handlers/pull/5114) | 2026-11-13 |
| `SWV-ZF2` | [#5110](https://github.com/zigpy/zha-device-handlers/pull/5110) | 2026-07-30 |
| `SWV-ZFE` | [#4927](https://github.com/zigpy/zha-device-handlers/pull/4927), [#5114](https://github.com/zigpy/zha-device-handlers/pull/5114), [#5258](https://github.com/zigpy/zha-device-handlers/pull/5258) | 2026-12-02 |
| `SWV-ZFU` | [#5258](https://github.com/zigpy/zha-device-handlers/pull/5258) | 2026-08-17 |
| `TP-WGZBA` | [#5201](https://github.com/zigpy/zha-device-handlers/pull/5201) | 2026-12-20 |
| `TRV-ZBL` | [#6015](https://github.com/zigpy/zha-device-handlers/pull/6015), [#5740](https://github.com/zigpy/zha-device-handlers/pull/5740) | 2026-12-21 |
| `ZBM5 (famiglia)` | [#5891](https://github.com/zigpy/zha-device-handlers/pull/5891), [#5149](https://github.com/zigpy/zha-device-handlers/pull/5149) | 2026-12-15 |
| `ZBMicro` | [#5703](https://github.com/zigpy/zha-device-handlers/pull/5703) | 2026-11-12 |

## Nessun quirk e nessuna PR

`01MINIZB`, `BASICZBR3`, `CAM-Router`, `CK-TLSR8656-SS5-01(7000)`, `CK-TLSR8656-SS5-01(7002)`, `CK-TLSR8656-SS5-01(7003)`, `CK-TLSR8656-SS5-01(7014)`, `CK-TLSR8656-SS5-01(7037)`, `CK-TLSR8656-Z123SE24DY-01(7037)`, `Cuber ZLI Router`, `DS01`, `Dongle-MP10_ZBRouter`, `Dongle-M_ZBRouter`, `Dongle-PP10`, `KF-01`, `KF01`, `MG1_5RZ`, `MS01`, `MSO1`, `NSPanelP-Router`, `S26R2ZB`, `S31 Lite zb`, `S40LITE`, `SA-028-1`, `SA-029-1`, `SNZB-01`, `SNZB-01P`, `SNZB-02`, `SNZB-03`, `SNZB-03P`, `SNZB-04`, `SNZB-04P`, `SNZB-05P`, `SNZT-02B`, `SS-Z2N`, `SWV-ZNE`, `SWV-ZNU`, `TH01`, `WB-01`, `WB01`, `Z111PL0H-1JX`, `ZBCurtain`, `ZBMINI-L`

## Fonti

- [zhaquirks/sonoff](https://github.com/zigpy/zha-device-handlers/tree/dev/zhaquirks/sonoff)
- [PR aperte SONOFF](https://github.com/zigpy/zha-device-handlers/pulls?q=is%3Apr+is%3Aopen+SONOFF+in%3Atitle)
- [Issue aperte SONOFF](https://github.com/zigpy/zha-device-handlers/issues?q=is%3Aissue+is%3Aopen+SONOFF+in%3Atitle)
- Dati: `data/devices.json` · [CHANGELOG.md](CHANGELOG.md) (quando ogni quirk è diventato disponibile) · rigenerato da `scripts/build.py` (GitHub Actions quotidiana)

