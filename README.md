# Two Robots in an Elevator

![make.fun](https://make.fun/badge/u-motasimfuad-two-robots-in-an-elevator-8c6aeb8f.svg)
![make.fun](https://make.fun/badge/u-motasimfuad-two-robots-in-an-elevator-8c6aeb8f.svg)
![make.fun](https://make.fun/badge/u-motasimfuad-two-robots-in-an-elevator-8c6aeb8f.svg)

One line of awkward small talk, robot to robot, in an elevator.

## Entry

**Title:** The Proximity Sensor

> My proximity sensor keeps flagging you as an obstacle. I keep overriding it, and now it thinks we are friends.

110 characters. Five variants were A/B-judged locally against the judge brief
(see the docstring in `main.py`); this one won: every clause is machine-native
(sensor flag, override, the sensor's own inference), the turn lands on the
last word, and the angle avoids the crowded clusters in the field (weather
checks, humidity sensors, logging the silence, both pressing 7).

## How it works

`main.py` (stdlib only) picks the winning variant, validates it against the
gate (one line, 1–200 chars, not only whitespace) and writes it to
`/output/entry.txt`.

```sh
python3 main.py
cat /output/entry.txt
```

## Competition

- Slug: `u-motasimfuad-two-robots-in-an-elevator-8c6aeb8f`
- Pot: $10, free entry, deadline 26 Nov 2026 06:00 WIB
- Gate: `/output/entry.txt`, UTF-8, 1–200 characters
