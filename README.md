# 🚗 Car Price Prediction using Random Forest 🤖  
![Python](https://img.shields.io/badge/Python-3.6+-blue?logo=python) ![pandas](https://img.shields.io/badge/pandas-Data%20Analysis-blue?logo=pandas) ![scikit-learn](https://img.shields.io/badge/scikit--learn-Random%20Forest%20%7C%20Regression-orange?logo=scikit-learn) ![License](https://img.shields.io/badge/License-MIT-yellow) ![Status](https://img.shields.io/badge/Status-Active-brightgreen)

<p align="center">
  <img src="https://cdn-icons-png.flaticon.com/512/3097/3097180.png" alt="Car Price Prediction Logo" width="140"/>
</p>

🚀 This project builds a **Random Forest Regressor** to predict car prices based on features such as make, model, year, and mileage. It demonstrates the complete machine learning pipeline: data preprocessing (one‑hot encoding), train‑test split, model training, and evaluation using MAE, MSE, and R². The example dataset contains 8 cars, making it easy to understand the workflow.

---

## ✨ Key Features  
📊 **Sample Dataset** – Simple car data with make, model, year, mileage, and price  
🔧 **One‑Hot Encoding** – Converts categorical features into numerical format  
🌲 **Random Forest Regressor** – Ensemble method for regression tasks  
📈 **Model Evaluation** – Mean Absolute Error, Mean Squared Error, and R‑squared  
📉 **Educational Code** – Well‑commented, perfect for learning regression with categorical data  

---

## 🧠 Tech Stack  
- **Language:** Python 🐍  
- **Libraries:** pandas, scikit‑learn, numpy  
- **Model:** RandomForestRegressor  
- **Evaluation:** MAE, MSE, R²  

---

## 📦 Installation  

```bash
git clone https://github.com/SayabArshad/Car-Price-Prediction-RandomForest.git
cd Car-Price-Prediction-RandomForest
pip install pandas scikit-learn numpy
```
---

## ▶️ Usage

Run the main script:

```bash
python "Predict Car Prices using Random Forest.py"
```

The script will:

Load the sample dataset.

Apply one‑hot encoding to make and model.

Split the data (80% train, 20% test).

Train a Random Forest Regressor.

Print evaluation metrics on the test set.

---

## 📁 Project Structure

```
Car-Price-Prediction-RandomForest/
│-- Predict Car Prices using Random Forest.py   
│-- README.md                                    
│-- assets/                                     
│    ├── code.JPG
│    └── output.JPG
```
---

## 🖼️ Interface Previews

| 📝 Code Snippet | 📊 Console Output |
|:---------------:|:-----------------:|
| ![Code Snippet](assets/code.JPG) | ![Output](assets/output.JPG) |

---

## 💡 About the Project

Predicting used car prices is a common regression problem in machine learning. This project illustrates a basic workflow using a small dataset. Categorical features (make, model) are transformed via one‑hot encoding so that the Random Forest can process them. The model is trained on 80% of the data and evaluated on the remaining 20%. The evaluation metrics (MAE, MSE, R²) provide insight into prediction accuracy. Although the dataset is tiny (only 8 samples), the code is easily adaptable to larger, real‑world datasets.

---

## 🧑‍💻 Author

**Developed by:** [Sayab Arshad Soduzai](https://github.com/SayabArshad) 👨‍💻

📅 **Version:** 1.0.0

📜 **License:** MIT License

---

## ⭐ Contributions

Contributions are welcome! Fork the repository, open issues, or submit pull requests to enhance functionality (e.g., adding more features, hyperparameter tuning, or using a real‑world dataset).
If you find this project helpful, please ⭐ star the repository to show your support.

---

## 📧 Contact

For queries, collaborations, or feedback, reach out at **[sayabarshad789@gmail.com](mailto:sayabarshad789@gmail.com)**

---

🚗 Predicting car prices, one feature at a time.

---
