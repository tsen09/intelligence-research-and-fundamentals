# Inference latency under load

How much can a single latency spike change a forecast used for capacity planning?

Five synthetic observations span 10 to 50 requests per second. Baseline latency increases from 60 to 100 ms in 10 ms increments. Each intervention adds 50 ms to one observation. All three fits use ordinary least squares with an intercept.

## Reproduction

Run from the repository root using the standard library.

```bash
python machine_learning/regression/inference_latency/code/least_squares.py
```

## Interpretation

The [forecast at 60 requests per second](results/comparison.csv) rises from 110 ms to 120 ms when the spike occurs at the mean load and to 150 ms when it occurs at the highest load. At the mean input the observation contributes zero to the centered cross-product in the slope estimate. The high-load point has greater leverage and changes both slope and intercept.

The forecast extrapolates beyond the observed range. These synthetic data illustrate sensitivity to leverage. A capacity decision would require repeated measurements at the target load to distinguish a transient spike from sustained saturation.
