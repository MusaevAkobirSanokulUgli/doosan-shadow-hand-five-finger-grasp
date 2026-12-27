# Five-Finger Conveyor Grasping: Doosan M1013 and Shadow Hand

A Doosan M1013 fitted with a five-finger Shadow Hand picks a bottle from a stopped conveyor. The robot lifts only after all five fingers are confirmed in contact.

[![Demo](media/demo.gif)](https://cdn.jsdelivr.net/gh/MusaevAkobirSanokulUgli/doosan-shadow-hand-five-finger-grasp@main/videos/Doosan_cycle.mp4)

**[Watch the full video](https://cdn.jsdelivr.net/gh/MusaevAkobirSanokulUgli/doosan-shadow-hand-five-finger-grasp@main/videos/Doosan_cycle.mp4)** · [Slow-motion close-up of the five-finger grasp](https://cdn.jsdelivr.net/gh/MusaevAkobirSanokulUgli/doosan-shadow-hand-five-finger-grasp@main/videos/Five_finger_closeup.mp4)

![Isaac Sim](https://img.shields.io/badge/Isaac_Sim-4.5-76B900) ![Python](https://img.shields.io/badge/Python-3-3776AB) ![Validation](https://img.shields.io/badge/validation-simulation-555)

## The problem

A closed hand is not the same as a secure grasp. This version replaces the four-finger hand with a human-like one and turns finger contact into a hard condition for lifting.

## How it works

```mermaid
flowchart LR
    S0["Wrist RGB-D"] --> S1
    S1["First valid detection"] --> S2
    S2["Single STOP request"] --> S3
    S3["Median of 5 fresh frames"] --> S4
    S4["XY correction"] --> S5
    S5["Grasp, proof lift, place"]
```

## Engineering highlights

- **Hand integration.** The Shadow Hand forearm and wrist axes are removed and its palm is mounted on the M1013 flange, for 6 + 22 driven joints.
- **Two-stage closing.** Position targets close the hand, and a pressure-relief stage opens it.
- **Contact-gated lift.** PhysX contacts are read per finger at 240 Hz, and no lift happens without all five.
- **Measured release compensation.** Placement is corrected from a separate release trial instead of being tuned on the test cases.

## Results

| Case | ΔX / ΔY (mm) | Vision error | Placement error |
|---|---:|---:|---:|
| 0 | +33.8 / −23.7 | 0.38 mm | 0.20 mm |
| 1 (video) | +34.0 / +15.3 | 0.38 mm | 0.17 mm |
| 2 | +34.0 / +28.2 | 0.36 mm | 0.24 mm |

| Metric | Result |
|---|---|
| Full physics cycles | 3 / 3 |
| Five-finger contact during transfer | 648 / 648 logged steps in every case |
| Offline tests | 23 / 23 |

All figures come from the logs in the `results` folder.

## Scope and limitations

Simulation only, with one bottle type and three cases. Contact flags show touch, not force. Grasping uses scripted targets with contact checks, not a learned policy. The release compensation is valid only for this simulated hand. Device communication is simulated: `code/hand_replay.py` is a generic handshake mock, and no hardware driver is included.

## Running it

**Offline checks (any laptop, no GPU or Isaac Sim)**

```bash
python3.12 -m venv .venv && source .venv/bin/activate
python -m pip install -r requirements-offline.txt
python code/laptop.py replay --case 1
python code/test_station.py
```

**Full simulation** needs Ubuntu 22.04, an NVIDIA RTX GPU, Isaac Sim 4.5 standalone and FFmpeg. NumPy, SciPy, OpenCV (with `aruco`) and Pillow must be available in the Isaac Python environment. Developed on an RTX A6000.

```bash
export ISAAC_SIM_ROOT=/path/to/isaac-sim-standalone-4.5.0-linux-x86_64
export ISAAC_ASSETS=/path/to/Assets/Isaac/4.5
bash isaac_sim/link_assets.sh
bash RUN_DEMO.sh --case 1
```

## Repository guide

| Path | Contents |
|---|---|
| `code/cell.py` | Robot, hand mounting and physics scene |
| `code/policy.py` | Two-stage grasp and release |
| `code/contacts.py` | Per-finger contact monitoring |
| `code/vision.py` | Calibration and bottle detection |
| `code/test_station.py` | Offline test suite |
| `results/case_*/` | Frames, 240 Hz contacts, metrics |

## Related work

This is one of three variants of the same conveyor cell:

- [doosan-allegro-conveyor-pick-place](https://github.com/MusaevAkobirSanokulUgli/doosan-allegro-conveyor-pick-place): four-finger Allegro Hand baseline
- [doosan-shadow-hand-wrist-camera](https://github.com/MusaevAkobirSanokulUgli/doosan-shadow-hand-wrist-camera): camera moved behind the wrist, with mount and clearance analysis

## Third-party components

Robot geometry comes from the official [Doosan Robotics repository](https://github.com/DoosanRobotics/doosan-robot2) under BSD-3-Clause (`isaac_sim/DOOSAN_LICENSE.txt`). NVIDIA robot assets are not redistributed; they load from your own Isaac Sim asset pack.

## Author

**Akobir Musaev**, Physical AI and robotics developer. [More projects on GitHub](https://github.com/MusaevAkobirSanokulUgli)
