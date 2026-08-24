# KB abbreviation reference

Input, output and parameter **codes** for every documented Loxone function block,
harvested from the Knowledge Base with [`tools/loxkb.py`](../tools/loxkb.py).

Codes only, deliberately: what each one *means* is on the linked page, which is
Loxone's to publish. This is the index you need when holding a config next to the
documentation — see [blocks.md](blocks.md).

Ranges are printed as they appear (`Lc1-8`), not expanded.

| | |
|---|---:|
| documented blocks | 87 |
| with abbreviation tables | 78 |
| codes captured | 1135 |

### [2 Position Controller](https://www.loxone.com/enen/kb/2-position-controller/)

**Inputs** · `PV` `Off`

**Outputs** · `O`

**Parameters** · `SP` `Hys` `Inv`

### [3 Position Controller](https://www.loxone.com/enen/kb/3-position-controller/)

**Inputs** · `PV` `Off`

**Outputs** · `O1` `O2`

**Parameters** · `SP1` `SP2`

### [AAL Smart Alarm](https://www.loxone.com/enen/kb/aal-smart-alarm/)

**Inputs** · `A` `Mvt` `Mvc` `Mvb` `Ca` `Off` `Dis`

**Outputs** · `A1-2` `Ca` `Ta` `API`

**Parameters** · `Tt` `Tc` `Tb` `D`

### [AC Central Controller](https://www.loxone.com/enen/kb/ac-central-controller/)

**Inputs** · `ϑo` `Off` `Ec` `Eh`

**Outputs** · `H` `C` `API`

**Parameters** · `Mode` `ϑLimH` `ϑLimC` `Otm`

### [AC Unit Controller](https://www.loxone.com/enen/kb/ac-control/)

**Inputs** · `Tg` `On` `Off` `ϑt` `ϑc` `Mode` `Fan` `ADir` `Rtd` `Dwc` `Pt` `Ls` `Sm`

**Outputs** · `Status` `Mode` `Fan` `Adir` `ϑt` `ϑc` `API`

**Parameters** · `Ptd` `Hys` `O` `minT` `maxT`

### [Add (2-way)](https://www.loxone.com/enen/kb/add-2-way/)

**Outputs** · `O`

**Parameters** · `V1-2`

> Page has only Outputs and Parameters tables; no Inputs table (the addends V1-2 are listed as parameters).

### [Add (4-way)](https://www.loxone.com/enen/kb/add-4-way/)

**Outputs** · `O`

**Parameters** · `V1-4`

> Page has only Outputs and Parameters tables; no Inputs table (the addends V1-4 are listed as parameters).

### [Alarm Chain](https://www.loxone.com/enen/kb/alarm-chain/)

**Inputs** · `A` `Au` `AEs` `T1-3` `Ca` `Off`

**Outputs** · `A1-10` `AEs` `As` `Ton` `Toff` `Cc` `Tc`

**Parameters** · `Rt` `MaxR`

### [Analogue Memory](https://www.loxone.com/enen/kb/analogue-memory/)

**Inputs** · `V` `Set` `Off`

**Outputs** · `V`

**Parameters** · `Rem`

### [Analogue Multiplexer (2-Way)](https://www.loxone.com/enen/kb/analogue-multiplexer-2-way/)

**Inputs** · `V1` `V2` `Off`

**Outputs** · `V`

**Parameters** · `Sel`

### [Analogue Multiplexer (4-Way)](https://www.loxone.com/enen/kb/analogue-multiplexer-4-way/)

**Inputs** · `V1-4` `Off`

**Outputs** · `V`

**Parameters** · `Sel`

### [Analogue Value Monitor](https://www.loxone.com/enen/kb/analogue-watchdog/)

**Inputs** · `V` `Off`

**Outputs** · `Te`

**Parameters** · `Rem` `TU` `TL`

### [App](https://www.loxone.com/enen/kb/app/)

*Page has no Inputs/Outputs/Parameters tables — only a Properties table (URL, Icon, Symbol color) plus Basic Programming and Documents sections.*

### [Audio Central](https://www.loxone.com/enen/kb/audio-central/)

