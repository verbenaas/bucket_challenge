
Bucket Challenge 


Bucket Challenge ist ein Spiel, welches ältere Menschen fördert, sich kognitiv und körperlich zu beteiligen, indem sie einen Ball in einen Bucket werfen, sodass sie möglichst viele Punkte erzielen. It was built as part of the *Physical Computing* module at OST.

▶️ **[Watch the demo video](docs/assets/video/VID_20261205_194947_klein.mp4)**

**Team:** Ambra Di Mario ([verbenaas](https://github.com/verbenaas)), Audrey Kümmerle, Mia Kind (group 9)  
**Course:** Physical Computing (Informatikseminar 1), OST – autumn semester 2026


---

## Table of Contents

1. [Concept](#concept)
2. [How to Play / How to Use](#how-to-play--how-to-use)
3. [Key Interactions](#key-interactions)
4. [Requirements](#requirements)
5. [How to Build](#how-to-build)
6. [Code Overview](#code-overview)
7. [Credits & License](#credits--license)
8. [Feedback and Questions](#feedback-and-questions)

---

## Concept


**Brief:** Bucket Challenge ist ein Spiel, welches ältere Menschen fördert, sich kognitiv und körperlich zu beteiligen, indem sie einen Ball in einen Bucket werfen, sodass sie möglichst viele Punkte erzielen.

**Idea:** Seniorinnen und Senioren haben die Möglichkeit, die Bucket Challenge entweder im Einzelmodus oder im Zwei-Spielermodus zu spielen. Ziel ist es, alle Levels (9) zu erreichen, dann ist das Spiel beendet.

**Inspiration:** Inspiriert von Beer Pong

**Target audience & context:** Für Seniorinnen und Senioren gedacht, es können aber auch andere Altersgruppen teilnehmen

**Motivation:** Damit ältere Menschen immer noch in Bewegung bleiben und falls gewollt mit anderen zusammen zu spielen wie in alten Zeiten. 

**Goal of the user/player:** Der Spieler versucht den Ball in den Eimer (Bucket) zu schiessen. Wenn er dies schafft, kommt er ein Level weiter. Je höher das Level, desto schwieriger ist es, den Ball in den Eimer zu bekommen. Ziel ist es, alle Levels (9 Levels) zu erreichen.

*Initial concept storyboard. The final design differs slightly (buttons A / B / C, white / red / blue LEDs, 9 levels).*

<img width="1600" height="1062" alt="Storyboard" src="https://github.com/user-attachments/assets/57ff1f94-e2cc-4a59-ab61-5a5ddc29cd24" />

---

## How to Play / How to Use


1. **Start:** Auf dem Display steht "wähle einen Modus" und die LEDs leuchten weiss.
2. **Mode selection:** Man kann mit den ModulinoButtons auswählen, ob Einzelspieler (Button A) oder zu zweit (Button B). Button C ist der Reset-Button, den man jeweils zweimal drücken muss, um den Reset zu bestätigen.
3. **Play:** Falls der Spieler den Einzelmodus gewählt hat:
   - Die LEDs leuchten rot.
   - Der Spieler versucht, den Ball in den Eimer zu treffen. Falls getroffen, erscheint die neue Punktzahl auf dem Display und es gibt einen kurzen Buzzerton. Es gibt jeweils 3 verschiedene Levelstufen:
     - Level 1-3: Der Eimer bewegt sich nicht.
     - Level 4-6: Der Eimer bewegt sich linear von links nach rechts.
     - Level 7-9: Der Eimer bewegt sich "random": Er kann mal nach links fahren, dann plötzlich stoppen und danach sich weiter nach rechts bewegen.
4. **Two-player mode:** Falls der Spieler den Zwei-Spielermodus gewählt hat:
   - Es gilt das gleiche Konzept mit den Levels und der Punktzahl auf Display und Buzzer.
   - Um von Spieler 1 zu Spieler 2 zu wechseln, gibt es den DualButton.
   - Spieler 1 ist rot (wird mit den LEDs angezeigt und steht auf dem Display), Spieler 2 ist blau.
   - Nach jedem Wurf muss der DualButton gedrückt werden, da der Spieler nicht automatisch wechselt.
5. **Feedback:** Feedback gibt es durch Buzzertöne, LEDs und das Display.
6. **End:** Wenn alle Levels erreicht wurden, gibt es wieder einen kurzen Buzzerton und auf dem Display steht "Spiel ende".
7. **Reset:** Eine neue Runde wird mit dem Reset-Button (Button C) gestartet.

---

## Key Interactions


| # | User action (input) | Sensor / component | System response (output) |
|---|---------------------|--------------------|--------------------------|
| 1 | Switches the game on | Arduino Nano ESP32 | Display shows "wähle einen Modus", LEDs light up white |
| 2 | Presses Button A (single player) or Button B (two players) | Modulino Buttons | Mode is selected, LEDs turn red (player 1) |
| 3 | Throws the ball into the bucket | Modulino Distance in the bucket | New score on the display, short buzzer sound |
| 4 | Reaches level 4 / level 7 | Game logic + servo | Bucket starts moving left-right (level 4-6) or randomly (level 7-9) |
| 5 | Presses the dual button after a throw (two-player mode) | Dual button | Next player is active: player 1 red, player 2 blue |
| 6 | Reaches all 9 levels | Game logic | Short buzzer sound, display shows "Spiel ende" |
| 7 | Presses Button C twice | Modulino Buttons | Game is reset and a new round can be started |



```mermaid
stateDiagram-v2
    [*] --> ModeSelect
    ModeSelect --> Playing: Button A (1 player) / Button B (2 players)
    Playing --> Playing: Hit / +1 point, level up
    Playing --> GameOver: All 9 levels reached
    GameOver --> ModeSelect: Button C pressed twice
    Playing --> ModeSelect: Button C pressed twice (reset)
```


---

## Requirements

### Hardware


| Qty | Component | Notes / Link |
|-----|-----------|--------------|
| 2 | Arduino Nano ESP32 | [Arduino Store](https://store.arduino.cc/products/nano-esp32). Board 1 = control unit (buttons, display, LEDs, buzzer), board 2 = bucket unit (distance sensors, servo). The two boards communicate wirelessly (method tbd). |
| 1 | Modulino Buttons | Game mode and reset (A, B, C), Qwiic / I²C |
| 2 | Modulino Distance | Detects the ball in the bucket (hit if distance < 15 cm), Qwiic / I²C, on board 2 |
| 1 | Modulino Pixels | Status LEDs (white / red / blue), Qwiic / I²C |
| 1 | Modulino Buzzer | Sound feedback, Qwiic / I²C |
| 1 | OLED display (SH1106) | Shows mode, score and level |
| 1 | Dual button | Player change in two-player mode |
| 1 | Servo motor DSPower S007M | Moves the bucket slider via lever and linkage; 25-tooth output, metal gears, 3.8 kg·cm at 4.8 V (4.2 kg·cm at 6 V) |
| 1 | USB-C power bank, ≥ 1 A | |
| – | Jumper wires, Qwiic cables, screws | |
| – | 3D-printed parts | see [3D-Printed Parts](#2-3d-printed-parts) |

### Software

- [MicroPython firmware for Arduino Nano ESP32](https://micropython.org/download/)
- [Arduino MicroPython Installer](https://labs.arduino.cc/en/labs/micropython-installer) (to flash the firmware)
- [Visual Studio Code](https://code.visualstudio.com/) with the [MicroPython for Arduino](https://github.com/ost-micropython-extension/micropython-for-arduino) extension (to upload code and install libraries)

### Libraries


| Library | Purpose | Source |
|---------|---------|--------|
| `modulino` | Buttons, Distance, Pixels, Buzzer | [arduino/arduino-modulino-mpy](https://github.com/arduino/arduino-modulino-mpy) |
| `servo` | Servo control (`goto`, `free`) | provided in the course *Physical Computing*, OST |
| display driver (SH1106) | OLED display | tbd |
| `machine`, `time` | Pins, PWM, timing | built into MicroPython |

---

## How to Build


### 1. Wiring


![Wiring diagram](hardware/wiring/wiring-diagram.png)

| Component | Component pin | Board pin |
|-----------|---------------|-----------|
| Servo | Signal (PWM, 50 Hz) | D8 |
| Modulino Buttons / Distance / Pixels / Buzzer | Qwiic | Qwiic connector (I²C) |
| OLED display | tbd | tbd |
| Dual button | tbd | tbd |

> ⚠️ Pin assignments marked "tbd" still have to be completed from the final wiring.

### 2. 3D-Printed Parts


| Part | File | Qty | Material | Layer height | Infill | Supports | Print time |
|------|------|-----|----------|--------------|--------|----------|------------|
| Servo lever, 200 mm (7 mm hub) | [`Servohebel_200mm_Aufnahme_7mm_25Zaehne.stl`](3d-models/stl/Servohebel_200mm_Aufnahme_7mm_25Zaehne.stl) | 1 | PLA | 0.2 mm | 15 % | yes* | tbd |
| Linkage 230 mm, snap-fit (V31) | `Verbindung_230mm_Snapfit_V31.stl` | 1 | PLA | 0.2 mm | 15 % | yes* | tbd |
| Securing clip under the pin head | [`Sicherungsclip_unter_Zapfenkopf.stl`](3d-models/stl/Sicherungsclip_unter_Zapfenkopf.stl) | 1 | PLA | 0.2 mm | 15 % | yes* | tbd |
| Rail 300 mm | [`SCHIENE_30CM_EIN_STUECK_31_8MM.stl`](3d-models/stl/SCHIENE_30CM_EIN_STUECK_31_8MM.stl) | 1 | PLA | 0.2 mm | 15 % | yes* | tbd |
| Slider 120 × 100 mm | [`Schlitten_EINTEILIG_Platte_120x100mm_mit_Zapfen.stl`](3d-models/stl/Schlitten_EINTEILIG_Platte_120x100mm_mit_Zapfen.stl) | 1 | PLA | 0.2 mm | 15 % | yes* | tbd |
| Servo holder (smaller version) | `Servohalter_25x10mm_Waende10mm_Kabelausgang.stl` | 1 | PLA | 0.2 mm | 15 % | yes* | tbd |
| Bucket with 200 mm opening | `01_Eimer_Oeffnung_200mm.stl` | 1 | PLA | 0.2 mm | 15 % | yes* | tbd |
| Electronics compartment (universal) | `02_Elektronikfach_universal.stl` | 1 | PLA | 0.2 mm | 15 % | yes* | tbd |
| Cable channel fit test, 30 mm | `08_Probe_Kabelkanal_30mm.stl` | 1 | PLA | 0.2 mm | 15 % | yes* | tbd |

Earlier versions and fit tests are kept for reference: linkage with ring and hook ([`Verbindung_230mm_Ring_Schlitten_Haken_Servo_90Grad.stl`](3d-models/stl/Verbindung_230mm_Ring_Schlitten_Haken_Servo_90Grad.stl)), servo lever with 6 mm hub, and the fit tests (`Passprobe_*.stl`, `ZUERST_Passprobe_*.stl`).

**Source files:** [`3d-models/source/`](3d-models/source/) – tbd  
**Printer used:** Elegoo Neptune 3 Plus, PLA filament  
**Slicer profile:** Cura "Fast - 0.2 mm" (0.4 mm nozzle, 2 wall lines, 4 top and 4 bottom layers)  
**Temperatures:** nozzle 205 °C (first layer 210 °C), bed 70 °C  
**Speed:** print speed 60 mm/s, first layer 30 mm/s, travel 150 mm/s  
**Retraction:** 1.0 mm at 25 mm/s  

\*Supports were enabled in the profile (everywhere, 50°, zig zag); not every part needs them.

### 3. Assembly

1. Print all parts from the table above.
2. Mount the servo in the servo holder and screw the lever onto the servo output (25 teeth, 7 mm hub).
3. Place the slider on the 300 mm rail.
4. Connect the lever and the slider with the 230 mm linkage.
5. Mount the electronics (Arduino Nano ESP32, Modulinos, display) and connect the Modulinos via Qwiic.

### 4. Uploading the Code


1. Flash MicroPython onto the board using the **Arduino MicroPython Installer** ([install guide](https://docs.arduino.cc/micropython/first-steps/install-guide/)).
2. Open this repository in **VS Code** and connect the board via USB.
3. Install the libraries in the extension's **Manage Libraries** view: search the Arduino package index (e.g. `modulino`), or install from GitHub by URL (e.g. `github:arduino/arduino-modulino-mpy`).
4. Upload everything from [`src/`](src/) (including the `lib/` folder) to the board using the extension's **Board File System** view.
5. *(Optional)* Copy `src/secrets_example.py` to `secrets.py`, enter your WiFi credentials and upload it too.
6. Reset the board – `main.py` runs automatically.

> 💡 While developing, use **Mount Folder** to make `src/` available on the board without uploading, and **Run current file** to test a script.

---

## Code Overview


```
src/
├── main.py            # Entry point (game logic, in progress)
├── config.py          # Pins and settings
├── servo_test.py      # Servo test
├── servo_test2.py     # Mechanics test: servo moves between two positions
├── secrets_example.py # WiFi credentials template (copy to secrets.py)
└── lib/               # Third-party / helper libraries
```

**Program flow:** The game logic is still in development. At the moment `src/servo_test2.py` moves the servo in small steps back and forth between position 300 and 700 and releases it at the end. This was used to test the mechanics.

### How it works


- **Modulino Buttons:** Select the mode (A = single player, B = two players) and reset the game (C, pressed twice).
- **Modulino Distance:** Sits in the bucket and detects the ball, which counts as a hit.
- **Modulino Pixels:** Shows the state with colours: white when waiting, red for player 1, blue for player 2.
- **Modulino Buzzer:** Plays a short sound on a hit and at the end of the game.
- **OLED display:** Shows the mode, the score and the level.
- **Servo, lever, linkage and slider:** Move the bucket along the rail in levels 4 to 9.

---

## Credits & License

- [arduino-modulino-mpy](https://github.com/arduino/arduino-modulino-mpy) – Modulino library by Arduino
- Servo library and course material: *Physical Computing*, OST
- Inspiration: Beer Pong

This project is licensed under the [MIT License](LICENSE).

---

## Feedback and Questions

Interested in this project or want to build your own? Open an [issue](../../issues).
