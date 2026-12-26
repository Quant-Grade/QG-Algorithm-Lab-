# Algorithm Lab

**[Quant-Grade](https://github.com/Quant-Grade) / RaveBear**   ·   Algorithm development and experimentation

A candidate can forecast more accurately and still make worse decisions. I keep both measurements beside the original baseline so a win on one cannot quietly replace the other.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Algorithm-Lab-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Algorithm-Lab-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/algo-training.md)

![Better forecast — Keep baseline](art/first.svg)

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 6 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

Begin with a higher accuracy score and lower utility. In the next case utility rises, but removing one block reverses the result. The final gate requires the gain to survive every single-block omission.

![One strong block — Fragile gain](art/compare.svg)

| Scenario | Expected result |
| --- | --- |
| Better forecast | Keep baseline |
| One strong block | Fragile gain |
| Consistent gain | Further study |
| Mismatched weeks | Need paired data |
| No difference | Keep baseline |
| Thin sample | Need paired data |

This is an illustrative sensitivity check on paired utility scores. The leave-one-out minimum is descriptive and carries no statistical confidence claim.

## Run it with your own inputs

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

For a custom run, copy the following input into `trial.json`, change one value and run `python demo.py --input trial.json`. Keep the same field names and types.

```json
{
  "baseline": {
    "A": 3,
    "B": 4,
    "C": 2
  },
  "candidate": {
    "A": 3,
    "B": 2,
    "C": 3
  },
  "accuracy_delta": 3
}
```

[The tests](test_demo.py) check the expected outcomes in [cases.json](cases.json), repeat each evaluation and verify that the input stayed intact. The offline view contains the original examples and does not read your custom file.

---

**Inside the wider project** · The following design notes cover the source project. Any historical results refer to those earlier builds.

## Keep the experiments that said no

The training collection records what a model predicted, how predictions were evaluated and whether a proposed change improved the decision it was built to support. Those questions can have different answers. A result that failed its original test is often the fastest way to avoid repeating an expensive experiment.

## A concrete comparison

The archived comparison spans 92 UTC days in the fourth quarter of 2025. One hourly starting point gives 2,208 paired observations. The candidate improved part of the quantity forecast. Under the frozen decision rule its utility was −0.364043, compared with −0.362378 for the baseline. On that scale a higher value was preferable.

The paired difference came to −0.001665. All four stand-alone admission checks failed. The preserved conclusion was to abstain. Retaining the starting population, horizon and evaluation rule makes the result interpretable even after a model or feature set has been replaced.

| Component | What to check |
| --- | --- |
| **Measurement** | Freeze the sample and make the candidate and baseline answer the same question. |
| **Inference** | Use the paired difference. The recorded seven-day block interval included zero. |
| **Application** | Carry rejected routes and their reopening conditions forward with the successful ones. |

## How to reopen the question

A new study needs a reason the old comparison might change. Examples include an independently selected sample or new evidence available at the decision time. Give the new study its own definition and leave the old result intact. The original sequential research process was parked when the work shifted toward independent paper-agent construction.