**Inputs** · `TgZ` `Zon` `Zoff` `V+` `V-` `V` `S+` `Play` `AIs` `Pause` `Stop` `Shuffle` `Repeat` `Sleep` `TTS` `Off` `Next` `Prev` `T5` `DisPc` `DisP` `Alarm` `FireAlarm` `Bell` `Buzzer` `Rtd` `Cs`

**Outputs** · `API` `Na`

**Parameters** · `Tdc` `Roff`

> The Inputs table has three continuation rows with an empty abbreviation cell (Music Server / Audioserver variants of S+ and AIs); these were skipped.

### [Audio Player](https://www.loxone.com/enen/kb/audio-player/)

**Inputs** · `V+` `V-` `V` `Play` `Pause` `P` `Prev` `Next` `Fav` `Alarm` `FireAlarm` `Bell` `Buzzer` `LineIn` `Off` `DisPc` `DisP` `T5` `TTS` `Rtd` `Tg` `Cs`

**Outputs** · `Stereo LR` `Play` `Volume` `2C` `3C` `Stereo L` `Stereo R` `V+` `V-` `Sub` `BTp` `API`

**Parameters** · `Von` `Vm` `Vsts` `Va` `Vbell` `Vbuzzer` `Vtts` `Tdc` `Roff` `BuzzerFav` `BTp` `Ft`

> Outputs table prints some entries as multi-word labels (e.g. "Stereo LR") rather than terse codes; copied as printed.

### [Audio Player Fixed Group](https://www.loxone.com/enen/kb/audio-player-fixed-group/)

**Inputs** · `V+` `V-` `V` `Play` `Pause` `P` `Prev` `Next` `Fav` `Alarm` `FireAlarm` `Bell` `Off` `DisPc` `DisP` `T5` `TTS` `LineIn` `Cs`

**Outputs** · `API`

**Parameters** · `Tdc` `Roff` `BTp`

### [Automatic Rule](https://www.loxone.com/enen/kb/automatic-rule/)

**Inputs** · `Tg` `Off` `On`

**Outputs** · `E` `API`

> No parameters table with abbreviation codes; the Properties section lists descriptive settings only.

### [Automatic Shading](https://www.loxone.com/enen/kb/automatic-blinds/)

**Inputs** · `Tg` `Po` `Pc` `Co` `Cc` `So` `Sps` `DisSp` `Spr` `Wa` `Dwc` `Off` `Pos` `Slat` `T5` `DisPc`

**Outputs** · `Op` `Cl` `Pos` `Slat` `Sp` `Wds` `Off` `AQpp` `TPos` `API`

**Parameters** · `Wap` `Spe` `Tlc` `Opd` `Cld` `Mld` `Tdc` `Rd` `Bldo` `Bld` `minTd` `Dir` `Dts` `Dte` `Sw` `Sd` `Spm` `Spi` `Spos` `Spoe` `Rdd`

### [Automatic Shading Integrated](https://www.loxone.com/enen/kb/automatic-blinds-integrated/)

**Inputs** · `Tg` `Po` `Pc` `Co` `Cc` `So` `Sps` `DisSp` `Spr` `Wa` `Dwc` `Off` `Pos` `Slat` `T5` `DisPc`

**Outputs** · `Pos` `Slat` `Im` `Blk` `Obs` `Sp` `Wds` `Off` `API`

**Parameters** · `Wap` `Spe` `Spm` `Tlc` `Tdc` `Dir` `Dts` `Dte` `Spi` `Spos` `Spoe` `Sop` `Sw` `Sd` `Spu`

### [BACnet](https://www.loxone.com/enen/kb/bacnet/)

*Conceptual/protocol page, not a function block: no input/output/parameter abbreviation tables, only a properties table (Port, Password, Instance number).*

### [Binary Decoder](https://www.loxone.com/enen/kb/binary-decoder-2/)

**Inputs** · `V`

**Outputs** · `Bit 0-31`

> No parameters table on the page.

### [Binary Encoder](https://www.loxone.com/enen/kb/binary-encoder/)

**Inputs** · `Bit 0-31`

**Outputs** · `V`

> No parameters table on the page.

### [Burglar Alarm](https://www.loxone.com/enen/kb/burglar-alarm/)

**Inputs** · `P` `Gb` `Wc` `Dc` `Ot` `Tg` `Tgnp` `A` `Anp` `Ad` `Adnp` `Off` `Ca` `DisPc`

