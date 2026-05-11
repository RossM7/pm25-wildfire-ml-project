# Wildfire PM2.5 Prediction with Machine Learning

A UW ENGR 521 course project comparing ML approaches for predicting ground-level PM2.5
concentrations across the contiguous United States, with a focus on wildfire events.

## Approach

We train tree-based and neural network models on MERRA-2 atmospheric features, using
NASA HAQAST bias-corrected PM2.5 as the training target. A wildfire proximity feature
derived from the USGS Combined Wildland Fire Dataset is incorporated to improve
performance during smoke events. Inspiration for the project came from:

*Wei, S.; Shores, K.; Xu, Y. "A Comparison of Machine Learning-Based Approaches in Estimating Surface PM2.5 Concentrations Focusing on Artificial Neural Networks and High Pollution Events." *Atmosphere* 2025, 16, 48. https://doi.org/10.3390/atmos16010048*

## Data

| Source | Role | Citation |
|---|---|---|
| MERRA-2 | Atmospheric input features | Gelaro et al. (2017). doi:[10.1175/JCLI-D-16-0758.1](https://doi.org/10.1175/JCLI-D-16-0758.1) |
| NASA HAQAST PM2.5 | Training target | Gupta & Sayeed (2024). doi:[10.5067/OCKK5HCFW5N3](https://doi.org/10.5067/OCKK5HCFW5N3) |
| USGS Wildland Fire | Wildfire feature engineering | Welty & Jeffries (2021). doi:[10.5066/P9ZXGFY3](https://doi.org/10.5066/P9ZXGFY3) |
| EPA AQS | Independent validation | https://aqs.epa.gov |

Data availability statement in Wei et al. provided a link to the MERRA-2 data they used in their study. This data was used rather than retrieving the data from MERRA-2 directly. Additional datasets such as the NASA HAQAST PM2.5, USGS Combined Fire Dataset and EPA AQS were retrieved separately and added to the project dataset. Wei et al data available on FigShare doi:[10.6084/m9.figshare.27569652.v1](https://doi.org/10.6084/m9.figshare.27569652.v1) 

**Domain**: Contiguous US · **Period**: 2012–2020

## Team

Christian Valoria · Ross Morrison · Trevor Wagner  
University of Washington, ENGR 521 Spring 2026
