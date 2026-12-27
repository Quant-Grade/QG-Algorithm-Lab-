# Algorithm Lab

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Model evaluation

I keep the results that made me abandon an idea. Algorithm Lab compares candidates against a fixed alternative and records whether a change actually improved the decision that motivated the work.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Algorithm-Lab-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Algorithm-Lab-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/algo-training.md)

## A better forecast can lose the experiment

A smaller forecast error can leave the selected action unchanged or make its consequences worse. Evaluating the two systems on different hours would add another possible explanation.

![Matched data → Predictions → Utility → Decision. Error decreased. Utility fell. Keep the baseline.](docs/decision.svg)

**Archived comparisons · executable sensitivity study.** The design notes describe the wider project. The public exercise isolates one behavior with sample data. Operational inputs and the wider implementation stay private.

The training collection records what a model predicted, how predictions were evaluated and whether a proposed change improved the decision it was built to support. Those questions can have different answers. A result that failed its original test is often the fastest way to avoid repeating an expensive experiment.

## A concrete comparison

The archived comparison spans 92 UTC days in the fourth quarter of 2025. One hourly starting point gives 2,208 paired observations. The candidate improved part of the quantity forecast. Under the frozen decision rule its utility was −0.364043, compared with −0.362378 for the baseline. On that scale a higher value was preferable.

The paired difference came to −0.001665. All four stand-alone admission checks failed. The preserved conclusion was to abstain. Retaining the starting population, horizon and evaluation rule makes the result interpretable even after a model or feature set has been replaced.

<details>
<summary>Inspect the responsibilities</summary>

- **Measurement** · Freeze the sample and make the candidate and baseline answer the same question.
- **Inference** · Use the paired difference. The recorded seven-day block interval included zero.
- **Application** · Carry rejected routes and their reopening conditions forward with the successful ones.

</details>

## How to reopen the question

A new study needs a reason the old comparison might change. Examples include an independently selected sample or new evidence available at the decision time. Give the new study its own definition and leave the old result intact. The original sequential research process was parked when the work shifted toward independent paper-agent construction.

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 6 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

![Better forecast — Keep baseline](art/first.svg)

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

**Look closer.** Leave out the strongest block of the synthetic sample. Check whether the improvement survives. This sensitivity exercise uses different observations and a different test from the archived study.

### Run locally

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

<details>
<summary>Change the input and check the result</summary>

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

</details>

---

Paper 100 moves the evaluation question inside a simulation, where the availability of an outcome controls when a model can change.

**Continue to [Paper 100](https://github.com/Quant-Grade/QG-Paper-100)** · [All studies](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [RaveBear](https://github.com/Quant-Grade)