**Outputs** · `S` `Sa` `Aa` `Va` `Ia` `Ea` `Ra` `N` `At` `Rtad` `Ca` `Ta` `WDs` `WDot` `API`

**Parameters** · `Rem` `Ard` `Sad` `Aad` `Vad` `Iad` `Ead` `Rad` `Eip` `Spt` `Atm` `MaxA` `Sac` `Aoc`

### [Burglar Alarm Central](https://www.loxone.com/enen/kb/security-overview/)

**Inputs** · `Tg` `Tgnp` `A` `Anp` `Ad` `Adnp` `Off` `Ca` `DisPc`

**Outputs** · `API` `Na`

> Properties table contains no abbreviation codes (Selection / Default Value columns only).

### [Combined Window Contact](https://www.loxone.com/enen/kb/combined-window-contact/)

**Inputs** · `Open` `Tilt` `Secured`

**Outputs** · `S`

> No Parameters table; the page has a Properties table whose entries (e.g. "Sensor position") have no abbreviation column.

### [Command Recognition](https://www.loxone.com/enen/kb/command-recognition/)

**Inputs** · `T`

**Outputs** · `Lv`

> No Parameters table; only a Properties table (Command recognition, Signed values) without abbreviations.

### [Comparator](https://www.loxone.com/enen/kb/comparator/)

**Inputs** · `V1` `V2`

**Outputs** · `De`

**Parameters** · `Von` `Voff`

### [Dewpoint Calculator](https://www.loxone.com/enen/kb/dewpoint-calculator/)

**Inputs** · `ϑ` `H`

**Outputs** · `ϑd`

**Parameters** · `O`

### [Divide](https://www.loxone.com/enen/kb/divide/)

**Outputs** · `O`

**Parameters** · `V1` `V2`

> Page has no Inputs table; V1 and V2 are listed under Parameters.

### [Edge Detection](https://www.loxone.com/enen/kb/edge-detection/)

**Inputs** · `I`

**Outputs** · `P` `On` `Off`

**Parameters** · `Pd`

### [EIB Dimmer](https://www.loxone.com/enen/kb/eib-dimmer/)

**Inputs** · `+` `-` `DisPc` `On` `Off` `Set` `S` `Cdv`

**Outputs** · `D` `S` `Cdv` `API`

**Parameters** · `Sts` `Rr`

### [EIB push-button](https://www.loxone.com/enen/kb/eib-push-button/)

**Inputs** · `Tg` `Off` `On` `DisPc` `S`

**Outputs** · `O` `API`

**Parameters** · `Rem`

### [EIB Shading](https://www.loxone.com/enen/kb/eib-shading/)

**Inputs** · `Po` `Pc` `Pos` `DisPc`

**Outputs** · `Lo` `So` `Pos` `API`

**Parameters** · `Tlc`

### [Emergency Alarm](https://www.loxone.com/enen/kb/emergency-alarm/)

**Inputs** · `Tg` `A` `Ca` `Off`

**Outputs** · `A` `Aon` `Aoff` `Ca` `Cc` `API`

**Parameters** · `Ta` `Tc`

### [Energy Flow Monitor](https://www.loxone.com/enen/kb/energy-flow-monitor/)

**Inputs** · `Off`

**Outputs** · `Gpwr` `Ppwr` `Cpwr` `Spwr` `Ed` `Id` `Pd` `Cd` `Scd` `Co2d` `Yd` `Rest` `API`

**Parameters** · `Pre` `Pri` `CO2`

### [Energy Manager](https://www.loxone.com/enen/kb/energy-manager-2/)

**Inputs** · `Gpwr` `Ppwr` `Spwr` `Soc` `Prio` `Recalc` `L1-12` `Off`

**Outputs** · `Next` `L1-12` `MinSoc` `API`

**Parameters** · `O` `MinSoc` `MaxSpwr`

### [Event Database Connector](https://www.loxone.com/enen/kb/event-database-connector/)

**Inputs** · `ETr` `Uid` `CI1` `CI2` `CI3` `CI4` `CI5` `CI6` `CI7` `CI8` `CI9` `CI10` `CI11` `CI12` `CI13` `CI14` `CI15` `CI16`

