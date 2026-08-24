# KB abbreviation reference

Input, output and parameter **codes** for every documented Loxone function block,
harvested from the Knowledge Base with [`tools/loxkb.py`](../tools/loxkb.py).

Codes **and names**, no descriptions. Both are functional identifiers needed to
read a config; what each one *means* is on the linked page, which is Loxone's to
publish. This is the index you need when holding a config next to the
documentation — see [blocks.md](blocks.md).

**The names matter more than the codes.** Config port names are spelled-out words
(`FadingTime`, `MasterBr`, `Remanence`) that line up with this column, not with the
abbreviations shown in the Loxone Config UI.

Ranges are printed as they appear (`Lc1-8`), not expanded.

| | |
|---|---:|
| documented blocks | 87 |
| with abbreviation tables | 78 |
| codes captured | 1135 |

### [2 Position Controller](https://www.loxone.com/enen/kb/2-position-controller/)

**Inputs**

| code | name |
|---|---|
| `PV` | Process value |
| `Off` | Off / Lock |

**Outputs**

| code | name |
|---|---|
| `O` | Output |

**Parameters**

| code | name |
|---|---|
| `SP` | Setpoint |
| `Hys` | Hysteresis |
| `Inv` | Inverted |

### [3 Position Controller](https://www.loxone.com/enen/kb/3-position-controller/)

**Inputs**

| code | name |
|---|---|
| `PV` | Process value |
| `Off` | Off / Lock |

**Outputs**

| code | name |
|---|---|
| `O1` | Output 1 |
| `O2` | Output 2 |

**Parameters**

| code | name |
|---|---|
| `SP1` | Setpoint 1 |
| `SP2` | Setpoint 2 |

### [AAL Smart Alarm](https://www.loxone.com/enen/kb/aal-smart-alarm/)

**Inputs**

| code | name |
|---|---|
| `A` | Activate alarm |
| `Mvt` | Movement transit room |
| `Mvc` | Movement common room |
| `Mvb` | Movement bedroom |
| `Ca` | Confirm alarm |
| `Off` | Off / Lock |
| `Dis` | Disable |

**Outputs**

| code | name |
|---|---|
| `A1-2` | Alarm level 1-2 |
| `Ca` | Cause of alarm |
| `Ta` | Time and date of alarm |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Tt` | Time transit room |
| `Tc` | Time common room |
| `Tb` | Time bedroom |
| `D` | Alarm level 2 delay |

### [AC Central Controller](https://www.loxone.com/enen/kb/ac-central-controller/)

**Inputs**

| code | name |
|---|---|
| `ϑo` | Outdoor Temperature |
| `Off` | Off / Lock |
| `Ec` | Excess cooling |
| `Eh` | Excess heating |

**Outputs**

| code | name |
|---|---|
| `H` | Heating |
| `C` | Cooling |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Mode` | Mode |
| `ϑLimH` | Temperature Limit Heating |
| `ϑLimC` | Temperature Limit Cooling |
| `Otm` | Outdoor Temperature Mode |

### [AC Unit Controller](https://www.loxone.com/enen/kb/ac-control/)

**Inputs**

| code | name |
|---|---|
| `Tg` | Toggles between On and Off |
| `On` | Set to On |
| `Off` | Off / Lock |
| `ϑt` | Target Temperature |
| `ϑc` | Current Temperature |
| `Mode` | Mode 1-5 |
| `Fan` | Fan speed 0-7 |
| `ADir` | Airflow direction up/down 1-8 |
| `Rtd` | Reset to default |
| `Dwc` | Door / window contact |
| `Pt` | Pause timer |
| `Ls` | Load shedding |
| `Sm` | Silent Mode |

**Outputs**

| code | name |
|---|---|
| `Status` | Device-Status |
| `Mode` | Current Mode 1-5 |
| `Fan` | Fan speed 0-7 |
| `Adir` | Airflow direction up/down 1-7 |
| `ϑt` | Target temperature |
| `ϑc` | Current temperature |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Ptd` | Pause timer duration |
| `Hys` | Hysteresis |
| `O` | Target Offset |
| `minT` | Minimum Target Temperature |
| `maxT` | Maximum Target Temperature |

### [Add (2-way)](https://www.loxone.com/enen/kb/add-2-way/)

**Outputs**

| code | name |
|---|---|
| `O` | (O) = (V1) + (V2) |

**Parameters**

| code | name |
|---|---|
| `V1-2` | Value 1-2 |

> Page has only Outputs and Parameters tables; no Inputs table (the addends V1-2 are listed as parameters).

### [Add (4-way)](https://www.loxone.com/enen/kb/add-4-way/)

**Outputs**

| code | name |
|---|---|
| `O` | (O) = (V1) + (V2) + (V3) + (V4) |

**Parameters**

| code | name |
|---|---|
| `V1-4` | Value 1-4 |

> Page has only Outputs and Parameters tables; no Inputs table (the addends V1-4 are listed as parameters).

### [Alarm Chain](https://www.loxone.com/enen/kb/alarm-chain/)

**Inputs**

| code | name |
|---|---|
| `A` | Alarm |
| `Au` | Urgent alarm |
| `AEs` | Alarm emergency service |
| `T1-3` | Alarm texts 1-3 |
| `Ca` | Confirm alarm |
| `Off` | Off / Lock |

**Outputs**

| code | name |
|---|---|
| `A1-10` | Alarm chain stage 1-10 |
| `AEs` | Alarm text emergency services |
| `As` | Current alarm stage |
| `Ton` | Time of last alarm start |
| `Toff` | Time of last alarm stop |
| `Cc` | Cause of confirmation |
| `Tc` | Time of confirmation |

**Parameters**

| code | name |
|---|---|
| `Rt` | Reaction time |
| `MaxR` | Maximum repetitions |

### [Analogue Memory](https://www.loxone.com/enen/kb/analogue-memory/)

**Inputs**

| code | name |
|---|---|
| `V` | Value |
| `Set` | Set |
| `Off` | Off |

**Outputs**

| code | name |
|---|---|
| `V` | Value |

**Parameters**

| code | name |
|---|---|
| `Rem` | Remanence input |

### [Analogue Multiplexer (2-Way)](https://www.loxone.com/enen/kb/analogue-multiplexer-2-way/)

**Inputs**

| code | name |
|---|---|
| `V1` | Value 1 |
| `V2` | Value 2 |
| `Off` | Off / Lock |

**Outputs**

| code | name |
|---|---|
| `V` | Value |

**Parameters**

| code | name |
|---|---|
| `Sel` | Select value |

### [Analogue Multiplexer (4-Way)](https://www.loxone.com/enen/kb/analogue-multiplexer-4-way/)

**Inputs**

| code | name |
|---|---|
| `V1-4` | Value 1-4 |
| `Off` | Off / Lock |

**Outputs**

| code | name |
|---|---|
| `V` | Value |

**Parameters**

| code | name |
|---|---|
| `Sel` | Select value |

### [Analogue Value Monitor](https://www.loxone.com/enen/kb/analogue-watchdog/)

**Inputs**

| code | name |
|---|---|
| `V` | Value |
| `Off` | Off / Lock |

**Outputs**

| code | name |
|---|---|
| `Te` | 1 when threshold exceeded |

**Parameters**

| code | name |
|---|---|
| `Rem` | Remanence input |
| `TU` | Upper threshold |
| `TL` | Lower threshold |

### [App](https://www.loxone.com/enen/kb/app/)

*Page has no Inputs/Outputs/Parameters tables — only a Properties table (URL, Icon, Symbol color) plus Basic Programming and Documents sections.*

### [Audio Central](https://www.loxone.com/enen/kb/audio-central/)

**Inputs**

| code | name |
|---|---|
| `TgZ` | Toggle Zone |
| `Zon` | Zone On |
| `Zoff` | Zone Off |
| `V+` | Volume+ |
| `V-` | Volume- |
| `V` | Set volume |
| `S+` | Next Source |
| `Play` | Play |
| `AIs` | Source |
| `Pause` | Pause |
| `Stop` | Stop playback |
| `Shuffle` | Shuffle |
| `Repeat` | Repeat |
| `Sleep` | Sleep timer input |
| `TTS` | Text to Speech input |
| `Off` | Off / Lock |
| `Next` | Next track |
| `Prev` | Previous track |
| `T5` | T5 control |
| `DisPc` | Disable periphery control |
| `DisP` | Disable presence |
| `Alarm` | Alarm |
| `FireAlarm` | Fire alarm |
| `Bell` | Bell |
| `Buzzer` | Buzzer |
| `Rtd` | Reset to default |
| `Cs` | Custom sound |

**Outputs**

| code | name |
|---|---|
| `API` | API Connector |
| `Na` | Active Audio Players |

**Parameters**

| code | name |
|---|---|
| `Tdc` | Time double-click |
| `Roff` | Ignore room off command |

> The Inputs table has three continuation rows with an empty abbreviation cell (Music Server / Audioserver variants of S+ and AIs); these were skipped.

### [Audio Player](https://www.loxone.com/enen/kb/audio-player/)

**Inputs**

| code | name |
|---|---|
| `V+` | Volume+ |
| `V-` | Volume- |
| `V` | Set volume |
| `Play` | Play |
| `Pause` | Pause |
| `P` | Presence |
| `Prev` | Previous track |
| `Next` | Next track |
| `Fav` | Set favorite |
| `Alarm` | Alarm |
| `FireAlarm` | Fire alarm |
| `Bell` | Bell |
| `Buzzer` | Buzzer |
| `LineIn` | Set Line In |
| `Off` | Off / Lock |
| `DisPc` | Disable periphery control |
| `DisP` | Disable presence |
| `T5` | T5 control |
| `TTS` | Text to speech |
| `Rtd` | Reset to default |
| `Tg` | Toggle |
| `Cs` | Custom sound |

**Outputs**

| code | name |
|---|---|
| `Stereo LR` | Stereo Left & Right |
| `Play` | Play status |
| `Volume` | Current volume |
| `2C` | Pulse on double-click |
| `3C` | Pulse on triple-click |
| `Stereo L` | Stereo Left |
| `Stereo R` | Stereo Right |
| `V+` | Pulse on Volume+ |
| `V-` | Pulse on Volume- |
| `Sub` | Subwoofer |
| `BTp` | Bluetooth Pairing |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Von` | Power on volume |
| `Vm` | Maximum volume |
| `Vsts` | Step size volume |
| `Va` | Minimum volume alarm sounds |
| `Vbell` | Minimum volume doorbell |
| `Vbuzzer` | Minimum volume alarm clock |
| `Vtts` | Minimum volume TTS and announcements |
| `Tdc` | Time double-click |
| `Roff` | Ignore room off command |
| `BuzzerFav` | Alarm clock favorite |
| `BTp` | Bluetooth pairing |
| `Ft` | Volume Fading Time |

