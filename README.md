# Stock Return Predictability Using Market and Accounting Variables

This repository contains my **Week 2 Research Assignment** on stock return predictability.  
The project examines whether basic market and accounting variables can forecast next-quarter stock returns using linear regression and decile portfolio sorting.

**Author:** Nicky Thakurathi

---

## Objective

The goal of this project is to test whether simple firm-level information can predict future stock returns.

Specifically, I analyze whether the following variables contain useful predictive information:

- Trading Volume (VOL)
- Shares Outstanding (SHROUT)
- Return on Equity (ROE)
- Debt-to-Equity Ratio (DE)

Two models are constructed:

- **Market Model:** VOL, SHROUT  
- **Accounting Model:** ROE, DE

---

## Data

The analysis uses a large firm-level dataset covering U.S. stocks from 2000 to 2024.

The processed datasets are stored locally in:


Due to data licensing restrictions (CRSP/Compustat), raw datasets are not included in this repository.

### Key Variables

| Variable | Description |
|----------|-------------|
| permno   | Firm identifier |
| qdate    | Quarter end date |
| VOL      | Trading volume |
| SHROUT   | Shares outstanding |
| ROE      | Return on equity |
| DE       | Debt-to-equity ratio |
| ret_q_next | Next-quarter return (dependent variable) |

---

## Methodology

### 1. Regression Models

For each quarter, linear regressions are estimated to predict next-quarter returns:

- Market Model: VOL, SHROUT  
- Accounting Model: ROE, DE  

An out-of-sample train/test split is used:

- Training period: 2000–2016  
- Test period: 2017–2024  

Model performance is evaluated using:

- R²
- Mean Squared Error (MSE)

---

### 2. Decile Portfolio Sorting

Stocks are ranked each quarter based on predicted returns.

They are sorted into 10 portfolios (deciles):

- Decile 0: Lowest predicted returns  
- Decile 9: Highest predicted returns  

A long–short portfolio is formed:

- Long: Top decile  
- Short: Bottom decile  

This tests whether the models can identify relative winners and losers.

---

## Results

### Regression Performance

#### Market Model

- R² = –0.0098  
- MSE = 0.0243  
- Coefficients on VOL and SHROUT were close to zero  

#### Accounting Model

- R² = –0.0102  
- MSE = 0.0243  
- Coefficients on ROE and DE were very small and negative  

Both models produced negative R² values, indicating worse performance than predicting the mean return.

---

### Decile Portfolio Performance

#### Market Model

- Bottom decile: –1.47% per quarter  
- Top decile: –0.20% per quarter  
- Long–short spread: +1.27% per quarter  

#### Accounting Model

- Bottom decile: –0.56% per quarter  
- Top decile: –2.13% per quarter  
- Long–short spread: Negative  

The market model produced weak positive economic performance, while the accounting model failed to rank stocks correctly.

---

## Why Sorting Can Perform Better Than Regression

Regression attempts to predict exact return values, which are extremely noisy.

Decile sorting focuses on relative ranking rather than precise forecasts.

This allows weak predictive signals to appear in portfolio performance even when regression R² is low.

Key reasons include:

- Stock returns contain substantial random noise  
- Ranking filters out part of this noise  
- Investors care more about relative performance than exact forecasts  

---

## Economic Significance

Although the market-based strategy produced a positive spread of approximately 1.27% per quarter, the return is modest.

After transaction costs and trading frictions, economic profitability would likely be small.

The accounting-based strategy shows no meaningful economic value.

Overall, the practical impact of these signals is limited.

---

## Interpretation

The results suggest that:

- Simple variables have little power to predict return levels  
- Linear models with few predictors are insufficient  
- Market variables contain weak ranking information  
- Financial ratios provide limited short-term signals  
- Classification-based methods can reveal weak patterns  

These findings are consistent with existing finance literature.

---

## Conclusion

This study evaluates whether basic market and accounting variables can predict future stock returns.

Both regression models produced negative R² values, indicating no meaningful forecasting power for return levels.

However, decile sorting revealed a small positive signal for market variables, suggesting weak information about relative performance.

Overall, simple linear models with limited inputs are insufficient for generating strong statistical or economic predictability.

---


