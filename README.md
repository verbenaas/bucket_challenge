<!--
=====================================================================
  PHYSICAL COMPUTING PROJECT – DOCUMENTATION TEMPLATE
=====================================================================
  How to use this template:
  1. Replace every [placeholder in square brackets] with your own content.
  2. Delete these instruction comments once you've filled a section.
     They are invisible on GitHub but still clutter the file.
  3. Keep the section order – reviewers look for things in the same place.
  4. Test your docs: could a classmate rebuild your project using ONLY
     this README and the files in this repo? If not, keep writing.
  See SUBMISSION_CHECKLIST.md before you hand in.
=====================================================================
-->

Bucket Challenge 

<!-- One or two sentences: what is it, who is it for, why is it fun/useful?
     Then a hero image or GIF of the finished project. -->

Bucket Challenge ist ein Spiel welches älteren Menschen fördert sich Kognitiv und körperlich zu beteiligen, indem sie einen Ball in einen Bucket werfen, sodass sie möglichst viele Punkte erzielen. It was built as part of the *Physical Computing* module at OST.

![Finished project](docs/assets/images/hero.jpg)

▶️ **[Watch the demo video](docs/assets/video/demo.mp4)**
<!-- Show the project IN USE by real people, 30–90 s. Drag & drop the video into the
     README editor on github.com, or link YouTube/Vimeo.
     ⚠️ Do NOT link a school OneDrive/SharePoint folder – outsiders can't open it. -->