> Outputs table prints some entries as multi-word labels (e.g. "Stereo LR") rather than terse codes; copied as printed.

### [Audio Player Fixed Group](https://www.loxone.com/enen/kb/audio-player-fixed-group/)

**Inputs**

| code | name |
|---|---|
| `V+` | Volume+ |
| `V-` | Volume- |
| `V` | Set volume |
| `Play` | Play |
| `Pause` | Pause |
| `P` | Presence |
| `Prev` | Previous track |
| `Next` | Next track |
| `Fav` | Set favorite |
| `Alarm` | Alarm |
| `FireAlarm` | Fire alarm |
| `Bell` | Bell |
| `Off` | Off / Lock |
| `DisPc` | Disable periphery control |
| `DisP` | Disable presence |
| `T5` | T5 control |
| `TTS` | Text to speech |
| `LineIn` | Set Line In |
| `Cs` | Custom sound |

**Outputs**

| code | name |
|---|---|
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Tdc` | Time double-click |
| `Roff` | Ignore room off command |
| `BTp` | Bluetooth pairing |

### [Automatic Rule](https://www.loxone.com/enen/kb/automatic-rule/)

**Inputs**

| code | name |
|---|---|
| `Tg` | Toggle |
| `Off` | Disable automatic rule |
| `On` | Enable automatic rule |

**Outputs**

| code | name |
|---|---|
| `E` | Enabled |
| `API` | API Connector |

**Parameters**

names · Configuration · Notification when executing

> No parameters table with abbreviation codes; the Properties section lists descriptive settings only.

### [Automatic Shading](https://www.loxone.com/enen/kb/automatic-blinds/)

**Inputs**

| code | name |
|---|---|
| `Tg` | Toggle |
| `Po` | Partial open with push & hold |
| `Pc` | Partial close with push & hold |
| `Co` | Complete open |
| `Cc` | Complete close |
| `So` | Slightly open |
| `Sps` | Sun position automatic start |
| `DisSp` | Disable sun position automatic |
| `Spr` | Sun position automatic restart |
| `Wa` | Wind alarm |
| `Dwc` | Door/window contact |
| `Off` | Off / Lock |
| `Pos` | Position of shading |
| `Slat` | Position of slats |
| `T5` | T5 control |
| `DisPc` | Disable periphery control |

**Outputs**

| code | name |
|---|---|
| `Op` | Open |
| `Cl` | Close |
| `Pos` | Position of shading |
| `Slat` | Position of slats |
| `Sp` | Sun position automatic |
| `Wds` | Wind, door/window contact state |
| `Off` | Off |
| `AQpp` | Command output |
| `TPos` | Target position |
| `API` | API Connector |

**Parameters**

codes · `Wap` `Spe` `Tlc` `Opd` `Cld` `Mld` `Tdc` `Rd` `Bldo` `Bld` `minTd` `Dir` `Dts` `Dte` `Sw` `Sd` `Spm` `Spi` `Spos` `Spoe` `Rdd`

names · Shading type · Wind alarm position · Sun position automatic end action · Time long-click · Opening duration · Closing duration · Motor lock duration · Time double-click · Return duration · Backlash duration opposite · Backlash duration · Minimum travel duration · Compass direction · Direction tolerance start · Direction tolerance end · Slat width · Slat distance · Sun position automatic mode · Sun position automatic interval · Sun position automatic start offset · Sun position automatic end offset · Reference Drive Down

### [Automatic Shading Integrated](https://www.loxone.com/enen/kb/automatic-blinds-integrated/)

**Inputs**

| code | name |
|---|---|
| `Tg` | Toggle |
| `Po` | Partial open with push & hold |
| `Pc` | Partial close with push & hold |
| `Co` | Complete open |
| `Cc` | Complete close |
| `So` | Slightly open |
| `Sps` | Sun position automatic start |
| `DisSp` | Disable sun position automatic |
| `Spr` | Sun position automatic restart |
| `Wa` | Wind alarm |
| `Dwc` | Door/window contact |
| `Off` | Off / Lock |
| `Pos` | Position of shading |
| `Slat` | Position of slats |
| `T5` | T5 control |
| `DisPc` | Disable periphery control |

**Outputs**

| code | name |
|---|---|
| `Pos` | Position of shading |
| `Slat` | Position of slats |
| `Im` | In motion |
| `Blk` | Motor blocked |
| `Obs` | Obstacle |
| `Sp` | Sun position automatic |
| `Wds` | Wind, door/window contact state |
| `Off` | Off |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Wap` | Wind alarm position |
| `Spe` | Sun position automatic end action |
| `Spm` | Sun position automatic mode |
| `Tlc` | Time long-click |
| `Tdc` | Time double-click |
| `Dir` | Compass direction |
| `Dts` | Direction tolerance start |
| `Dte` | Direction tolerance end |
| `Spi` | Sun position automatic interval |
| `Spos` | Sun position automatic start offset |
| `Spoe` | Sun position automatic end offset |
| `Sop` | Slightly open position |
| `Sw` | Slat width |
| `Sd` | Slat distance |
| `Spu` | Slat position upwards movement |

