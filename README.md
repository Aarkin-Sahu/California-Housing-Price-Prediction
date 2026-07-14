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

Key Insights from Exploratory Data Analysis

Before training the model, the dataset was explored using Matplotlib and correlation analysis.

### 🌍 Geographic Distribution

- Most housing districts are concentrated along the California coastline.
- High population density is observed around major metropolitan areas such as:
  - Los Angeles
  - San Francisco Bay Area
  - San Diego
- Inland regions are comparatively sparse.

### 💰 Housing Prices

- Houses located near the coast generally have much higher median prices.
- Several horizontal bands appeared in the housing price distribution, indicating that house prices were capped or rounded in the dataset (for example around \$500,000).

### 👥 Population Patterns

- Districts with larger populations were represented using larger marker sizes on the scatter plot.
- Population clusters closely followed California's major cities, while mountainous and desert regions contained far fewer households.

### 🔍 Correlation Analysis

The strongest positive correlations with `median_house_value` were:

- `median_income`
- `total_rooms_per_household`

Negative correlations included:

- `latitude`
- `population_per_household`

This suggested that income is one of the strongest predictors of housing prices.

```
California-Housing-Price-Prediction/
│
├── housing.py
├── housing.csv
└── README.md
