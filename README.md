
Bucket Challenge 


Bucket Challenge ist ein Spiel welches älteren Menschen fördert sich Kognitiv und körperlich zu beteiligen, indem sie einen Ball in einen Bucket werfen, sodass sie möglichst viele Punkte erzielen. It was built as part of the *Physical Computing* module at OST.

![Finished project](docs/assets/images/hero.jpg)

▶️ **[Watch the demo video](docs/assets/video/demo.mp4)**

**Team:** [Name 1](https://github.com/username1), [Name 2](https://github.com/username2)  
**Course:** Physical Computing, OST – [Semester, Year]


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


**Brief:** Bucket Challenge ist ein Spiel welches älteren Menschen fördert sich Kognitiv und körperlich zu beteiligen, indem sie einen Ball in einen Bucket werfen, sodass sie möglichst viele Punkte erzielen.

**Idea:** Seniorinnen und Senioren haben die Möglichkeit die Bucket Challenge entweder im Einzelmodus oder im Zwei Spielermodus zu spielen. Ziel ist es alle Levels (9) zu erreichen, dann ist das Spiel beendet.

**Inspiration:** Inspiriert von Beer Pong

**Target audience & context:** Für Seniorinnen und Senioren gedacht, können aber auch andere Altersgruppen teilnehmen

**Motivation:** Damit ältere Menschen immer noch in Bewegung bleiben und falls gewollt mit anderen zusammen zu Spielen wie in alten Zeiten. 

**Goal of the user/player:** Der Spieler versucht den Ball in den Eimer (Bucket) zu schiessen, wenn er dies schafft kommt er ein Level weiter. Je höher das Level desto schwieriger ist es denn Ball in denn Eimer zu bekommen. Ziel ist es alle Levels (9 Levels) zu erreichen.

![Concept sketch](docs/assets/images/concept-sketch.jpg)
<img width="1600" height="1062" alt="Storyboard" src="https://github.com/user-attachments/assets/57ff1f94-e2cc-4a59-ab61-5a5ddc29cd24" />

---

## How to Play / How to Use


1. **Start:** Auf dem Display steht "wähle einen Modus" und die LEDs leuchten weiss.
2. **Countdown:** Man kann mit den ModulinoButtons auswählen ob Einzelspieler (Button A) oder zu zweit (Button B). Button C ist der Reset Button, den man jeweils zweimal drücken muss um den Reset zu bestätigen.
3. **Play:** Falls Spieler Einzelmodus gewählt hat:
4. LEDs leuchten Rot
5. Spieler versucht Ball in den Eimer zu treffen, falls getroffen erscheint die neue Punktzahl auf dem Display und es gibt einen kurzen Buzzerton. es gibt jeweils 3 verschiedene Level Stufen.
6. Level 1-3 bewegt sich der Eimer nicht
7. Level 4-6 bewegt sich der Eimer linear von links nach rechts
8. Level 7-9 bewegt er sich "random", er kann mal nach links dann plötzlich stoppen und danach sich weiter nach rechts bewegen
9. Falls Spieler Zwei Spielermodus gewählt hat:
10. gleiches Konzept mit den Levels und der Punktzahl auf Display/Buzzer
11. Zum von Spieler 1 zu Spieler 2 zu wechseln gibt es die DualButtons
12. Spieler 1 ist rot (wird mit LEDs angezeigt und steht auf Display), und Spieler 2 ist Blau
13. nach jedem Wurf muss der DualButton gedrückt werden, da es nicht automatisch den Spieler wechselt
14. **Feedback:** Feedback gibt es durch Buzzertöne, LEDs und dem Display
15. **End:** Wenn alle Levels erreicht wurden gibt es wieder einen kurzen Buzzerton und auf dem Display steht "Spiel ende"
16. **Reset:** Neue Runde wird mit dem Reset Button (Button C) gestartet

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
| 1 | Arduino Nano ESP32 | [Arduino Store](https://store.arduino.cc/products/nano-esp32) |
| 1 | Modulino Buttons | Game mode and reset (A, B, C), Qwiic / I²C |
| 1 | Modulino Distance | Detects the ball in the bucket, Qwiic / I²C |
| 1 | Modulino Pixels | Status LEDs (white / red / blue), Qwiic / I²C |
| 1 | Modulino Buzzer | Sound feedback, Qwiic / I²C |
| 1 | OLED display (SH1106) | Shows mode, score and level |
| 1 | Dual button | Player change in two-player mode |
| 1 | Servo motor DSpower DS-S007M | Moves the bucket slider via lever and linkage; 25-tooth output |
| 1 | USB-C power bank, ≥ 1 A | |
| – | Jumper wires, Qwiic cables, screws | |
| – | 3D-printed parts | see [3D-Printed Parts](#2-3d-printed-parts) |

### Software

- [MicroPython firmware for Arduino Nano ESP32 – version x.y](https://micropython.org/download/)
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
| Servo lever, 200 mm (7 mm hub) | [`Servohebel_200mm_Aufnahme_7mm_25Zaehne.stl`](3d-models/stl/Servohebel_200mm_Aufnahme_7mm_25Zaehne.stl) | 1 | tbd | tbd | tbd | tbd | tbd |
| Linkage 230 mm, snap-fit (V31) | `Verbindung_230mm_Snapfit_V31.stl` | 1 | tbd | tbd | tbd | tbd | tbd |
| Securing clip under the pin head | [`Sicherungsclip_unter_Zapfenkopf.stl`](3d-models/stl/Sicherungsclip_unter_Zapfenkopf.stl) | 1 | tbd | tbd | tbd | tbd | tbd |
| Rail 300 mm | `SCHIENE_30CM_EIN_STUECK_31_8MM.stl` | 1 | tbd | tbd | tbd | tbd | tbd |
| Slider 120 × 100 mm | `Schlitten_EINTEILIG_Platte_120x100mm_mit_Zapfen.stl` | 1 | tbd | tbd | tbd | tbd | tbd |
| Servo holder (smaller version) | file to be added | 1 | tbd | tbd | tbd | tbd | tbd |

Earlier versions and fit tests are kept for reference: linkage with ring and hook ([`Verbindung_230mm_Ring_Schlitten_Haken_Servo_90Grad.stl`](3d-models/stl/Verbindung_230mm_Ring_Schlitten_Haken_Servo_90Grad.stl)), servo lever with 6 mm hub, and the fit tests (`Passprobe_*.stl`, `ZUERST_Passprobe_*.stl`).

**Source files:** [`3d-models/source/`](3d-models/source/) – tbd  
**Printer used:** tbd

### 3. Assembly

1. [Print all parts. Remove supports from the lid.]
2. [Insert the arcade buttons into the lid and secure them with the nuts.]
3. [Solder / connect the wires following the wiring diagram.]
4. [Mount the board on the standoffs with M3 screws.]
5. [Close the case.]

| Step 2 | Step 3 | Step 5 |
|--------|--------|--------|
| ![](docs/assets/images/assembly-1.jpg) | ![](docs/assets/images/assembly-2.jpg) | ![](docs/assets/images/assembly-3.jpg) |

### 4. Uploading the Code


1. Flash MicroPython onto the board using the **Arduino MicroPython Installer** ([install guide](https://docs.arduino.cc/micropython/first-steps/install-guide/)).
2. Open this repository in **VS Code** and connect the board via USB.
3. Install the libraries in the extension's **Manage Libraries** view: search the Arduino package index (e.g. `modulino`), or install from GitHub by URL (e.g. `github:arduino/arduino-modulino-mpy`).
4. Upload everything from [`src/`](src/) (including the `lib/` folder) to the board using the extension's **Board File System** view.
5. *(Optional)* Copy `src/secrets_example.py` to `secrets.py`, enter your WiFi credentials and upload it too.
6. Reset the board – `main.py` runs automatically.

> 💡 While developing, use **Mount Folder** to make `src/` available on the board without uploading, and **Run current file** to test a script.

### 5. Companion Software (optional)


[e.g. `cd app && npm install && npm run dev`, then connect the board via USB and click "Connect".]

### 6. Configuration (optional)


| Setting | File | Default | Description |
|---------|------|---------|-------------|
| `ROUND_TIME` | `src/config.py` | `60` | Length of a round in seconds |
| `BUTTON_PIN` | `src/config.py` | `2` | GPIO of the start button |

---

## Code Overview


```
src/
├── main.py            # Entry point: setup + main loop / state machine
├── config.py          # Pins and settings
├── secrets_example.py # WiFi credentials template (copy to secrets.py)
└── lib/               # Third-party / helper libraries
```

**Program flow:** [Describe in a few sentences: what happens on start-up, how the main loop works, how input is read (polling, interrupts, async), how states change.]

### How it works


- **[Modulino Movement]:** [Core input. A peak in acceleration is detected as a step; the tilt direction decides where the player moves.]
- **[LED Matrix]:** [Shows the maze state. Also used for debugging.]
- **[ESP-NOW link]:** [The controller sends `(row_change, col_change)`; the receiver answers with `"wall"`, `"ok"` or `"goal"`.]

**Interesting parts:** [Highlight 1–2 pieces of code you're proud of or that were tricky, e.g. debouncing, non-blocking timers, ESP-NOW communication. Link to the line: `src/main.py#L42`.]

---

## Credits & License

- [arduino-modulino-mpy](https://github.com/arduino/arduino-modulino-mpy) – Modulino library by Arduino
- Servo library and course material: *Physical Computing*, OST
- Inspiration: Beer Pong

This project is licensed under the [MIT License](LICENSE). 
---

## Feedback and Questions

Interested in this project or want to build your own? Open an [issue](../../issues) or get in touch: [Instagram / LinkedIn / email].