### [BACnet](https://www.loxone.com/enen/kb/bacnet/)

*Conceptual/protocol page, not a function block: no input/output/parameter abbreviation tables, only a properties table (Port, Password, Instance number).*

### [Binary Decoder](https://www.loxone.com/enen/kb/binary-decoder-2/)

**Inputs**

| code | name |
|---|---|
| `V` | Value |

**Outputs**

| code | name |
|---|---|
| `Bit 0-31` | Bit 0-31 |

> No parameters table on the page.

### [Binary Encoder](https://www.loxone.com/enen/kb/binary-encoder/)

**Inputs**

| code | name |
|---|---|
| `Bit 0-31` | Bit 0-31 |

**Outputs**

| code | name |
|---|---|
| `V` | Calculated output value |

> No parameters table on the page.

### [Burglar Alarm](https://www.loxone.com/enen/kb/burglar-alarm/)

**Inputs**

| code | name |
|---|---|
| `P` | Presence |
| `Gb` | Glass breakage |
| `Wc` | Window contacts |
| `Dc` | Door contacts |
| `Ot` | Other |
| `Tg` | Toggle with presence detection |
| `Tgnp` | Toggle without presence detection |
| `A` | Arm with presence detection |
| `Anp` | Arm without presence detection |
| `Ad` | Arm delayed with presence detection |
| `Adnp` | Arm delayed without presence detection |
| `Off` | Off / Lock |
| `Ca` | Confirm alarm |
| `DisPc` | Disable periphery control |

**Outputs**

| code | name |
|---|---|
| `S` | Status |
| `Sa` | Silent alarm |
| `Aa` | Audible alarm |
| `Va` | Visual alarm |
| `Ia` | Internal alarm |
| `Ea` | External alarm |
| `Ra` | Remote alarm |
| `N` | Number of active sensors |
| `At` | Alarm test |
| `Rtad` | Remaining time arming delay |
| `Ca` | Cause of alarm |
| `Ta` | Time and date of alarm |
| `WDs` | Window / door state |
| `WDot` | Text output for open windows / doors |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Rem` | Remanence input |
| `Ard` | Arming delay |
| `Sad` | Silent alarm delay |
| `Aad` | Audible alarm delay |
| `Vad` | Visual alarm delay |
| `Iad` | Internal alarm delay |
| `Ead` | External alarm delay |
| `Rad` | Remote alarm delay |
| `Eip` | Extension of alarm input pulses |
| `Spt` | Second presence sensor time window |
| `Atm` | Alarm test mode |
| `MaxA` | Maximum alarm duration |
| `Sac` | Silent alarm confirmation |
| `Aoc` | Arm open contact |

### [Burglar Alarm Central](https://www.loxone.com/enen/kb/security-overview/)

**Inputs**

| code | name |
|---|---|
| `Tg` | Toggle with presence detection |
| `Tgnp` | Toggle without presence detection |
| `A` | Arm with presence detection |
| `Anp` | Arm without presence detection |
| `Ad` | Arm delayed with presence detection |
| `Adnp` | Arm delayed without presence detection |
| `Off` | Off / Lock |
| `Ca` | Confirm alarm |
| `DisPc` | Disable periphery control |

**Outputs**

| code | name |
|---|---|
| `API` | API Connector |
| `Na` | Active Armed Alarms |

**Parameters**

names · Selection

> Properties table contains no abbreviation codes (Selection / Default Value columns only).

### [Combined Window Contact](https://www.loxone.com/enen/kb/combined-window-contact/)

**Inputs**

| code | name |
|---|---|
| `Open` | 0 = closed, 1 = open |
| `Tilt` | 0 = closed, 1 = tilt |
| `Secured` | 0 = not secured, 1 = secured |

**Outputs**

| code | name |
|---|---|
| `S` | 1 = closed, 2 = tilted, 3 = open, 4 = closed and not locked, 5 = closed and locked, 0 = one or more sensors offline |

**Parameters**

names · Sensor position

> No Parameters table; the page has a Properties table whose entries (e.g. "Sensor position") have no abbreviation column.

### [Command Recognition](https://www.loxone.com/enen/kb/command-recognition/)

**Inputs**

| code | name |
|---|---|
| `T` | Text Input |

**Outputs**

| code | name |
|---|---|
| `Lv` | Last extracted value |

**Parameters**

names · Command recognition · Signed values

> No Parameters table; only a Properties table (Command recognition, Signed values) without abbreviations.

### [Comparator](https://www.loxone.com/enen/kb/comparator/)

**Inputs**

| code | name |
|---|---|
| `V1` | Value 1 |
| `V2` | Value 2 |

**Outputs**

| code | name |
|---|---|
| `De` | 1 when difference exceeded |

**Parameters**

| code | name |
|---|---|
| `Von` | On-value |
| `Voff` | Off-value |

### [Dewpoint Calculator](https://www.loxone.com/enen/kb/dewpoint-calculator/)

**Inputs**

| code | name |
|---|---|
| `ϑ` | Temperature |
| `H` | Relative Humidity |

**Outputs**

| code | name |
|---|---|
| `ϑd` | Dew Point |

**Parameters**

| code | name |
|---|---|
| `O` | Output Offset |

### [Divide](https://www.loxone.com/enen/kb/divide/)

**Outputs**

| code | name |
|---|---|
| `O` | (O) = (V1) / (V2) |

**Parameters**

| code | name |
|---|---|
| `V1` | Value 1 |
| `V2` | Value 2 |

> Page has no Inputs table; V1 and V2 are listed under Parameters.

### [Edge Detection](https://www.loxone.com/enen/kb/edge-detection/)

**Inputs**

| code | name |
|---|---|
| `I` | Input |

**Outputs**

| code | name |
|---|---|
| `P` | Pulse at every edge |
| `On` | Pulse at rising edge |
| `Off` | Pulse at falling edge |

**Parameters**

| code | name |
|---|---|
| `Pd` | Pulse duration |

### [EIB Dimmer](https://www.loxone.com/enen/kb/eib-dimmer/)

**Inputs**

| code | name |
|---|---|
| `+` | Dim+ |
| `-` | Dim- |
| `DisPc` | Disable periphery control |
| `On` | On |
| `Off` | Off |
| `Set` | Sets output (Cdv) to value of input (Set) |
| `S` | Status |
| `Cdv` | Current dim value |

**Outputs**

| code | name |
|---|---|
| `D` | Dimmer output |
| `S` | Status |
| `Cdv` | Current dim value |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Sts` | Step size |
| `Rr` | Repetition rate |

### [EIB push-button](https://www.loxone.com/enen/kb/eib-push-button/)

**Inputs**

| code | name |
|---|---|
| `Tg` | Toggle |
| `Off` | Off |
| `On` | On |
| `DisPc` | Disable periphery control |
| `S` | State |

**Outputs**

