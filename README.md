# naive-bayes-gaussian

Predict a class with Gaussian naive Bayes from supplied class priors and per-feature statistics.

## Python API

```python
from naive_bayes_gaussian import solve
label = solve(stats, values)
```

`stats` maps each class label to `(prior, [(mean, variance), ...])`; `values` contains one observation per feature. The function compares log scores and returns the highest-scoring label. Variances must be positive.

```python
from naive_bayes_gaussian import solve
stats = {"A": (0.8, [(0.0, 1.0)]), "B": (0.2, [(4.0, 1.0)])}
print(solve(stats, [0.2]))  # A
```

Provide priors and statistics from your training data. This function performs prediction only and does not estimate those values.

## Tests

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```