**Team:** [Name 1](https://github.com/username1), [Name 2](https://github.com/username2)  
**Course:** Physical Computing, OST – [Semester, Year]

<!-- Optional: offer a second language, e.g. [Deutsche Version](README_DE.md) -->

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

<!-- Explain the IDEA, not the technology.
     - What problem, experience or feeling are you designing for?
     - Where did the idea come from? (Inspiration, references, existing games)
     - Who is the target audience and in which context is it used?
     - What makes it "physical"? Why is it better as an object than an app? -->

**Brief:** Bucket Challenge ist ein Spiel welches älteren Menschen fördert sich Kognitiv und körperlich zu beteiligen, indem sie einen Ball in einen Bucket werfen, sodass sie möglichst viele Punkte erzielen.

**Idea:** Seniorinnen und Senioren haben die Möglichkeit die Bucket Challenge entweder im Einzelmodus oder im Zwei Spielermodus zu spielen. Ziel ist es alle Levels (9) zu erreichen, dann ist das Spiel beendet.

**Inspiration:** Inspiriert von Beer Pong

**Target audience & context:** Für Seniorinnen und Senioren gedacht, können aber auch andere Altersgruppen teilnehmen

**Motivation:** Damit ältere Menschen immer noch in Bewegung bleiben und falls gewollt mit anderen zusammen zu Spielen wie in alten Zeiten. 

**Goal of the user/player:** Der Spieler versucht den Ball in den Eimer (Bucket) zu schiessen, wenn er dies schafft kommt er ein Level weiter. Je höher das Level desto schwieriger ist es denn Ball in denn Eimer zu bekommen. Ziel ist es alle Levels (9 Levels) zu erreichen.

<!-- Optional: early sketches or a concept drawing help a lot. -->
![Concept sketch](docs/assets/images/concept-sketch.jpg)
<img width="1600" height="1062" alt="Storyboard" src="https://github.com/user-attachments/assets/57ff1f94-e2cc-4a59-ab61-5a5ddc29cd24" />

---

## How to Play / How to Use

<!-- Step-by-step from the user's perspective, from switching it on to the end.
     Write it so that someone who has never seen the project can use it. -->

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

<!-- This is the heart of a physical computing project: the mapping between
     what the HUMAN does (input) and what the OBJECT does (output).
     List every interaction. Add a short GIF/photo for the most important ones. -->

| # | User action (input) | Sensor / component | System response (output) |
|---|---------------------|--------------------|--------------------------|
| 1 | [Presses the big red button] | [Arcade button on GPIO 5] | [LED ring turns red, buzzer beeps] |
| 2 | [Tilts the device] | [Modulino Movement (IMU)] | [Ball on the LED matrix rolls in that direction] |
| 3 | [Holds hand over the box] | [Distance sensor] | [Melody gets faster the closer the hand is] |
| 4 | [ … ] | [ … ] | [ … ] |

<!-- Show the most important interactions as short GIFs (2–5 s each), one per gesture. -->

| Push it | Twist it | Shake it |
|---------|----------|----------|
| ![push](docs/assets/images/interaction-push.gif) | ![twist](docs/assets/images/interaction-twist.gif) | ![shake](docs/assets/images/interaction-shake.gif) |

<!-- Optional but recommended: a state diagram of your program.
     GitHub renders Mermaid diagrams directly – edit the one below. -->

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Countdown: Start button pressed
    Countdown --> Playing: 3-2-1 finished
    Playing --> Playing: Correct input / +1 point
    Playing --> GameOver: Timer runs out
    GameOver --> Idle: Reset button pressed
```

**Design decisions:** [Why did you choose these inputs/outputs? What did you try that didn't work for users? What feedback (sound, light, haptics) makes the interaction feel clear?]

<!-- Project-specific content: if your project has content beyond the hardware
     (word lists, quiz questions, songs/melodies, levels, card decks…), add a
     section here explaining where it lives and how to change or extend it. -->

---

## Requirements

### Hardware

<!-- Full bill of materials. Be specific (exact model, not just "a sensor"),
     add a link where to buy it. A copy is in hardware/BOM.csv. -->

| Qty | Component | Notes / Link |
|-----|-----------|--------------|
| 1 | [Arduino Nano ESP32] | [link] |
| 1 | [Arduino Modulino Buzzer] | Qwiic / I²C |
| 2 | [Illuminated arcade button, 30 mm] | [link] |
| 1 | [Grove LCD 16×2 (I²C)] | [link] |
| 1 | [USB-C power bank, ≥ 1 A] | |
| – | Jumper wires, Qwiic cables, screws (M3 × 10) | |
| – | 3D-printed enclosure | see [3D-Printed Parts](#3d-printed-parts) |

### Software

- [MicroPython firmware for Arduino Nano ESP32 – version x.y](https://micropython.org/download/)
- [Arduino MicroPython Installer](https://labs.arduino.cc/en/labs/micropython-installer) (to flash the firmware)
- [Visual Studio Code](https://code.visualstudio.com/) with the [MicroPython for Arduino](https://github.com/ost-micropython-extension/micropython-for-arduino) extension (to upload code and install libraries)

### Libraries

<!-- Every library your code imports that isn't built in. Say where to get it
     and which version you used. If you copied it into src/lib, say so. -->

| Library | Purpose | Source |
|---------|---------|--------|
| `modulino` | Buzzer / Modulino sensors | [arduino/arduino-modulino-mpy](https://github.com/arduino/arduino-modulino-mpy) |
| `[lcd_i2c.py]` | LCD driver | included in `src/lib/` |
| `network`, `machine`, `time` | WiFi, pins, timing | built into MicroPython |

---

## How to Build

<!-- Imagine a classmate with your parts on the table. Guide them through
     building it, in order, with photos. Number the steps. -->

### 1. Wiring

<!-- A wiring diagram is REQUIRED. Fritzing, Cirkit Designer, Wokwi, or a clean
     hand drawing are all fine. Put the source file in hardware/wiring/.
     Also add a pin table – it's the quickest reference. -->

![Wiring diagram](hardware/wiring/wiring-diagram.png)

| Component | Component pin | Board pin |
|-----------|---------------|-----------|
| Green button | Signal | D2 |
| Green button LED | + | D3 (via 220 Ω) |
| LCD | SDA / SCL | A4 / A5 (I²C) |
| Modulino Buzzer | Qwiic | Qwiic connector |
| [ … ] | | |

> ⚠️ [Any pitfalls: e.g. "The button uses the internal pull-up, so it reads 0 when pressed."]

### 2. 3D-Printed Parts

<!-- If you 3D printed or laser cut ANYTHING, upload:
     - the printable files (.stl / .3mf) in 3d-models/stl/
     - the editable source (.f3d, .step, .blend, Tinkercad link, …) in 3d-models/source/
     and list the print settings so others get the same result.
     If you did not print anything, describe your enclosure instead and delete the table. -->

| Part | File | Qty | Material | Layer height | Infill | Supports | Print time |
|------|------|-----|----------|--------------|--------|----------|------------|
| Case bottom | [`case_bottom.stl`](3d-models/stl/case_bottom.stl) | 1 | PLA | 0.2 mm | 15 % | No | ~3 h |
| Case lid | [`case_lid.stl`](3d-models/stl/case_lid.stl) | 1 | PLA | 0.2 mm | 15 % | Yes | ~2 h |
| Button holder | [`button_holder.stl`](3d-models/stl/button_holder.stl) | 2 | PETG | 0.2 mm | 20 % | No | ~20 min |

**Source files:** [`3d-models/source/`](3d-models/source/) – [Fusion 360 / Tinkercad link / OnShape link]  
**Printer used:** [e.g. Prusa MK4, Bambu Lab P1S]

![Render of the enclosure](docs/assets/images/enclosure-render.png)

### 3. Assembly

1. [Print all parts. Remove supports from the lid.]
2. [Insert the arcade buttons into the lid and secure them with the nuts.]
3. [Solder / connect the wires following the wiring diagram.]
4. [Mount the board on the standoffs with M3 screws.]
5. [Close the case.]

<!-- Photos of intermediate steps are worth a lot here. -->
| Step 2 | Step 3 | Step 5 |
|--------|--------|--------|
| ![](docs/assets/images/assembly-1.jpg) | ![](docs/assets/images/assembly-2.jpg) | ![](docs/assets/images/assembly-3.jpg) |

### 4. Uploading the Code

<!-- Several boards (e.g. a controller + a receiver talking over ESP-NOW)?
     Put each one's code in its own folder (src/controller/, src/receiver/),
     write the upload steps per board, and say how to find/set MAC addresses. -->

1. Flash MicroPython onto the board using the **Arduino MicroPython Installer** ([install guide](https://docs.arduino.cc/micropython/first-steps/install-guide/)).
2. Open this repository in **VS Code** and connect the board via USB.
3. Install the libraries in the extension's **Manage Libraries** view: search the Arduino package index (e.g. `modulino`), or install from GitHub by URL (e.g. `github:arduino/arduino-modulino-mpy`).
4. Upload everything from [`src/`](src/) (including the `lib/` folder) to the board using the extension's **Board File System** view.
5. *(Optional)* Copy `src/secrets_example.py` to `secrets.py`, enter your WiFi credentials and upload it too.
6. Reset the board – `main.py` runs automatically.

> 💡 While developing, use **Mount Folder** to make `src/` available on the board without uploading, and **Run current file** to test a script.

### 5. Companion Software (optional)

<!-- Does your project talk to a computer, web app, Processing sketch or phone?
     Explain how to install and run it (commands, dependencies, versions), how it
     connects to the board (Serial, WiFi, BLE, …), and put its code in /app.
     Delete this section otherwise. -->

[e.g. `cd app && npm install && npm run dev`, then connect the board via USB and click "Connect".]

### 6. Configuration (optional)

<!-- Anything a builder might want to change: pins, timings, difficulty,
     WiFi, language, number of players… Point to the exact constants in the code. -->

| Setting | File | Default | Description |
|---------|------|---------|-------------|
| `ROUND_TIME` | `src/config.py` | `60` | Length of a round in seconds |
| `BUTTON_PIN` | `src/config.py` | `2` | GPIO of the start button |

---

## Code Overview

<!-- Help others understand (and modify) your code. Briefly describe each file
     and the overall program flow.
     Don't paste your whole program into the README – link to the files instead.
     A short snippet (≤ 15 lines) to explain a tricky part is fine. -->

```
src/
├── main.py            # Entry point: setup + main loop / state machine
├── config.py          # Pins and settings
├── secrets_example.py # WiFi credentials template (copy to secrets.py)
└── lib/               # Third-party / helper libraries
```

**Program flow:** [Describe in a few sentences: what happens on start-up, how the main loop works, how input is read (polling, interrupts, async), how states change.]

### How it works

<!-- Explain the role of each key component and how the parts talk to each other.
     One short paragraph per component. -->

- **[Modulino Movement]:** [Core input. A peak in acceleration is detected as a step; the tilt direction decides where the player moves.]
- **[LED Matrix]:** [Shows the maze state. Also used for debugging.]
- **[ESP-NOW link]:** [The controller sends `(row_change, col_change)`; the receiver answers with `"wall"`, `"ok"` or `"goal"`.]

**Interesting parts:** [Highlight 1–2 pieces of code you're proud of or that were tricky, e.g. debouncing, non-blocking timers, ESP-NOW communication. Link to the line: `src/main.py#L42`.]

---

## Credits & License

- [Library / tutorial / 3D model you reused – with link and author]
- [Sound effects from … ]
- Thanks to [ … ]

This project is licensed under the [MIT License](LICENSE). <!-- or choose another: https://choosealicense.com -->

---

## Feedback and Questions

Interested in this project or want to build your own? Open an [issue](../../issues) or get in touch: [Instagram / LinkedIn / email].