| code | name |
|---|---|
| `O` | Output |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Rem` | Remanence input |

### [EIB Shading](https://www.loxone.com/enen/kb/eib-shading/)

**Inputs**

| code | name |
|---|---|
| `Po` | Partial open with push & hold |
| `Pc` | Partial close with push & hold |
| `Pos` | Position |
| `DisPc` | Disable periphery control |

**Outputs**

| code | name |
|---|---|
| `Lo` | Long-term operation |
| `So` | Short-term operation |
| `Pos` | Position of shading |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Tlc` | Time long-click |

### [Emergency Alarm](https://www.loxone.com/enen/kb/emergency-alarm/)

**Inputs**

| code | name |
|---|---|
| `Tg` | Toggle push & hold |
| `A` | Activate alarm |
| `Ca` | Confirm alarm |
| `Off` | Off / Lock |

**Outputs**

| code | name |
|---|---|
| `A` | Alarm |
| `Aon` | Pulse on alarm start |
| `Aoff` | Pulse on alarm end |
| `Ca` | Cause of alarm |
| `Cc` | Cause of confirmation |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Ta` | Push & hold time alarm |
| `Tc` | Push & hold time confirmation |

### [Energy Flow Monitor](https://www.loxone.com/enen/kb/energy-flow-monitor/)

**Inputs**

| code | name |
|---|---|
| `Off` | Off / Lock |

**Outputs**

| code | name |
|---|---|
| `Gpwr` | Grid power |
| `Ppwr` | Production power |
| `Cpwr` | Consumption power |
| `Spwr` | Energy storage power |
| `Ed` | Export today |
| `Id` | Import today |
| `Pd` | Production today |
| `Cd` | Consumption today |
| `Scd` | Self Consumption today |
| `Co2d` | CO2 today |
| `Yd` | Yield today |
| `Rest` | Top Rest Power |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Pre` | kWh price export |
| `Pri` | kWh price import |
| `CO2` | Kg/kWh for CO2 savings |

### [Energy Manager](https://www.loxone.com/enen/kb/energy-manager-2/)

**Inputs**

| code | name |
|---|---|
| `Gpwr` | Grid power |
| `Ppwr` | Production power |
| `Spwr` | Energy storage power |
| `Soc` | Energy storage state of charge |
| `Prio` | Priority selection |
| `Recalc` | Recalculate |
| `L1-12` | Load 1-12 status |
| `Off` | Off / Lock |

**Outputs**

| code | name |
|---|---|
| `Next` | Next Calculation |
| `L1-12` | Load 1-12 |
| `MinSoc` | Minimum state of charge |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `O` | Offset grid power |
| `MinSoc` | Minimum state of charge |
| `MaxSpwr` | Maximum energy storage power |

### [Event Database Connector](https://www.loxone.com/enen/kb/event-database-connector/)

**Inputs**

| code | name |
|---|---|
| `ETr` | Trigger |
| `Uid` | User-ID |
| `CI1` | Custom input 1 |
| `CI2` | Custom input 2 |
| `CI3` | Custom input 3 |
| `CI4` | Custom input 4 |
| `CI5` | Custom input 5 |
| `CI6` | Custom input 6 |
| `CI7` | Custom input 7 |
| `CI8` | Custom input 8 |
| `CI9` | Custom input 9 |
| `CI10` | Custom input 10 |
| `CI11` | Custom input 11 |
| `CI12` | Custom input 12 |
| `CI13` | Custom input 13 |
| `CI14` | Custom input 14 |
| `CI15` | Custom input 15 |
| `CI16` | Custom input 16 |

**Outputs**

| code | name |
|---|---|
| `Log` | Log output |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Td` | Trigger Delay |

### [Fixed Value Meter](https://www.loxone.com/enen/kb/fixed-value-meter/)

**Inputs**

| code | name |
|---|---|
| `S` | State |
| `R` | Reset |

**Outputs**

| code | name |
|---|---|
| `Pf` | Power or flow |
| `Mr` | Meter Reading |
| `Rd` | Reading today |
| `Rld` | Reading yesterday |
| `Rm` | Reading this month |
| `Rlm` | Reading last month |
| `Ry` | Reading this year |
| `Rly` | Reading last year |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Mro` | Meter reading offset |
| `Pf` | Power rating or nominal flow |

### [Home Connect](https://www.loxone.com/enen/kb/home-connect/)

*Conceptual/integration page — no input/output/parameter abbreviation tables. Only a 'Diagnostic Inputs' entry ('Online Status Home Connect', digital 0/1) and a 'Monitor service' property, none with abbreviation codes.*

### [HVAC Controller](https://www.loxone.com/enen/kb/hvac-controller/)

**Inputs**

codes · `Mode` `ϑo` `B` `Off` `Emh` `Fan` `H` `Ec` `Eh`

names · Mode · Outdoor temperature · Boost · Off / Lock · Emergency Heat · Fan · Humidity · Excess cooling

**Outputs**

| code | name |
|---|---|
| `W/W1` | 1st stage heating |
| `W2` | 2nd stage heating |
| `Y` | Compressor |
| `Y2` | 2nd stage cooling |
| `E` | Emergency Heat |
| `O/B` | Reversing valve |
| `G` | Fan |
| `Hmd` | Humidifier |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `minO` | Minimum OFF time |
| `Sot` | Switch-on threshold |
| `Fot` | Fan overrun time |
| `Tt2s` | Time to second stage |
| `∆ϑ` | Delta temperature second stage |
| `mioϑc` | Minimum outdoor temperature cooling |
| `maoϑh` | Maximum outdoor temperature heating |
| `ϑpmic` | Protection temperature minimum cooling |
| `ϑpmih` | Protection temperature minimum heating |
| `ϑpmah` | Protection temperature maximum heating |
| `Hs` | Humidity setpoint |
| `DirV` | Direction valve |
| `Otm` | Outdoor Temperature Mode |

### [Intelligent Room Controller](https://www.loxone.com/enen/kb/intelligent-room-controller/)

**Inputs**

| code | name |
|---|---|
| `Mode` | Mode |
| `ϑt` | Target temperature |
| `ϑc` | Current room temperature |
| `Dwc` | Door / window contact |
| `C` | Comfort |
| `E` | Eco |
| `Bp` | Building protection |
| `P` | Presence |
| `Off` | Off / Lock |
| `DisP` | Disable presence |
| `ϑo` | Outdoor temperature |
| `CO2` | CO2 |
| `H` | Humidity |
| `Fan` | Fan speed 0-7 |
| `ADir` | Airflow direction up/down 1-8 |
| `Rtd` | Reset to default |

**Outputs**

| code | name |
|---|---|
| `H` | Heating |
| `C` | Cooling |
| `HC` | Heating/Cooling |
| `H1-3` | Heating source 1-3 |
| `C1-3` | Cooling source 1-3 |
| `HC1-3` | Heating/Cooling source 1-3 |
| `Shd` | Shading demand |
| `HCm` | Heating / Cooling mode |
| `Error` | Error |
| `TxErr` | Error text |
| `ϑt` | Target temperature |
| `Om` | Current operating mode |
| `Boost` | Boost |
| `Os` | Current temperature mode |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `ϑch` | Temperature comfort heating |
| `ϑcc` | Temperature comfort cooling |
| `ϑchc` | Temperature comfort heating and cooling |
| `ϑd` | Allowed Deviation |
| `ϑeh` | Temperature eco heating |
| `ϑec` | Temperature eco cooling |
| `ϑe` | Allowed Deviation eco mode |
| `ϑsh` | Temperature shading heating |
| `ϑsc` | Temperature shading cooling |
| `ϑfp` | Temperature frost protection |
| `ϑhp` | Temperature heat protection |
| `Vs` | Valve standstill |
| `Cet` | Comfort extend time |
| `EBpet` | Eco / Building protection extend time |
| `Pet` | Presence extend time |
| `Hs` | Heating up speed |
| `Cs` | Cooling down speed |
| `Pwm` | PWM interval |
| `Ddwc` | Delay door/window contact |
| `ϑExc` | Temperature offset Excess Heating/Cooling |

