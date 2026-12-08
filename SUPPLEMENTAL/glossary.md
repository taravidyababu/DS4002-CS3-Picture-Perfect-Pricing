# Glossary

**Baseline model.** The simplest reasonable model you compare everything else to. Here: price explained by listing details only, no photos.

**Coefficient (β).** How much the model's prediction changes when one predictor goes up by one unit, holding the others fixed.

**Log price.** The natural log of price. Prices are skewed (a few very expensive listings), and logs pull them in. Bonus: coefficients become approximate percent changes, since 100 × (e^β − 1) % is the change in price per one-unit increase.

**OLS (ordinary least squares).** Standard linear regression: picks the coefficients that make the squared prediction errors as small as possible.

**HC3 robust standard errors.** A safer way to compute p-values and confidence intervals when the spread of errors differs across listings (expensive listings vary more). Same coefficients, more honest uncertainty.

**R².** The share of the variation in the outcome that the model explains, from 0 (nothing) to 1 (everything).

**ΔR² ("delta R-squared").** How much R² goes up when you add predictors. Here: R²(photo model) − R²(baseline).

**Training set / test set.** You fit the model on the training listings and evaluate it on test listings it has never seen. Adding predictors always raises R² on the training set, so only the test set shows whether they really help.

**Standardized score (z-score).** A score rescaled to have mean 0 and standard deviation 1: z = (score − mean) / SD. "+1" means one standard deviation above average, which makes the three photo scores comparable.

**p-value.** Roughly, how surprising your result would be if the true effect were zero. Small (below 0.05) means the effect is probably real. It does **not** tell you whether the effect is large.

**Interaction (e.g., `private_room:bedrooms`).** Lets the effect of one predictor depend on another, for example letting bedrooms matter differently for private rooms than for entire homes.

**Dummy variable.** A 0/1 column for a category, such as `brooklyn` = 1 for Brooklyn listings. One category (Manhattan) is left out as the baseline that the others are compared to.

**Bootstrap.** Resampling your data with replacement many times and recomputing a statistic each time, to see how much it would vary. The middle 95% of those values is a 95% confidence interval.

**Association vs. causation.** This data can show that better photos *go with* higher prices, not that better photos *cause* them. Pricier listings might simply hire better photographers.
