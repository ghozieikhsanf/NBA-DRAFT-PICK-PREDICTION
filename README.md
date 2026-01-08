# Judul Project
` Model Prediksi potensial Draft Pick for NBA  `

## Repository Outline
`
1. README.md - Penjelasan gambaran umum project
2. P1M2_Ghozie_Ikhsan_Fairuz.ipynb - Notebook yang berisi pengolahan data dengan python
3. P1M2_Ghozie_Ikhsan_Fairuz_inf.ipynb - Notebook yang berisi data inference predik draft pick pemain baru
4. folder deployment - folder yang berisi source untuk deployment pada huggingface
`

## Problem Background
`Banyak anak-anak muda atau atlet-atlet muda yang memiliki mimpi dan tujuan untuk bermain di NBA, karena NBA merupakan industri yang menjanjikan bagi atlet-atlet muda`

## Project Output
`Projek ini memiliki output berupa web untuk draft pick potensial prediction pemain.`

## Data
`Data yang dipakai merupakan data statistik NBA player dari season 2014-15 sampai 2024-25 yang berasal dari nba.com. Data berisi 21 kolom dengan 5878 row data pemain.`

## Method
`Projek ini menggunakan model machine learning regresi, dengan best parameter XGBoost`

## Stacks
```
pandas  pd
matplotlib.pyplot  plt
numpy  np
scipy.stats kendalltau
pickle


sklearn.model_selection import train_test_split
sklearn.impute import SimpleImputer
feature_engine.outliers import Winsorizer
sklearn.preprocessing import  OneHotEncoder, MinMaxScaler
sklearn.compose import ColumnTransformer
sklearn.pipeline import make_pipeline
sklearn.tree import DecisionTreeRegressor
sklearn.ensemble import RandomForestRegressor
xgboost import XGBRegressor
sklearn.neighbors import KNeighborsRegressor
sklearn.svm import SVR
sklearn.metrics import mean_squared_error, r2_score
sklearn.model_selection import KFold, cross_val_score
sklearn.model_selection import RandomizedSearchCV
```

## Reference
```
deployment (source:https://huggingface.co/spaces/ghozieikhsanf/Deploy_nba_draft_picks)
dataset (source:https://drive.google.com/file/d/1GYlEOcKzgSjzkJbTGqA6MUCO45vCGWr8/view?usp=sharing)
model xgb (source:https://drive.google.com/file/d/1wXYmNL3_3gjzX7IRFNiDeEXyspkUgZa0/view?usp=sharing)
```
---

**Referensi tambahan:**
- [Basic Writing and Syntax on Markdown](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
- [Contoh readme](https://github.com/fahmimnalfrzki/Swift-XRT-Automation)
- [Another example](https://github.com/sanggusti/final_bangkit) (**Must read**)
- [Additional reference](https://www.freecodecamp.org/news/how-to-write-a-good-readme-file/)