### [Intercom](https://www.loxone.com/enen/kb/intercom-2/)

**Inputs**

| code | name |
|---|---|
| `Bell` | Activate bell |
| `Mute` | Mute bell |
| `TTS` | Text to speech |
| `Off` | Off / Lock |

**Outputs**

| code | name |
|---|---|
| `Bell` | Bell |
| `Mute` | Bell muted |
| `O1` | Custom output 1 |
| `O2` | Custom output 2 |
| `O3` | Custom output 3 |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `maxB` | Maximum bell duration |
| `Bbr` | Button brightness |
| `Bbl` | Activate bell button light |
| `Qon` | ON duration of custom outputs (O1-3) |

### [Irrigation](https://www.loxone.com/enen/kb/irrigation/)

**Inputs**

| code | name |
|---|---|
| `Act` | Activation |
| `Sel` | Select valve |
| `Raf` | Rain forecast |
| `Ra` | Rain |
| `Off` | Off / Lock |

**Outputs**

| code | name |
|---|---|
| `P` | Pump |
| `V1-8` | Valve 1-8 |
| `Av` | Active valve |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `MaxR` | Maximum precipitation in the next set hours |
| `MaxRa` | Maximum rain duration in the last 24 hours |
| `Tv1-8` | Valve Time 1-8 |

### [Lighting Controller](https://www.loxone.com/enen/kb/lighting-controller/)

**Inputs**

| code | name |
|---|---|
| `Lc1-8` | Light circuit 1-8 |
| `M+` | Next mood |
| `M-` | Previous mood |
| `Mood` | Select mood by ID |
| `Off` | Off / Lock |
| `T5/1-8` | T5 control |
| `DisP` | Disable presence / motion |
| `Mo` | Motion |
| `On` | All on |
| `Alarm` | Alarm |
| `Buzzer` | Buzzer |
| `Br` | Current brightness |
| `DisPc` | Disable periphery control |
| `P` | Presence |
| `Rtd` | Reset to default |
| `MBr` | Master Brightness |

**Outputs**

| code | name |
|---|---|
| `Lc1-18` | Light circuit 1-18 |
| `M` | Current mood |
| `2C` | Pulse on double-click |
| `3C` | Pulse on triple-click |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Rem` | Remanence input |
| `Tdc` | Time double-click |
| `Sts` | Step size brightness |
| `Str` | Step rate brightness |
| `MinBr` | Minimum brightness (0 to 50%) |
| `MaxBr` | Maximum brightness (50 to 100%) |
| `Dm` | Dim mode |
| `Lv` | Last value output Lc1-4 |
| `Moet` | Motion extend time |
| `Pto` | Presence automatic timeout |
| `Pm` | Presence mood |
| `Met` | Manual operation extend time |
| `Ao` | Alternative operation Lc1-4 |
| `Afi` | Alarm flashing interval |
| `Fbu` | Fading time buzzer |
| `Brt` | Brightness threshold |
| `Mmd` | Mixing moods duration |
| `Ft` | Fading time |
| `MaxAbr` | Maximum alarm brightness |
| `MinCt` | Minimum color temperature |
| `MaxCt` | Maximum color temperature |

### [Load Manager](https://www.loxone.com/enen/kb/load-manager/)

**Inputs**

| code | name |
|---|---|
| `Gpwr` | Grid power |
| `Gi` | Grid energy import |
| `Tr` | Trigger new averaging interval |
| `S1-12` | Status load 1-12 |
| `Off` | Off |

**Outputs**

| code | name |
|---|---|
| `L1-12` | Lock load 1-12 |
| `Ap` | Available power |
| `AvgP` | Average power |
| `TsU` | Time since update averaging interval |
| `MaxPe` | Maximum power exceeded |
| `ApPeak` | Available power Peak |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `MaxP` | Maximum power |
| `Hys` | Hysteresis |
| `MaxTp` | Maximum technical power |

### [Mail and Parcel Box](https://www.loxone.com/enen/kb/mail-and-parcel-box/)

**Inputs**

| code | name |
|---|---|
| `DisN` | Disable Notifications |
| `P` | Package received |
| `M` | Mail received |
| `Cp` | Confirm package |
| `Cm` | Confirm mail |

**Outputs**

| code | name |
|---|---|
| `P` | Package present |
| `M` | Mail present |
| `Pon` | Pulse on package received |
| `Poff` | Pulse on package confirmed |
| `Mon` | Pulse on mail received |
| `Moff` | Pulse on mail confirmed |
| `Txle` | Text of last event |
| `API` | API Connector |

**Parameters**

names · Number of Entries · Assigned Paketsafe Air device

> The parameters table on this page lists full-text settings ("Number of Entries", "Assigned Paketsafe Air device") rather than short abbreviation codes, so no parameter abbreviations are reported.

### [Meter](https://www.loxone.com/enen/kb/meter/)

**Inputs**

| code | name |
|---|---|
| `Pf` | Power or flow |
| `Mr` | Meter reading |
| `R` | Reset |

**Outputs**

| code | name |
|---|---|
| `Pf` | Power or flow |
| `Mr` | Meter Reading |
| `Rd` | Reading today |
| `Rld` | Reading yesterday |
| `Rm` | Reading this month |
| `Rlm` | Reading last month |
| `Ry` | Reading this year |
| `Rly` | Reading last year |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Mro` | Meter reading offset |

### [Meter & Storage](https://www.loxone.com/enen/kb/meter-storage/)

**Inputs**

| code | name |
|---|---|
| `Pf` | Power or flow |
| `Mrd` | Meter reading Discharge |
| `Mrc` | Meter reading Charge |
| `Slvl` | Storage level or state of charge |
| `R` | Reset |

**Outputs**

