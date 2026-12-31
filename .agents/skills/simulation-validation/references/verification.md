# Simulation Validation in practice

## A three-resolution study

Suppose a scalar response at 2 s is 1.120, 1.060 and 1.030 m for steps `h`, `h/2` and `h/4`. With the same method, smooth regime, settled other errors and consistent monotone refinement, the ratio of successive differences is 2. The observed order estimate `log2(|(coarse - medium)/(medium - fine)|)` is 1. Under a leading power error model, the extrapolated value is `fine + (fine - medium)/(2^p - 1)`, here 1.000 m.

Check another refinement and independent evidence before relying on extrapolation. Equal printed values can mean rounding. Sign changes, a nearly zero denominator, contact mode switches or a changing limiter can invalidate this interpretation. Report raw differences and event timing instead. A render-rate sweep with the solver step unchanged tests coupling to presentation.

## Independent physical comparison

Fit a force curve at one load range. Hold back independently measured cycles and test a different speed inside the intended domain. A shuffled subset of neighboring samples from the same fitted cycle can share noise and bias. Report which data influenced model choice, calibration and subsequent retuning.

For a signed error `prediction - measurement`, group by load and direction. Equal and opposite errors can cancel in the mean. Inspect maxima, residual trends, phase and experimental repeatability. Document uncertainty and correlations before combining bounds. If the required validation set was used for fitting, state that fresh independent observations are needed.

## Further reading

- [NASA-STD-7009B](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf) describes model credibility and intended use.
- [NASA Glenn verification assessment](https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html) describes verification studies.
