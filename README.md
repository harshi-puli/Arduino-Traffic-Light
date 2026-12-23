# Arduino Book Jukebox

A web jukebox styled as a bookshelf. Click a book and an Arduino plays its song on a buzzer while the LEDs take turns lighting up.

## Features
- Three songs: Jingle Bells, Happy Birthday, and a short original tune
- Bookshelf web UI that shows what's playing
- Physical buttons to play a random song or stop

## Parts
- Arduino Uno, breadboard, jumper wires, USB cable
- 3 LEDs and 3 resistors (220Ω or 330Ω)
- Buzzer (passive, to play different notes)
- 2 push buttons

## Wiring
| Part | Arduino pin |
|---|---|
| Red LED | 13 |
| Yellow LED | 12 |
| Green LED | 11 |
| Buzzer (+) | 8 |
| Random song button | 2 |
| Stop button | 3 |

Each LED connects to GND through a resistor. The buzzer and buttons also connect to GND.

## Files
- `jukebox.ino`: Arduino code (songs, lights, buttons)
- `remote.py`: web server that talks to the Arduino over USB
- `page.html`: bookshelf interface

## Setup
1. Upload `jukebox.ino` with Arduino IDE, then close the Serial Monitor.
2. In the project folder:
   ```bash
   python3 -m venv venv
   venv/bin/pip install pyserial
   ```

## Run
```bash
venv/bin/python remote.py
```
The page opens at `http://localhost:8000`. To use a phone on the same Wi-Fi, open `http://YOUR-MAC-IP:8000`. Press Ctrl + C to stop.

## Troubleshooting
- **Resource busy:** close the Serial Monitor and any other running copy of the script.
- **Nothing plays:** check that the jukebox sketch is the one uploaded.