| code | name |
|---|---|
| `Pf` | Power or flow |
| `Mrd` | Meter Reading discharge |
| `Rdd` | Reading today discharge |
| `Rldd` | Reading yesterday discharge |
| `Rmd` | Reading this month discharge |
| `Rlmd` | Reading last month discharge |
| `Ryd` | Reading this year discharge |
| `Rlyd` | Reading last year discharge |
| `Mrc` | Meter Reading charge |
| `Rdc` | Reading today charge |
| `Rldc` | Reading yesterday charge |
| `Rmc` | Reading this month charge |
| `Rlmc` | Reading last month charge |
| `Ryc` | Reading this year charge |
| `Rlyc` | Reading last year charge |
| `Slvl` | Storage level or state of charge |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Mrod` | Meter reading offset discharge |
| `Mroc` | Meter reading offset charge |

### [Meter Bidirectional](https://www.loxone.com/enen/kb/meter-bidirectional/)

**Inputs**

| code | name |
|---|---|
| `Pf` | Power or flow |
| `Mrc` | Meter reading Consumption |
| `Mrd` | Meter reading Delivery |
| `R` | Reset |

**Outputs**

| code | name |
|---|---|
| `Pf` | Power or flow |
| `Mrc` | Meter Reading consumption |
| `Rdc` | Reading today consumption |
| `Rldc` | Reading yesterday consumption |
| `Rmc` | Reading this month consumption |
| `Rlmc` | Reading last month consumption |
| `Ryc` | Reading this year consumption |
| `Rlyc` | Reading last year consumption |
| `Mrd` | Meter Reading delivery |
| `Rdd` | Reading today delivery |
| `Rldd` | Reading yesterday delivery |
| `Rmd` | Reading this month delivery |
| `Rlmd` | Reading last month delivery |
| `Ryd` | Reading this year delivery |
| `Rlyd` | Reading last year delivery |
| `API` | API Connector |

**Parameters**

codes · `Mroc` `Mrod`

names · Meter reading offset consumption · Meter reading offset delivery · Power/Flow direction · Relative metering · Report invalid Meter Reading

### [Miniserver Shortcut](https://www.loxone.com/enen/kb/miniserver-shortcut/)

*No Inputs/Outputs/Parameters tables on this page; it only has a Properties table (no abbreviation column) plus programming examples.*

### [MinMax](https://www.loxone.com/enen/kb/minmax/)

**Inputs**

| code | name |
|---|---|
| `Off` | Off / Lock |

**Outputs**

| code | name |
|---|---|
| `Min` | Current minimum value |
| `Max` | Current maximum value |

**Parameters**

| code | name |
|---|---|
| `V1-4` | Value 1-4 |

### [MinMax since Reset](https://www.loxone.com/enen/kb/minmax-since-reset/)

**Inputs**

| code | name |
|---|---|
| `V` | Value |
| `R` | Reset |

**Outputs**

| code | name |
|---|---|
| `Min` | Minimum |
| `Max` | Maximum |

**Parameters**

| code | name |
|---|---|
| `Rem` | Remanence input |

### [Mixing Valve Controller](https://www.loxone.com/enen/kb/mixing-valve-controller/)

**Inputs**

| code | name |
|---|---|
| `ϑt` | Target temperature |
| `ϑc` | Current temperature |
| `Off` | Off |
| `DisPc` | Disable periphery control |

**Outputs**

| code | name |
|---|---|
| `V` | Valve |
| `O` | Open |
| `C` | Close |
| `Error` | Error |
| `API` | API Connector |

**Parameters**

codes · `Td` `St` `Kp%` `Ki%` `Offm` `Mode` `MinP` `MaxP` `Inv` `Vs`

names · Travel duration mixing valve · Sampling time · Gain · Integral part · Off mode · Mode · Minimum Position · Maximum Position · Invert · Valve standstill · Use for System Status Messages

### [Modulo](https://www.loxone.com/enen/kb/modulo/)

**Outputs**

| code | name |
|---|---|
| `Int` | Integer |
| `Dec` | Decimals |

**Parameters**

| code | name |
|---|---|
| `V1-2` | Value 1-2 |

> Page has no Inputs table; only Outputs and Parameters.

### [Multiplicator Project](https://www.loxone.com/enen/kb/multiplicator-project/)

*Conceptual page about distributing identical programming across Miniservers; no abbreviation tables.*

### [Multiply](https://www.loxone.com/enen/kb/multiply/)

**Outputs**

codes · `O`


**Parameters**

| code | name |
|---|---|
| `V1-2` | Value 1-2 |

> Page has no Inputs table; only Outputs and Parameters.

### [Network Intercommunication](https://www.loxone.com/enen/kb/network-intercommunication/)

*Conceptual/configuration page — no inputs/outputs/parameters abbreviation tables.*

### [Power Supply & Backup](https://www.loxone.com/enen/kb/power-supply-backup-block/)

**Outputs**

| code | name |
|---|---|
| `Pt` | Power total |
| `Bm` | Backup mode |
| `P1-7` | Power 1-7 |
| `Soc` | Battery state of charge |
| `Ol` | Overload |
| `API` | API Connector |

**Parameters**

names · Number of Entries

> Only an outputs table with abbreviations; no inputs or parameter abbreviations printed.

### [Presence](https://www.loxone.com/enen/kb/presence/)

**Inputs**

| code | name |
|---|---|
| `Act` | Activate |
| `Ext` | Extend |
| `AE` | Activate / Extend |
| `Off` | Off / Lock |

**Outputs**

| code | name |
|---|---|
| `Pc` | Presence combined |
| `P` | Presence |
| `Pon` | Pulse on presence start |
| `Poff` | Pulse on presence end |
| `Pd` | Current presence duration |
| `Warn` | Switch-off warning |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Pet` | Presence extend time |
| `Tw` | Switch-off warning time |

### [Pulse by](https://www.loxone.com/enen/kb/pulse-by/)

**Inputs**

| code | name |
|---|---|
| `T` | Text |

**Outputs**

| code | name |
|---|---|
| `P` | Pulse when search pattern is found. |

**Parameters**

| code | name |
|---|---|
| `Pd` | Pulse Duration |

### [Pulse Generator](https://www.loxone.com/enen/kb/pulse-generator/)

**Inputs**

| code | name |
|---|---|
| `Off` | Off / Lock |
| `Inv` | Invert |

**Outputs**

| code | name |
|---|---|
| `P` | Pulse |

**Parameters**

| code | name |
|---|---|
| `Rem` | Remanence input |
| `Don` | Duration On |
| `Doff` | Duration Off |

### [Pulse Meter](https://www.loxone.com/enen/kb/pulse-meter/)

**Inputs**

| code | name |
|---|---|
| `P` | Pulse |
| `F` | Frequency |
| `R` | Reset |

**Outputs**

| code | name |
|---|---|
| `Pf` | Power or flow |
| `Mr` | Meter Reading |
| `Rd` | Reading today |
| `Rld` | Reading yesterday |
| `Rm` | Reading this month |
| `Rlm` | Reading last month |
| `Ry` | Reading this year |
| `Rly` | Reading last year |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Np` | Number of pulses per unit |
| `Mro` | Meter reading offset |

### [Pulse Meter & Storage](https://www.loxone.com/enen/kb/pulse-meter-storage/)

**Inputs**

| code | name |
|---|---|
| `Pd` | Pulse discharge |
| `Pc` | Pulse charge |
| `Fd` | Frequency discharge |
| `Fc` | Frequency charge |
| `Slvl` | Storage level or state of charge |
| `R` | Reset |

**Outputs**

| code | name |
|---|---|
| `Pf` | Power or flow |
| `Mrd` | Meter Reading discharge |
| `Rdd` | Reading today discharge |
| `Rldd` | Reading yesterday discharge |
| `Rmd` | Reading this month discharge |
| `Rlmd` | Reading last month discharge |
| `Ryd` | Reading this year discharge |
| `Rlyd` | Reading last year discharge |
| `Mrc` | Meter Reading charge |
| `Rdc` | Reading today charge |
| `Rldc` | Reading yesterday charge |
| `Rmc` | Reading this month charge |
| `Rlmc` | Reading last month charge |
| `Ryc` | Reading this year charge |
| `Rlyc` | Reading last year charge |
| `Slvl` | Storage level or state of charge |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Npd` | Number of pulses per unit |
| `Npc` | Number of pulses per unit |
| `Mrod` | Meter reading offset discharge |
| `Mroc` | Meter reading offset charge |

### [Pulse Meter Bidirectional](https://www.loxone.com/enen/kb/pulse-meter-bidirectional/)

**Inputs**

| code | name |
|---|---|
| `Pc` | Pulse consumption |
| `Pd` | Pulse delivery |
| `Fc` | Frequency consumption |
| `Fd` | Frequency delivery |
| `R` | Reset |

**Outputs**

