# Crop Recommendation System

**Domain:** Agriculture

## Problem Statement
Recommend suitable crops based on soil nutrients and environmental measurements.

## Objectives
- Analyse N, P, K, pH and climate variables
- Compare classification models
- Build a demo that recommends crops from input values

## Dataset
[Crop Recommendation Dataset (Kaggle)](https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset): 2,200 rows, 7 features, 22 crops

## Tech Stack
Python, pandas, scikit-learn, matplotlib, seaborn, Streamlit, joblib

## Architecture and Workflow
Dataset → EDA → Train/test split (80/20, stratified) → Model comparison → Random Forest → Streamlit app

## Installation and Usage
```
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Evaluation
Accuracy, macro F1-score, 5-fold cross-validation and confusion matrix.

| Model | Accuracy | F1 |
|---|---|---|
| Logistic Regression | 97.27% | 97.25% |
| Decision Tree | 97.95% | 97.94% |
| Random Forest | 99.55% | 99.55% |

Random Forest cross-validation accuracy: 99.32% (±0.43)

## Screenshots
![App](results/app-demo.png)
![Confusion Matrix](results/confusion_matrix%20(1).png)
![Feature Importance](results/feature_importance.png)

## Limitations
The dataset is unusually clean and may not reflect real farms. For educational use only.

## Future Improvements
Test on real field data and add live weather input.

## References and Acknowledgements
- Dataset by Atharva Ingle on Kaggle
- scikit-learn and Streamlit documentation
