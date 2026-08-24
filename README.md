# Predicting Cross-National Life Expectancy from Socioeconomic and Health-System Indicators

> Comparing Linear Regression, Decision Tree, Random Forest, and XGBoost to predict
> life expectancy from WHO health/economic indicators, with SHAP interpretability.

## Table of Contents
- [Project Description](#project-description)
- [Prerequisites](#prerequisites)
- [Installation & Setup](#installation--setup)
- [Project Structure](#project-structure)
- [Usage](#usage)
- [Data Sources](#data-sources)
- [Results](#results)
- [Authors](#authors)
- [License](#license)

## Project Description
This project evaluates how well socioeconomic and health-system indicators (adult
mortality, HIV/AIDS prevalence, schooling, GDP, immunization coverage, and others)
predict national life expectancy across 147 countries (2000-2015). Four models are
compared - Linear Regression, Decision Tree, Random Forest, and XGBoost - under a
country-grouped (leakage-safe) train/test split, with SHAP used to interpret the
best-performing model.

## Prerequisites
- [Anaconda](https://www.anaconda.com/) (conda 23+)
- Python 3.11
- Git 2.40+

## Installation & Setup
### 1. Clone the repository
```bash
git clone https://github.com/MawadaTawfik/life-expectancy-ml-prediction.git
cd life-expectancy-ml-prediction
```

### 2. Create and activate the environment
```bash
conda env create -f environment.yml
conda activate Life_Expect
```
Or via pip:
```bash
pip install -r requirements.txt
```

### 3. Download the data
See [Data Sources](#data-sources) below - the raw CSV is not committed to this repo.
Place it at `data/raw/life_expectancy_raw.csv`.

### 4. Launch Jupyter
```bash
jupyter lab
```
Run the notebooks in `notebooks/` in order (01 through 04).

## Project Structure

├── data/
│ ├── raw/ # Original Kaggle CSV (not committed - see Data Sources)
│ ├── processed/ # Cleaned data (not committed - regenerate via notebook 01)
│ └── external/ # Not used in this project
├── notebooks/
│ ├── 01_load_clean.ipynb # Load, inspect, clean missing data
│ ├── 02_eda.ipynb # Exploratory analysis and figures
│ ├── 03_modeling.ipynb # Train/test split, model training and evaluation
│ └── 04_shap_interpretability.ipynb # SHAP analysis on best model
├── src/
│ ├── init.py
│ └── data_loader.py # Load/clean functions shared across notebooks
├── outputs/
│ ├── figures/ # Saved charts (correlation heatmap, SHAP plots, etc.)
│ └── model_results.csv # Model comparison table
├── tests/
├── environment.yml
├── requirements.txt
├── .gitignore
└── README.md


## Usage
Run notebooks in order (01 -> 04). Each notebook saves its outputs to `outputs/`.
Notebooks 02-04 depend on the cleaned dataset produced by notebook 01.

## Data Sources
**WHO Life Expectancy (2000-2015) dataset**
Rajarshi, K., Russell, D., & Wang, D. (2019). *Life Expectancy (WHO)*. Kaggle.
https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who
Originally compiled from WHO Global Health Observatory (GHO) and the UN data repository.

Download the CSV from the link above and place it at `data/raw/life_expectancy_raw.csv`
before running `notebooks/01_load_clean.ipynb`. The dataset itself is not committed to
this repository (see `.gitignore`).

## Results
Four models were evaluated on a held-out, country-grouped test set (37 countries,
592 observations) to prevent data leakage across years from the same country:

| Model              | R²    | RMSE  | MAE   |
|---------------------|-------|-------|-------|
| XGBoost             | 0.927 | 2.716 | 1.997 |
| Random Forest        | 0.926 | 2.732 | 1.935 |
| Decision Tree        | 0.869 | 3.632 | 2.574 |
| Linear Regression    | 0.850 | 3.899 | 2.999 |

XGBoost and Random Forest performed best. SHAP analysis identified HIV/AIDS
prevalence, schooling, and adult mortality as the three strongest predictors of
life expectancy, consistent with prior literature on this dataset (Bautista et al.,
2025; Deshpande & Uttarkar, 2023).

## Authors
- Mawada Tawfik - MSc AI & Data Science, Emirates Aviation University

## License
This project is released under the MIT License.