# RF Thawing System

A high school engineering project (2023–2024): a freezer drawer that thaws food with 40.68 MHz radio-frequency energy, so heat builds up inside the food instead of only at the surface. The project covered a user survey (173 responses), concept and mechanical design, a prototype and comparison tests.

| Closed | Open |
| --- | --- |
| ![Prototype, closed](images/prototype-closed.jpg) | ![Prototype, open](images/prototype-open.jpg) |

The RF hardware is off the shelf. My part was the concept, the experiments, the data analysis and the report.

## Design

1. The user picks a compartment and a time on the device or in the app concept.
2. RF output starts only if the drawer is detected as closed.
3. Temperature and humidity sensors report the state of the food.
4. A tuning unit switches relays to choose a suitable output level.
5. Output stops at the target of -4 °C and 30% relative humidity, or when time runs out, and the user is notified.

![Exploded view of the drawer](images/exploded-view.jpg)

| RF module | Tuning unit | Electrode plate |
| --- | --- | --- |
| ![RF module](images/rf-module.jpg) | ![Tuning unit](images/tuning-unit.jpg) | ![Electrode plate](images/electrode.jpg) |

| Breadboard test | RF waveform | App mockup |
| --- | --- | --- |
| ![Breadboard test](images/breadboard-test.jpg) | ![RF waveform](images/rf-waveform.jpg) | ![App mockup](images/app-mockup.jpg) |

## Results

Time to bring each food to 0 °C, as recorded in the report:

| Food | Water bath | Microwave | RF |
| --- | --- | --- | --- |
| Steak, 200 g | 10 min 35 s | 4 min 52 s | **4 min 06 s** |
| Shrimp, 150 g | 8 min 21 s | 4 min 01 s | **3 min 45 s** |
| Ice cream mooncake, 100 g | 3 min 47 s | 1 min 58 s | **1 min 33 s** |

Unevenness while thawing the 100 g mooncake, measured as the share of the surface whose lightness differed by more than 3% (lower is better):

| Time | Water bath | Microwave | RF |
| --- | --- | --- | --- |
| 45 s | 20% | 15% | 9% |
| 1 min | 25% | 19% | 7% |
| 1 min 15 s | 33% | 14% | 5% |
| 1 min 30 s | 27% | 9% | 1% |

The report gives one value per condition, with no repeat runs or error estimates, so these are early indications and not a proven advantage.

## Simulation

`simulation/thawing_simulation.py` runs the control logic described above. It is not the device's firmware: sensor readings are random numbers and no hardware is involved. The app is a design mockup.

```
python3 simulation/thawing_simulation.py
```

## Safety

This repository documents a student prototype. It is not a build guide. RF power equipment can cause burns and interference and needs proper shielding and supervision.

## Author

Yinan Gordon Liu
