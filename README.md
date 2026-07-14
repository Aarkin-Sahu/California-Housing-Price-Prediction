#  California Housing Price Prediction

A beginner Machine Learning project built using **Python**, **Pandas**, and **Scikit-Learn** to predict California housing prices using **Linear Regression**.

This project follows the complete machine learning workflow, from data preprocessing to model training.

---

##  Dataset

- **Dataset:** California Housing Dataset
- **Target Variable:** `median_house_value`

The dataset contains information such as:

- Longitude
- Latitude
- Housing Median Age
- Total Rooms
- Total Bedrooms
- Population
- Households
- Median Income
- Ocean Proximity

---

##  Project Workflow

### 1. Data Loading
- Loaded the dataset using Pandas.

### 2. Train-Test Split
- Split the dataset into training and testing sets using `train_test_split()`.

### 3. Feature Engineering
Created additional features:

- Total Rooms per Household
- Total Bedrooms per Total Rooms
- Population per Household

### 4. Data Cleaning
- Filled missing numerical values using `SimpleImputer` with the **median** strategy.

### 5. Categorical Encoding
- Encoded the `ocean_proximity` feature using `OneHotEncoder`.

### 6. Feature Scaling
- Standardized numerical features using `StandardScaler`.

### 7. Model Training
- Trained a **Linear Regression** model using Scikit-Learn.

---

##  Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-Learn

---

##  Project Structure

```
California-Housing-Price-Prediction/
│
├── housing.py
├── housing.csv
└── README.md