**Outputs** · `Log` `API`

**Parameters** · `Td`

### [Fixed Value Meter](https://www.loxone.com/enen/kb/fixed-value-meter/)

**Inputs** · `S` `R`

**Outputs** · `Pf` `Mr` `Rd` `Rld` `Rm` `Rlm` `Ry` `Rly` `API`

**Parameters** · `Mro` `Pf`

### [Home Connect](https://www.loxone.com/enen/kb/home-connect/)

*Conceptual/integration page — no input/output/parameter abbreviation tables. Only a 'Diagnostic Inputs' entry ('Online Status Home Connect', digital 0/1) and a 'Monitor service' property, none with abbreviation codes.*

### [HVAC Controller](https://www.loxone.com/enen/kb/hvac-controller/)

**Inputs** · `Mode` `ϑo` `B` `Off` `Emh` `Fan` `H` `Ec` `Eh`

**Outputs** · `W/W1` `W2` `Y` `Y2` `E` `O/B` `G` `Hmd` `API`

**Parameters** · `minO` `Sot` `Fot` `Tt2s` `∆ϑ` `mioϑc` `maoϑh` `ϑpmic` `ϑpmih` `ϑpmah` `Hs` `DirV` `Otm`

### [Intelligent Room Controller](https://www.loxone.com/enen/kb/intelligent-room-controller/)

**Inputs** · `Mode` `ϑt` `ϑc` `Dwc` `C` `E` `Bp` `P` `Off` `DisP` `ϑo` `CO2` `H` `Fan` `ADir` `Rtd`

**Outputs** · `H` `C` `HC` `H1-3` `C1-3` `HC1-3` `Shd` `HCm` `Error` `TxErr` `ϑt` `Om` `Boost` `Os` `API`

**Parameters** · `ϑch` `ϑcc` `ϑchc` `ϑd` `ϑeh` `ϑec` `ϑe` `ϑsh` `ϑsc` `ϑfp` `ϑhp` `Vs` `Cet` `EBpet` `Pet` `Hs` `Cs` `Pwm` `Ddwc` `ϑExc`

### [Intercom](https://www.loxone.com/enen/kb/intercom-2/)

**Inputs** · `Bell` `Mute` `TTS` `Off`

**Outputs** · `Bell` `Mute` `O1` `O2` `O3` `API`

**Parameters** · `maxB` `Bbr` `Bbl` `Qon`

### [Irrigation](https://www.loxone.com/enen/kb/irrigation/)

**Inputs** · `Act` `Sel` `Raf` `Ra` `Off`

**Outputs** · `P` `V1-8` `Av` `API`

**Parameters** · `MaxR` `MaxRa` `Tv1-8`

### [Lighting Controller](https://www.loxone.com/enen/kb/lighting-controller/)

**Inputs** · `Lc1-8` `M+` `M-` `Mood` `Off` `T5/1-8` `DisP` `Mo` `On` `Alarm` `Buzzer` `Br` `DisPc` `P` `Rtd` `MBr`

**Outputs** · `Lc1-18` `M` `2C` `3C` `API`

**Parameters** · `Rem` `Tdc` `Sts` `Str` `MinBr` `MaxBr` `Dm` `Lv` `Moet` `Pto` `Pm` `Met` `Ao` `Afi` `Fbu` `Brt` `Mmd` `Ft` `MaxAbr` `MinCt` `MaxCt`

### [Load Manager](https://www.loxone.com/enen/kb/load-manager/)

**Inputs** · `Gpwr` `Gi` `Tr` `S1-12` `Off`

**Outputs** · `L1-12` `Ap` `AvgP` `TsU` `MaxPe` `ApPeak` `API`

**Parameters** · `MaxP` `Hys` `MaxTp`

### [Mail and Parcel Box](https://www.loxone.com/enen/kb/mail-and-parcel-box/)

**Inputs** · `DisN` `P` `M` `Cp` `Cm`

**Outputs** · `P` `M` `Pon` `Poff` `Mon` `Moff` `Txle` `API`

> The parameters table on this page lists full-text settings ("Number of Entries", "Assigned Paketsafe Air device") rather than short abbreviation codes, so no parameter abbreviations are reported.