| code | name |
|---|---|
| `Pf` | Power or flow |
| `Mrc` | Meter Reading consumption |
| `Rdc` | Reading today consumption |
| `Rldc` | Reading yesterday consumption |
| `Rmc` | Reading this month consumption |
| `Rlmc` | Reading last month consumption |
| `Ryc` | Reading this year consumption |
| `Rlyc` | Reading last year consumption |
| `Mrd` | Meter Reading delivery |
| `Rdd` | Reading today delivery |
| `Rldd` | Reading yesterday delivery |
| `Rmd` | Reading this month delivery |
| `Rlmd` | Reading last month delivery |
| `Ryd` | Reading this year delivery |
| `Rlyd` | Reading last year delivery |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Npc` | Number of pulses per unit |
| `Npd` | Number of pulses per unit |
| `Mroc` | Meter reading offset consumption |
| `Mrod` | Meter reading offset delivery |

### [Push Button](https://www.loxone.com/enen/kb/push-button/)

**Inputs**

| code | name |
|---|---|
| `Tr` | Trigger |
| `Off` | Off / Lock |
| `DisPc` | Disable periphery control |

**Outputs**

| code | name |
|---|---|
| `O` | Output |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Rem` | Remanence input |
| `Don` | On-duration of output (O) |

### [Push Notification](https://www.loxone.com/enen/kb/push-notification/)

*Conceptual page: no Inputs/Outputs/Parameters tables, only programming example and notification display/sound sections.*

### [Radio Buttons (16x)](https://www.loxone.com/enen/kb/radio-buttons-16x/)

**Inputs**

| code | name |
|---|---|
| `I1-16` | Input 1-16 |
| `+` | Next output |
| `-` | Previous output |
| `Sel` | Select output |
| `Off` | Off / Lock |
| `DisPc` | Disable periphery control |

**Outputs**

| code | name |
|---|---|
| `O1-16` | Output 1-16 |
| `N` | Number of active output |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Rem` | Remanence input |
| `Max` | Max. outputs |
| `Sk0` | Skip 0 |

### [RGB Lighting Controller](https://www.loxone.com/enen/kb/rgb-scene-controller/)

**Inputs**

| code | name |
|---|---|
| `AI` | Analogue input RGB |
| `+` | Trigger next scene |
| `-` | Trigger previous scene |
| `AIs` | Scene |
| `Dis` | Disable |
| `R` | Reset |
| `O` | On |

**Outputs**

| code | name |
|---|---|
| `AQr` | Analogue output for the red LED |
| `AQg` | Analogue output for the green LED |
| `AQb` | Analogue output for the blue LED |
| `AQs` | Analogue Output - Value indicating currently active scene |
| `AQa` | Analog output RGB |

**Parameters**

| code | name |
|---|---|
| `Rem` | Remanence input |

### [Roof Window Shading](https://www.loxone.com/enen/kb/skylight-blinds/)

**Inputs**

| code | name |
|---|---|
| `Tg` | Toggle |
| `Po` | Partial open with push & hold |
| `Pc` | Partial close with push & hold |
| `Co` | Complete open |
| `Cc` | Complete close |
| `Dwc` | Door/window contact |
| `Wa` | Wind alarm |
| `Off` | Off / Lock |
| `Pos` | Position of shading |
| `T5` | T5 control |
| `DisPc` | Disable periphery control |
| `So` | Slightly open |
| `Sps` | Sun position automatic start |
| `DisSp` | Disable sun position automatic |
| `Spr` | Sun position automatic restart |

**Outputs**

| code | name |
|---|---|
| `Op` | Open |
| `Cl` | Close |
| `Pos` | Position of shading |
| `Wds` | Wind, door/window contact state |
| `Off` | Off |
| `Sp` | Sun position automatic |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Wap` | Wind alarm position |
| `Opd` | Opening duration |
| `Cld` | Closing duration |
| `Mld` | Motor lock duration |
| `Tdc` | Time double-click |
| `Tlc` | Time long-click |
| `minTd` | Minimum travel duration |
| `Spm` | Sun position automatic mode |
| `Spe` | Sun position automatic end action |
| `Dir` | Compass direction |
| `Dts` | Direction tolerance start |
| `Dte` | Direction tolerance end |
| `Pi` | Pitch |
| `Spos` | Sun position automatic start offset |
| `Spoe` | Sun position automatic end offset |
| `Sop` | Slightly open position |

### [Selection Switch +/-](https://www.loxone.com/enen/kb/selection-switch-plus-minus/)

**Inputs**

| code | name |
|---|---|
| `+` | Value+ |
| `-` | Value- |
| `V` | Set value |
| `Off` | Off / Lock |
| `DisPc` | Disable periphery control |

**Outputs**

| code | name |
|---|---|
| `O` | Output |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Rem` | Remanence input |
| `Vmin` | Minimum value |
| `Vmax` | Maximum value |
| `Sts` | Step size |
| `Rr` | Repetition rate |
| `Vdef` | Default value |

### [Sequence Controller](https://www.loxone.com/enen/kb/sequential-controller/)

**Inputs**

| code | name |
|---|---|
| `S1-8` | Activate sequence 1-8 |
| `AI1-8` | Inputs 1-8 |
| `S` | Select sequence |
| `Off` | Off / Lock |
| `Rem` | Remanence input |

**Outputs**

| code | name |
|---|---|
| `AQ1-8` | Outputs 1-8 |
| `S` | Current active sequence |
| `L` | Current program line |
| `TQ` | Text output |
| `API` | API Connector |

**Parameters**

names · Configuration · Interval[ms]

> No Parameters table; the page has a Properties table (Configuration, Interval[ms]) instead.

### [Session Database Connector](https://www.loxone.com/enen/kb/session-database-connector/)

**Inputs**

| code | name |
|---|---|
| `SStart` | Session start |
| `SEnd` | Session end |
| `Uid` | User-ID |
| `CI1` | Custom input 1 |
| `CI2` | Custom input 2 |
| `CI3` | Custom input 3 |
| `CI4` | Custom input 4 |
| `CI5` | Custom input 5 |
| `CI6` | Custom input 6 |
| `CI7` | Custom input 7 |
| `CI8` | Custom input 8 |
| `CI9` | Custom input 9 |
| `CI10` | Custom input 10 |
| `CI11` | Custom input 11 |
| `CI12` | Custom input 12 |
| `CI13` | Custom input 13 |
| `CI14` | Custom input 14 |
| `CI15` | Custom input 15 |
| `CI16` | Custom input 16 |

**Outputs**

| code | name |
|---|---|
| `Log` | Log output |
| `Sa` | Session active |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Td` | Trigger Delay |

### [SIA DC-09](https://www.loxone.com/enen/kb/sia-dc-09/)

*No Inputs/Outputs/Parameters tables; only a Properties table of configuration settings (Server address, Polling [s], Protocol, etc.) with no abbreviation codes.*

### [Spot Price Optimizer](https://www.loxone.com/enen/kb/spot-price-optimizer/)

**Inputs**

codes · `Off` `Tr` `+0 to +23`

names · Off / Lock · Trigger · Relative Mode: Price in the hour now +0 to +23 · Absolute Mode: Price in the hour 00:00 to 23:00

**Outputs**

| code | name |
|---|---|
| `O` | Active Output |
| `Cv` | Current Price |
| `vHigh` | Very High |
| `High` | High |
| `Low` | Low |
| `vLow` | Very Low |
| `Max` | Highest Price |
| `Min` | Lowest Price |
| `Avg` | Average Price |
| `Nv` | Next Price |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Demand` | Demand |
| `Period` | Period |
| `Minimum Runtime` | Minimum Runtime |
| `Max` | Max |
| `I2` | Variable Input 2 |
| `I3` | Variable Input 3 |

> Parameters table lists some full-word labels (Demand, Period, Minimum Runtime) in the Abbreviation column; reproduced as printed.

### [Status Monitor](https://www.loxone.com/enen/kb/status-monitor/)

**Inputs**

| code | name |
|---|---|
| `Stat` | Status |

**Outputs**

| code | name |
|---|---|
| `Txlc` | Text last change |
| `Csr` | Count state rest |
| `Cs1-10` | Count state 1-10 |
| `API` | API Connector |

> No Parameters table; page has a Properties section instead (no abbreviation codes).

### [Subtract](https://www.loxone.com/enen/kb/subtract/)

**Outputs**

| code | name |
|---|---|
| `O` | (O) = (V1) - (V2) |

**Parameters**

| code | name |
|---|---|
| `V1-2` | Value 1-2 |

> Page has only Outputs and Parameters tables; no Inputs table.

### [Switch (On/Off)](https://www.loxone.com/enen/kb/selection-switch-onoff/)

**Inputs**

| code | name |
|---|---|
| `Son` | Switch on |
| `Soff` | Switch off |
| `Off` | Off / Lock |
| `DisPc` | Disable periphery control |

**Outputs**

| code | name |
|---|---|
| `O` | Output |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Rem` | Remanence input |

