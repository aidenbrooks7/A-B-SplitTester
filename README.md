# A/B Split Tester

A tiny CLI to design and simulate A/B tests on event data.

## Usage

Run a quick simulation:

```
python cli.py --a 0.10 --b 0.12 -n 5000 --seed 7
```

Output shows CTR for both arms and a simple z-score for the difference in proportions.

This is a learning/solo tool; it doesn’t try to be statistically perfect.
Install as a script after building:

```
pip install -e .
ab-sim --a 0.08 --b 0.09 -n 10000 --seed 13
```
