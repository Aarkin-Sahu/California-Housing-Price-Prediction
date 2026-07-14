import pandas as pd
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import sklearn
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

housing = pd.read_csv(r"ML\housing.csv")


# to divide my data set into two phases, train set and test set

train_set,test_set = train_test_split(housing, test_size= 0.2, random_state= 42)

housing = train_set.drop("median_house_value", axis = 1)
housing_labels = train_set["median_house_value"].copy()


# feature engineering 

housing["total_rooms_per_households"] = housing["total_rooms"]/ housing["households"]
housing["total_bedrooms_per_total_rooms"] = housing["total_bedrooms"]/ housing["total_rooms"]
housing["population_per_households"] = housing["population"]/housing["households"]

# dropping of ocean proximity for now

housing_num = housing.drop("ocean_proximity", axis = 1)

# calling the simpleImputer to fill in the missing values

imputer = SimpleImputer(strategy="median")

# deploy the imputer in our housing num

imputer.fit(housing_num)

X = imputer.transform(housing_num)

#putting the new imputed data back to the dataFrame

housing_num_tr = pd.DataFrame( X, columns = housing_num.columns, index = housing_num.index)

#categorical attribute

housing_category = housing[["ocean_proximity"]].copy()
encoder = OneHotEncoder()
housing_category_1hot = encoder.fit_transform(housing_category)

scaler = StandardScaler()
housing_scaled = scaler.fit_transform(housing_num_tr)


#choosing linear regression on the data set

lin_reg = LinearRegression()
lin_reg.fit(housing_scaled,housing_labels)

housing_prediction = lin_reg.predict(housing_scaled)

lin_mse = mean_squared_error(housing_labels, housing_prediction)
lin_rmse = np.sqrt(lin_mse)

print(lin_rmse)