### [Tablet](https://www.loxone.com/enen/kb/tablet/)

**Inputs**

| code | name |
|---|---|
| `Ds` | Default screen |
| `P` | Presence |
| `Dnd` | Do not disturb |

**Outputs**

| code | name |
|---|---|
| `DBr` | Current display brightness |
| `Cac` | Charging active |
| `Blvl` | Battery level |
| `Ui` | User interaction |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `DBr` | Display brightness |
| `SBr` | Screensaver brightness |
| `Lm` | Light mode |
| `Hs` | Header style |

### [Text Generator](https://www.loxone.com/enen/kb/text-generator/)

**Inputs**

| code | name |
|---|---|
| `Tr` | Triggers output |
| `V1-8` | Value 1-8 |
| `Uid` | User-ID |

**Outputs**

| code | name |
|---|---|
| `Txt` | Generated text |
| `Txt1-4` | Generated text 1-4 |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Td` | Trigger Delay |
| `Tu` | Update Interval |

### [Touch Pure Flex Controller](https://www.loxone.com/enen/kb/touch-pure-flex-controller/)

**Inputs**

| code | name |
|---|---|
| `P` | Presence |
| `DnD` | Do not Disturb |
| `LbT` | Light by Touch |
| `L` | Lighting active |
| `Br` | Room brightness |
| `Set` | Set Brightness |
| `Off` | Off |
| `Don` | Display On |
| `Bl` | Backlight On |
| `Txt` | Display Text |

**Outputs**

| code | name |
|---|---|
| `CBrB` | Current Brightness Backlight |
| `P` | Presence |
| `L` | Lighting Active |
| `B` | Bright |
| `Br` | Room brightness |
| `BrD` | Brightness Display & status LEDs |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `BrDP` | Dark and Presence Brightness |
| `BrDnP` | Dark and no Presence Brightness |
| `BrLP` | Lighting and Presence Brightness |
| `BrLnP` | Lighting and no Presence Brightness |
| `BrBP` | Bright and Presence Brightness |
| `BrBnP` | Bright and no Presence Brightness |
| `BrDef` | Default Brightness |
| `Brt` | Brightness threshold |

### [Trust](https://www.loxone.com/enen/kb/trust/)

*Conceptual page about sharing users/credentials across Miniservers; no function-block abbreviation tables.*

### [Value Validator](https://www.loxone.com/enen/kb/value-validator/)

**Inputs**

| code | name |
|---|---|
| `V` | Value |
| `En` | Enable |

**Outputs**

| code | name |
|---|---|
| `V` | Value |
| `E` | Error |

**Parameters**

| code | name |
|---|---|
| `Tmc` | Minimum Change Interval |
| `Min` | Minimum Value |
| `Max` | Maximum Value |
| `D` | Delay |

### [Virtual Status](https://www.loxone.com/enen/kb/virtual-status/)

**Inputs**

| code | name |
|---|---|
| `I` | Input |

> Only an Inputs table (single entry 'I') plus a Properties table; no Outputs or Parameters tables.

### [Wallbox](https://www.loxone.com/enen/kb/wallbox-block/)

**Inputs**

| code | name |
|---|---|
| `Ec` | Enable charging |
| `Ecp` | Enable charging priority |
| `Vc` | Vehicle Connected |
| `Cp` | Current charging power |
| `Mr` | Meter reading |
| `Cac` | Charging active |
| `Sm1-5` | Set charging mode 1-5 |
| `Lm1-5` | Limit charging mode 1-5 |
| `Pm1-5` | Price charging mode 1-5 |
| `Pmm` | Price charging mode manual |
| `Uid` | User ID |
| `Ls` | Load shedding |
| `Off` | Off / Lock |
| `R` | Reset meter reading outputs |

**Outputs**

| code | name |
|---|---|
| `Ca` | Charging allowed |
| `Vc` | Vehicle connected |
| `Cp` | Current charging power |
| `M` | Current charging mode |
| `Tp` | Target charging power |
| `Ls` | Load shedding |
| `Mr` | Meter reading |
| `Ccc` | Consumption current charge |
| `Clc` | Consumption last charge |
| `Cd` | Consumption today |
| `Cw` | Consumption this week |
| `Cm` | Consumption this month |
| `Cy` | Consumption this year |
| `Lcl` | Last charge log |
| `Cac` | Charging active |
| `Cld` | Consumption yesterday |
| `Clm` | Consumption last month |
| `Cly` | Consumption last year |
| `Cclc` | Charging costs last charge |
| `Uid` | User Id |
| `Se` | Pulse Session ended |
| `Ss` | Pulse Session started |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Muv` | Mode after unplugging the vehicle |
| `Cfp` | Connection fee per hour |
| `Mro` | Meter reading offset |

### [Wallbox Manager](https://www.loxone.com/enen/kb/wallbox-manager/)

**Inputs**

| code | name |
|---|---|
| `Pmax` | Maximum total power |
| `Peco` | Power for Eco charging |
| `Off` | Off / Lock |

**Outputs**

| code | name |
|---|---|
| `Cp` | Current power |
| `Ap` | Assigned Power |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `PrEco` | Price Eco |
| `PrPrio` | Price Priority |
| `Cfp` | Connection fee per hour |

### [Window](https://www.loxone.com/enen/kb/skylight/)

**Inputs**

| code | name |
|---|---|
| `Co` | Complete open |
| `Cc` | Complete close |
| `Tg` | Toggle |
| `Pos` | Position of window |
| `Po` | Partial open with push & hold |
| `Pc` | Partial close with push & hold |
| `Wp` | Weather protection |
| `Off` | Off / Lock |
| `Io` | Is open |
| `Ic` | Is closed |
| `CPos` | Current position |
| `So` | Slightly Open |

**Outputs**

| code | name |
|---|---|
| `Op` | Open |
| `Cl` | Close |
| `Pos` | Position of Window |
| `TPos` | Target position |
| `API` | API Connector |

**Parameters**

| code | name |
|---|---|
| `Opd` | Opening duration |
| `Cld` | Closing duration |
| `minTd` | Minimum travel time |
| `Mld` | Motor lock duration |
| `SoPos` | Slightly Open Position |

### [Window Central](https://www.loxone.com/enen/kb/window-central/)

**Inputs**

| code | name |
|---|---|
| `Co` | Complete open |
| `Cc` | Complete close |
| `Tg` | Toggle |
| `Pos` | Position of window |
| `Po` | Partial open with push & hold |
| `Pc` | Partial close with push & hold |
| `So` | Slightly Open |
| `Wp` | Weather protection |
| `Off` | Off / Lock |

**Outputs**

| code | name |
|---|---|
| `API` | API Connector |
| `No` | Open windows |
| `Nc` | Closed windows |

**Parameters**

names · Selection

> No Parameters table; page has a Properties table instead (entry: Selection).

