-> NSW Rental Price Predictor

A machine learning project that analyses NSW rental bond lodgement data from 2023 to 2025 and predicts weekly rental prices using a CatBoost regression model. The project includes data preprocessing, exploratory data analysis, model training, and an interactive Streamlit web application for real-time rent prediction.

---

-> Features

- Cleans and combines NSW rental bond datasets (2023–2025)
- Performs exploratory data analysis (EDA) on rental trends
- Trains and compares machine learning models
- Uses CatBoost Regression for rent prediction
- Provides an interactive Streamlit web application
- Predicts weekly rent based on postcode, dwelling type, bedrooms, month, and year

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- CatBoost
- Streamlit
- Jupyter Notebook

---

-> Project Structure


├── app.py
├── data/
│   ├── nswRental.ipynb
│   ├── RentalBond_Lodgements_Year_2023.xlsx
│   ├── rental-bond-lodgements-year-2024.xlsx
│   └── rentalbond_lodgements_year_2025.xlsx
├── models/
│   └── nsw_rental_catboost_model.cbm
├── requirements.txt
├── .gitignore
└── README.md


-> Installation

Clone the repository:

git clone https://github.com/sejan079/nsw-rental-price-predictor.git
cd nsw-rental-price-predictor


Install the required libraries:


pip install -r requirements.txt


Run the application:


streamlit run app.py




-> Dataset

The project uses publicly available NSW Rental Bond Lodgement datasets from 2023, 2024, and 2025. These datasets are used for preprocessing, feature engineering, model training, and evaluation.

-> Machine Learning Model

- Algorithm: CatBoost Regressor
- Training Data: NSW Rental Bond Lodgement data (2023–2024)
- Testing Data: NSW Rental Bond Lodgement data (2025)

The model predicts the estimated weekly rent based on several property characteristics.




-> Disclaimer

Predictions are statistical estimates generated from historical rental bond data. They should not be considered professional property valuations or financial advice.