### [Meter](https://www.loxone.com/enen/kb/meter/)

**Inputs** · `Pf` `Mr` `R`

**Outputs** · `Pf` `Mr` `Rd` `Rld` `Rm` `Rlm` `Ry` `Rly` `API`

**Parameters** · `Mro`

### [Meter & Storage](https://www.loxone.com/enen/kb/meter-storage/)

**Inputs** · `Pf` `Mrd` `Mrc` `Slvl` `R`

**Outputs** · `Pf` `Mrd` `Rdd` `Rldd` `Rmd` `Rlmd` `Ryd` `Rlyd` `Mrc` `Rdc` `Rldc` `Rmc` `Rlmc` `Ryc` `Rlyc` `Slvl` `API`

**Parameters** · `Mrod` `Mroc`

### [Meter Bidirectional](https://www.loxone.com/enen/kb/meter-bidirectional/)

**Inputs** · `Pf` `Mrc` `Mrd` `R`

**Outputs** · `Pf` `Mrc` `Rdc` `Rldc` `Rmc` `Rlmc` `Ryc` `Rlyc` `Mrd` `Rdd` `Rldd` `Rmd` `Rlmd` `Ryd` `Rlyd` `API`

**Parameters** · `Mroc` `Mrod`

### [Miniserver Shortcut](https://www.loxone.com/enen/kb/miniserver-shortcut/)

*No Inputs/Outputs/Parameters tables on this page; it only has a Properties table (no abbreviation column) plus programming examples.*

### [MinMax](https://www.loxone.com/enen/kb/minmax/)

**Inputs** · `Off`

**Outputs** · `Min` `Max`

**Parameters** · `V1-4`

### [MinMax since Reset](https://www.loxone.com/enen/kb/minmax-since-reset/)

**Inputs** · `V` `R`

**Outputs** · `Min` `Max`

**Parameters** · `Rem`

### [Mixing Valve Controller](https://www.loxone.com/enen/kb/mixing-valve-controller/)

**Inputs** · `ϑt` `ϑc` `Off` `DisPc`

**Outputs** · `V` `O` `C` `Error` `API`

**Parameters** · `Td` `St` `Kp%` `Ki%` `Offm` `Mode` `MinP` `MaxP` `Inv` `Vs`

### [Modulo](https://www.loxone.com/enen/kb/modulo/)

**Outputs** · `Int` `Dec`

**Parameters** · `V1-2`

> Page has no Inputs table; only Outputs and Parameters.

### [Multiplicator Project](https://www.loxone.com/enen/kb/multiplicator-project/)

*Conceptual page about distributing identical programming across Miniservers; no abbreviation tables.*

### [Multiply](https://www.loxone.com/enen/kb/multiply/)

**Outputs** · `O`

**Parameters** · `V1-2`

> Page has no Inputs table; only Outputs and Parameters.

### [Network Intercommunication](https://www.loxone.com/enen/kb/network-intercommunication/)

*Conceptual/configuration page — no inputs/outputs/parameters abbreviation tables.*

### [Power Supply & Backup](https://www.loxone.com/enen/kb/power-supply-backup-block/)

**Outputs** · `Pt` `Bm` `P1-7` `Soc` `Ol` `API`

> Only an outputs table with abbreviations; no inputs or parameter abbreviations printed.

### [Presence](https://www.loxone.com/enen/kb/presence/)

**Inputs** · `Act` `Ext` `AE` `Off`

**Outputs** · `Pc` `P` `Pon` `Poff` `Pd` `Warn` `API`

**Parameters** · `Pet` `Tw`

### [Pulse by](https://www.loxone.com/enen/kb/pulse-by/)

**Inputs** · `T`

**Outputs** · `P`

**Parameters** · `Pd`

### [Pulse Generator](https://www.loxone.com/enen/kb/pulse-generator/)

**Inputs** · `Off` `Inv`

**Outputs** · `P`

**Parameters** · `Rem` `Don` `Doff`

### [Pulse Meter](https://www.loxone.com/enen/kb/pulse-meter/)

**Inputs** · `P` `F` `R`

**Outputs** · `Pf` `Mr` `Rd` `Rld` `Rm` `Rlm` `Ry` `Rly` `API`

**Parameters** · `Np` `Mro`

