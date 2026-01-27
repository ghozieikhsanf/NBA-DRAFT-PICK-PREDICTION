# Model Prediksi Potensial Draft Pick for NBA

## 📌 Project Overview
Project ini bertujuan untuk membangun **model prediksi pemain NBA yang berpotensi menjadi draft pick** berdasarkan data statistik pemain NBA dari musim 2014–15 hingga 2024–25.  
Model ini diharapkan dapat membantu atlet muda, pelatih, atau analis basket dalam menilai potensi pemain berdasarkan performa statistiknya.

Output akhir dari project ini adalah **aplikasi web** yang mampu memprediksi potensi draft pick pemain baru.

---

## 📂 Repository Structure
```
.
├── README.md                                # Dokumentasi project
├── P1M2_Ghozie_Ikhsan_Fairuz.ipynb           # Notebook pengolahan data & training model
├── P1M2_Ghozie_Ikhsan_Fairuz_inf.ipynb       # Notebook inference untuk pemain baru
└── deployment/                              # Source code deployment (HuggingFace)
```

---

## 🧠 Problem Background
Banyak atlet muda memiliki mimpi untuk bermain di NBA, yang merupakan salah satu industri olahraga paling kompetitif dan menjanjikan di dunia.  
Namun, menilai potensi seorang pemain untuk menjadi **NBA Draft Pick** bukanlah hal yang mudah dan sering kali bersifat subjektif.

Oleh karena itu, diperlukan pendekatan berbasis **machine learning** untuk membantu memprediksi potensi draft pick pemain secara lebih objektif berdasarkan data statistik.

---

## 🎯 Project Output
- Model machine learning untuk prediksi draft pick potensial
- Aplikasi web interaktif berbasis model yang telah dilatih
- Deployment model menggunakan **HuggingFace Spaces**

---

## 📊 Data Description
- **Sumber Data**: nba.com  
- **Rentang Musim**: 2014–15 hingga 2024–25  
- **Jumlah Data**:  
  - 5.878 baris data pemain  
  - 21 kolom fitur statistik  

Data mencakup berbagai statistik performa pemain NBA yang digunakan sebagai fitur dalam pemodelan.

---

## ⚙️ Methodology
Project ini menggunakan pendekatan **Machine Learning Regression**, dengan beberapa model yang diuji.  
Model terbaik diperoleh menggunakan **XGBoost Regressor** dengan parameter terbaik hasil tuning.

Tahapan utama:
1. Data Cleaning & Preprocessing
2. Handling Missing Values
3. Outlier Treatment (Winsorization)
4. Feature Encoding & Scaling
5. Model Training & Evaluation
6. Hyperparameter Tuning
7. Model Inference & Deployment

---

## 🧪 Machine Learning Models
Model yang digunakan dan dibandingkan:
- Decision Tree Regressor
- Random Forest Regressor
- K-Nearest Neighbors Regressor
- Support Vector Regressor (SVR)
- **XGBoost Regressor (Best Model)**

---

## 🛠️ Tech Stack
### Libraries
- pandas
- numpy
- matplotlib
- scipy (kendalltau)
- pickle

### Machine Learning
- scikit-learn
  - train_test_split
  - SimpleImputer
  - OneHotEncoder
  - MinMaxScaler
  - ColumnTransformer
  - Pipeline
  - KFold, cross_val_score
  - RandomizedSearchCV
  - Metrics (MSE, R²)
- feature-engine (Winsorizer)
- xgboost (XGBRegressor)

---

## 🚀 Deployment
Model dideploy menggunakan **HuggingFace Spaces** sehingga dapat diakses melalui web.

---

## 🔗 References
- Deployment:  
  https://huggingface.co/spaces/ghozieikhsanf/Deploy_nba_draft_picks
- Dataset:  
  https://drive.google.com/file/d/1GYlEOcKzgSjzkJbTGqA6MUCO45vCGWr8/view?usp=sharing
- Model XGBoost:  
  https://drive.google.com/file/d/1wXYmNL3_3gjzX7IRFNiDeEXyspkUgZa0/view?usp=sharing

### Additional References
- Basic Writing and Syntax on Markdown  
- Contoh README Project  
- Another README Example (Must Read)

---

## 👤 Author
**Ghozie Ikhsan Fairuz**
