# Statistical Modeling and Decision Support

**Domain:** Applied statistics, Python, data analysis  
**Tools:** pandas, statsmodels, Bambi and ArviZ  
**Context:** University of Oulu coursework, 2026

## Scope

I explored statistical modeling for decision-making, including multiple linear regression, Bayesian regression and interaction effects. The examples below describe the analytical findings, rather than distributing course datasets or full assessment solutions.

### Production cost modeling

An ordinary least-squares model examined the relationship between monthly production quantities and costs. The reported model explained 84.6% of variation (R² = 0.846; F = 138.7, p < 0.001). Residual checks included Jarque–Bera and Durbin–Watson statistics; predictor scaling and the large condition number warranted attention.

I also compared estimates with a Bayesian model incorporating prior knowledge about production costs. The two approaches illustrated how uncertainty and prior assumptions can affect recommendations. The analysis supported revisiting some variable-cost assumptions, rather than treating point estimates as exact ERP values.

### Game review analysis

An interaction model explored whether the relationship between strategy game tags and positive-review log-odds varied with multiplayer scores. The estimated interaction was positive (1.415), but its p-value (0.070) did not support a definitive conclusion at the 5% threshold.

## Takeaways

- Model fit is not the same as a causal or operational guarantee.
- Confidence and credible intervals are important when making decisions.
- An interaction coefficient should be interpreted with its uncertainty.
- Data quality, scale and model assumptions matter.

The original coursework datasets and full assessment solutions are not included. This is a retrospective portfolio case study; the results are reported from the completed coursework, not independently rerun here.