### [Pulse Meter & Storage](https://www.loxone.com/enen/kb/pulse-meter-storage/)

**Inputs** · `Pd` `Pc` `Fd` `Fc` `Slvl` `R`

**Outputs** · `Pf` `Mrd` `Rdd` `Rldd` `Rmd` `Rlmd` `Ryd` `Rlyd` `Mrc` `Rdc` `Rldc` `Rmc` `Rlmc` `Ryc` `Rlyc` `Slvl` `API`

**Parameters** · `Npd` `Npc` `Mrod` `Mroc`

### [Pulse Meter Bidirectional](https://www.loxone.com/enen/kb/pulse-meter-bidirectional/)

**Inputs** · `Pc` `Pd` `Fc` `Fd` `R`

**Outputs** · `Pf` `Mrc` `Rdc` `Rldc` `Rmc` `Rlmc` `Ryc` `Rlyc` `Mrd` `Rdd` `Rldd` `Rmd` `Rlmd` `Ryd` `Rlyd` `API`

**Parameters** · `Npc` `Npd` `Mroc` `Mrod`

### [Push Button](https://www.loxone.com/enen/kb/push-button/)

**Inputs** · `Tr` `Off` `DisPc`

**Outputs** · `O` `API`

**Parameters** · `Rem` `Don`

### [Push Notification](https://www.loxone.com/enen/kb/push-notification/)

*Conceptual page: no Inputs/Outputs/Parameters tables, only programming example and notification display/sound sections.*

### [Radio Buttons (16x)](https://www.loxone.com/enen/kb/radio-buttons-16x/)

**Inputs** · `I1-16` `+` `-` `Sel` `Off` `DisPc`

**Outputs** · `O1-16` `N` `API`

**Parameters** · `Rem` `Max` `Sk0`

### [RGB Lighting Controller](https://www.loxone.com/enen/kb/rgb-scene-controller/)

**Inputs** · `AI` `+` `-` `AIs` `Dis` `R` `O`

**Outputs** · `AQr` `AQg` `AQb` `AQs` `AQa`

**Parameters** · `Rem`

### [Roof Window Shading](https://www.loxone.com/enen/kb/skylight-blinds/)

**Inputs** · `Tg` `Po` `Pc` `Co` `Cc` `Dwc` `Wa` `Off` `Pos` `T5` `DisPc` `So` `Sps` `DisSp` `Spr`

**Outputs** · `Op` `Cl` `Pos` `Wds` `Off` `Sp` `API`

**Parameters** · `Wap` `Opd` `Cld` `Mld` `Tdc` `Tlc` `minTd` `Spm` `Spe` `Dir` `Dts` `Dte` `Pi` `Spos` `Spoe` `Sop`

### [Selection Switch +/-](https://www.loxone.com/enen/kb/selection-switch-plus-minus/)

**Inputs** · `+` `-` `V` `Off` `DisPc`

**Outputs** · `O` `API`

**Parameters** · `Rem` `Vmin` `Vmax` `Sts` `Rr` `Vdef`

### [Sequence Controller](https://www.loxone.com/enen/kb/sequential-controller/)

**Inputs** · `S1-8` `AI1-8` `S` `Off` `Rem`

**Outputs** · `AQ1-8` `S` `L` `TQ` `API`

> No Parameters table; the page has a Properties table (Configuration, Interval[ms]) instead.

### [Session Database Connector](https://www.loxone.com/enen/kb/session-database-connector/)

**Inputs** · `SStart` `SEnd` `Uid` `CI1` `CI2` `CI3` `CI4` `CI5` `CI6` `CI7` `CI8` `CI9` `CI10` `CI11` `CI12` `CI13` `CI14` `CI15` `CI16`

**Outputs** · `Log` `Sa` `API`

**Parameters** · `Td`

### [SIA DC-09](https://www.loxone.com/enen/kb/sia-dc-09/)

*No Inputs/Outputs/Parameters tables; only a Properties table of configuration settings (Server address, Polling [s], Protocol, etc.) with no abbreviation codes.*

### [Spot Price Optimizer](https://www.loxone.com/enen/kb/spot-price-optimizer/)

**Inputs** · `Off` `Tr` `+0 to +23`

