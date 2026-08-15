# Wildfire PM2.5 Prediction with Machine Learning

A University of Washington ENGR 521 Machine Learning for Engineering course project comparing ML approaches for predicting ground-level PM2.5 concentrations across the contiguous United States, with a focus on wildfire events.

## Approach

We compare three machine learning approaches—Random Forest, XGBoost, and an Artificial Neural Network (ANN)—for predicting daily ground-level PM2.5 concentrations across the contiguous United States. Models are trained using MERRA-2 atmospheric features with NASA HAQAST bias-corrected PM2.5 as the prediction target. Wildfire proximity features derived from the USGS Combined Wildland Fire Dataset are incorporated to evaluate whether explicit fire information improves predictions during high-pollution events. Inspiration for the project came from:

*Wei, S.; Shores, K.; Xu, Y. "A Comparison of Machine Learning-Based Approaches in Estimating Surface PM2.5 Concentrations Focusing on Artificial Neural Networks and High Pollution Events." *Atmosphere* 2025, 16, 48. https://doi.org/10.3390/atmos16010048*

## Technologies

Python · TensorFlow/Keras · scikit-learn · XGBoost · pandas · NumPy · Matplotlib · Cartopy

## Data

| Source | Role | Citation |
|---|---|---|
| MERRA-2 | Atmospheric input features | Gelaro et al. (2017). doi:[10.1175/JCLI-D-16-0758.1](https://doi.org/10.1175/JCLI-D-16-0758.1) |
| NASA HAQAST PM2.5 | Training target | Gupta & Sayeed (2024). doi:[10.5067/OCKK5HCFW5N3](https://doi.org/10.5067/OCKK5HCFW5N3) |
| USGS Wildland Fire | Wildfire feature engineering | Welty & Jeffries (2021). doi:[10.5066/P9ZXGFY3](https://doi.org/10.5066/P9ZXGFY3) |
| EPA AQS | Independent validation | https://aqs.epa.gov |

The MERRA-2 dataset used in this project was obtained from the dataset published by Wei et al. rather than retrieved directly from MERRA-2. NASA HAQAST PM2.5, USGS Combined Wildland Fire, and EPA AQS datasets were retrieved separately and incorporated into the project. The MERRA-2 dataset prepared by Wei et al. is available through Figshare: [10.6084/m9.figshare.27569652.v1](https://doi.org/10.6084/m9.figshare.27569652.v1) 

**Domain:** Contiguous United States  
**Training:** 2012–2018 · **Validation:** 2019 · **Test:** 2020

## Results

All three machine learning approaches improved PM2.5 prediction compared with the
raw MERRA-2 baseline. Model performance was evaluated on a held-out 2020 test set
using RMSE, MAE, and R².

Key findings:
- Random Forest achieved the lowest RMSE and MAE.
- XGBoost achieved the highest R².
- Explicit wildfire features provided little overall improvement in test-set performance.
- Model errors increased during extreme wildfire smoke events, highlighting the
  difficulty of predicting rare, high-PM2.5 conditions.

See the final project report for complete methodology, results, and spatial analyses.
See the [final project report](./PM25_Machine_Learning_Final_Report.pdf) for complete methodology,
results, and spatial analyses.

## Example Prediction

![ANN PM2.5 prediction, ground truth, and residuals](figures/ann_prediction_example.png)

Example ANN prediction compared with NASA HAQAST PM2.5 during a 2020 wildfire smoke event.

## My Contributions

My primary responsibility was development and evaluation of the Artificial Neural
Network (ANN) model. My contributions included:

- Developed and tuned the ANN architecture using TensorFlow/Keras
- Trained and evaluated the final ANN on the full multi-year dataset
- Evaluated model performance using RMSE, MAE, and R²
- Analyzed model residuals and performance during high-PM2.5 wildfire events
- Created spatial prediction, ground-truth, and residual visualizations
- Contributed to feature engineering, methodology, validation, and technical reporting

## Team

Christian Valoria · Ross Morrison · Trevor Wagner  
University of Washington, ENGR 521 Spring 2026