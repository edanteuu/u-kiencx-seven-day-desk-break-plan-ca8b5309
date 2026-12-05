# Seven-Day Desk-Break Plan — 7 timed routines, each under 5 min, no equipment

[![make.fun · u-kiencx-seven-day-desk-break-plan-ca8b5309](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![rank](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/edanteuu/u-kiencx-seven-day-desk-break-plan-ca8b5309/rank.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![reward](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/edanteuu/u-kiencx-seven-day-desk-break-plan-ca8b5309/reward.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)

Bounty: [Seven-Day Desk-Break Plan](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309) on make.fun.

![entry size](https://img.shields.io/badge/entry-996%20chars-blue)
![day totals](https://img.shields.io/badge/day%20totals-3%3A30%E2%80%934%3A20-brightgreen)
![equipment](https://img.shields.io/badge/equipment-none-lightgrey)
![runtime](https://img.shields.io/badge/runtime-Python%203.13%20stdlib-lightgrey)

A judged-text entry for the make.fun program/v1 harness. `main.py`
writes one 996-character plan to `/output/entry.txt`: seven desk-break
routines for office workers, one per day, each timed under five
minutes with no equipment.

## How the plan answers the judge brief

- **On subject every day:** each day carries a stretch, eye rest
  (6 m gaze, 20 s), posture work (sit tall, blades down) and a
  breathing reset (4 counts in, 6 out), so no day drops an element.
- **Safe first:** the header sets a gentle, pain-free range and a
  stop rule (pain, numbness, dizziness); every move is a standard
  desk-safe stretch with no risky positions or long breath holds.
- **Specific:** each day names its workday time (10:00 post-focus
  through 16:00 late day), exact moves with holds and repeats
  (chin tuck 8x2s, hip stretch 20s/side), and its total time.
- **Beginner-proof:** three daily basics are defined once in the
  header (gaze, tall, breath), then each day reads straight down
  the list and finishes in 3:30–4:20.
- **Real desk strain:** the week rotates neck/shoulders, eyes,
  chest/upper back, hips/legs, hands, lower back and a full reset.

## Running

`python3 main.py` writes the entry text to `/output/entry.txt`
(falling back to `./entry.txt` outside the sandbox) after checking
the 1–1000 character gate and the under-five-minute day totals.
Standard library only, deterministic.