**Outputs** · `O` `Cv` `vHigh` `High` `Low` `vLow` `Max` `Min` `Avg` `Nv` `API`

**Parameters** · `Demand` `Period` `Minimum Runtime` `Max` `I2` `I3`

> Parameters table lists some full-word labels (Demand, Period, Minimum Runtime) in the Abbreviation column; reproduced as printed.

### [Status Monitor](https://www.loxone.com/enen/kb/status-monitor/)

**Inputs** · `Stat`

**Outputs** · `Txlc` `Csr` `Cs1-10` `API`

> No Parameters table; page has a Properties section instead (no abbreviation codes).

### [Subtract](https://www.loxone.com/enen/kb/subtract/)

**Outputs** · `O`

**Parameters** · `V1-2`

> Page has only Outputs and Parameters tables; no Inputs table.

### [Switch (On/Off)](https://www.loxone.com/enen/kb/selection-switch-onoff/)

**Inputs** · `Son` `Soff` `Off` `DisPc`

**Outputs** · `O` `API`

**Parameters** · `Rem`

### [Tablet](https://www.loxone.com/enen/kb/tablet/)

**Inputs** · `Ds` `P` `Dnd`

**Outputs** · `DBr` `Cac` `Blvl` `Ui` `API`

**Parameters** · `DBr` `SBr` `Lm` `Hs`

### [Text Generator](https://www.loxone.com/enen/kb/text-generator/)

**Inputs** · `Tr` `V1-8` `Uid`

**Outputs** · `Txt` `Txt1-4` `API`

**Parameters** · `Td` `Tu`

### [Touch Pure Flex Controller](https://www.loxone.com/enen/kb/touch-pure-flex-controller/)

**Inputs** · `P` `DnD` `LbT` `L` `Br` `Set` `Off` `Don` `Bl` `Txt`

**Outputs** · `CBrB` `P` `L` `B` `Br` `BrD` `API`

**Parameters** · `BrDP` `BrDnP` `BrLP` `BrLnP` `BrBP` `BrBnP` `BrDef` `Brt`

### [Trust](https://www.loxone.com/enen/kb/trust/)

*Conceptual page about sharing users/credentials across Miniservers; no function-block abbreviation tables.*

### [Value Validator](https://www.loxone.com/enen/kb/value-validator/)

**Inputs** · `V` `En`

**Outputs** · `V` `E`

**Parameters** · `Tmc` `Min` `Max` `D`

### [Virtual Status](https://www.loxone.com/enen/kb/virtual-status/)

**Inputs** · `I`

> Only an Inputs table (single entry 'I') plus a Properties table; no Outputs or Parameters tables.

### [Wallbox](https://www.loxone.com/enen/kb/wallbox-block/)

**Inputs** · `Ec` `Ecp` `Vc` `Cp` `Mr` `Cac` `Sm1-5` `Lm1-5` `Pm1-5` `Pmm` `Uid` `Ls` `Off` `R`

**Outputs** · `Ca` `Vc` `Cp` `M` `Tp` `Ls` `Mr` `Ccc` `Clc` `Cd` `Cw` `Cm` `Cy` `Lcl` `Cac` `Cld` `Clm` `Cly` `Cclc` `Uid` `Se` `Ss` `API`

**Parameters** · `Muv` `Cfp` `Mro`

### [Wallbox Manager](https://www.loxone.com/enen/kb/wallbox-manager/)

**Inputs** · `Pmax` `Peco` `Off`

**Outputs** · `Cp` `Ap` `API`

**Parameters** · `PrEco` `PrPrio` `Cfp`

### [Window](https://www.loxone.com/enen/kb/skylight/)

**Inputs** · `Co` `Cc` `Tg` `Pos` `Po` `Pc` `Wp` `Off` `Io` `Ic` `CPos` `So`

**Outputs** · `Op` `Cl` `Pos` `TPos` `API`

**Parameters** · `Opd` `Cld` `minTd` `Mld` `SoPos`

### [Window Central](https://www.loxone.com/enen/kb/window-central/)

**Inputs** · `Co` `Cc` `Tg` `Pos` `Po` `Pc` `So` `Wp` `Off`

**Outputs** · `API` `No` `Nc`

> No Parameters table; page has a Properties table instead (entry: Selection).

