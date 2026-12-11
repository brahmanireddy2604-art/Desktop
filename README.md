# Desktop# HOUSE PRICE PREDICTION

## 1. SUBJECT

**Data Analysis and Visualization**

This project comes under Data Analysis and Visualization. It involves collecting, processing, analysing and visualizing house-related data to understand the factors that influence property prices. Machine learning is also used to estimate house prices based on property features.

## 2. DOMAIN

**Real Estate and Property Analytics**

The real estate domain deals with buying, selling and renting residential and commercial properties.

House prices depend on several factors, such as:
- Total area of the house.
- Number of bedrooms.
- Number of bathrooms.
- Number of floors.
- Parking availability.
- Furnishing status.
- Location-related facilities.

This project uses property-related information to analyse housing prices and develop a prediction model.

## 3. AUTHOR

**Project Title:** House Price Prediction

**Author Name:** BRAHMINI

**Roll Number:** BETN1DS25014

**Course:** B.Tech

**Subject:** Data Analysis and Visualization

**Project Type:** Machine Learning and Data Visualization

## 4. PROBLEM STATEMENT

Determining the correct price of a house is a challenging task because property prices depend on several factors, including house area, number of bedrooms, bathrooms, floors and available facilities.

Traditional house price estimation may depend on manual calculations and personal experience. This can sometimes result in inaccurate or inconsistent price estimates.

Therefore, there is a need for a data-driven system that can analyse previous housing records and estimate house prices based on different property features.

The proposed House Price Prediction project uses Python and Machine Learning techniques to analyse housing data and predict the approximate price of a house. Power BI is used to visualize the data through interactive charts and dashboards.

The main problem addressed by this project is how to estimate house prices more systematically using historical property data and machine learning.

## 5. OBJECTIVES

The main objectives of this project are:

1. To collect a house price dataset from Kaggle.
2. To understand different features that influence house prices.
3. To clean and preprocess the collected dataset.
4. To analyse the relationship between house area and selling price.
5. To study how bedrooms, bathrooms and other features affect prices.
6. To apply machine learning algorithms for house price prediction.
7. To train a Linear Regression model using historical housing data.
8. To evaluate prediction performance using suitable evaluation metrics.
9. To create visualizations to understand housing price patterns.
10. To develop an interactive Power BI dashboard.
11. To provide approximate house price estimates based on property features.

## 6. DATASET USED

**Dataset Name:** Housing Prices Dataset

**Source:** Kaggle

**File Name:** Housing.csv

**Dataset Link:** https://www.kaggle.com/datasets/yasserh/housing-prices-dataset

The dataset contains housing records with information about property prices and different house features.

### Dataset attributes

| Attribute | Description |
|---|---|
| price | Selling price of the house |
| area | Total area of the house |
| bedrooms | Number of bedrooms |
| bathrooms | Number of bathrooms |
| stories | Number of floors |
| mainroad | Whether the house has main road access |
| guestroom | Guest room availability |
| basement | Basement availability |
| hotwaterheating | Hot water heating availability |
| airconditioning | Air conditioning availability |
| parking | Number of parking spaces |
| prefarea | Whether the property is in a preferred area |
| furnishingstatus | Furnishing condition |

**Dataset structure:**

The selected dataset contains approximately 545 records and 13 columns.

The target variable is `price`, while the remaining columns provide information about house characteristics.

## 7. TOOLS AND TECHNOLOGIES USED

### 1. Python
Python is the main programming language used for data processing, analysis and machine learning.

### 2. Pandas
Pandas is used to load CSV files, manage tabular data, identify missing values and perform data cleaning.

### 3. NumPy
NumPy is used for numerical calculations and mathematical operations.

### 4. Matplotlib
Matplotlib is used to create graphs and charts for visualizing housing data.

### 5. Seaborn
Seaborn is used to create statistical visualizations and correlation heatmaps.

### 6. Scikit-learn
Scikit-learn is used to split the dataset, train machine learning models and evaluate prediction performance.

### 7. Linear Regression
Linear Regression is the beginner-friendly machine learning algorithm used to estimate house prices based on input features.

### 8. Power BI
Power BI is used to create an interactive dashboard containing charts, graphs, KPI cards and filters.

### 9. Visual Studio Code
VS Code is used to write, execute and manage Python programs.

### 10. GitHub
GitHub is used to store project source code, documentation and other project files.

## 8. WHAT WAS DONE IN THE PROJECT

The project follows a step-by-step data analysis and machine learning process.

### Step 1: Data Collection

A house price dataset was downloaded from Kaggle in CSV format.

The dataset contains information about house prices, area, bedrooms, bathrooms, floors and other facilities.

### Step 2: Data Loading

The dataset was loaded into Python using the Pandas library.

The first five records were displayed to understand the dataset structure.

### Step 3: Data Cleaning

The dataset was checked for:
- Missing values.
- Duplicate records.
- Incorrect data types.
- Inconsistent data.

The dataset was prepared for further analysis.

### Step 4: Exploratory Data Analysis

Exploratory Data Analysis (EDA) was performed to understand the characteristics of the dataset.

The analysis included:
- Average house price.
- Highest and lowest house prices.
- Relationship between area and price.
- Number of bedrooms and bathrooms.
- Distribution of furnishing status.
- Comparison of house prices based on available facilities.

### Step 5: Data Visualization

Different graphs were created to understand the housing data.

Examples include:
- Area vs House Price scatter plot.
- House Price Distribution histogram.
- Bedroom Count Bar Chart.
- Correlation Heatmap.
- Bathrooms vs House Price comparison.

### Step 6: Data Preprocessing

Categorical values were converted into numerical values using suitable encoding techniques.

The dataset was divided into input features and the target price column.

The data was then split into training and testing sets.

### Step 7: Machine Learning Model

Linear Regression was selected as the initial prediction algorithm.

The model learns the relationship between house features and their prices from the training data.

After training, the model uses the testing data to generate predicted house prices.

### Step 8: Model Evaluation

The model performance is evaluated using:

- MAE (Mean Absolute Error).
- MSE (Mean Squared Error).
- RMSE (Root Mean Squared Error).
- R² Score.

These metrics help measure the difference between actual and predicted house prices.

### Step 9: Power BI Dashboard

The processed housing data and prediction results are used to develop an interactive Power BI dashboard.

The dashboard displays important information through KPI cards, charts and filters.

## 9. KEY FINDINGS

The following are the important patterns that the project is designed to investigate:

1. House area may have a significant relationship with selling price.
2. Properties with more bedrooms and bathrooms may have different price ranges.
3. Houses with additional facilities may show differences in selling prices.
4. Furnishing status can be compared to understand its relationship with property prices.
5. The relationship between different property features can be studied using correlation analysis.
6. Linear Regression can provide approximate house price predictions based on the selected input features.

**Actual findings:** The strongest price-influencing features, their numerical relationships and the model's prediction performance will be identified after running the analysis. These should be added using actual results rather than assumptions.

## 10. POWER BI DASHBOARD

The Power BI dashboard is designed to provide a visual summary of house price information.

### Dashboard components

**1. Total Properties**

Displays the total number of house records available in the dataset.

**2. Average House Price**

Displays the average selling price of the houses.

**3. Maximum House Price**

Displays the highest recorded selling price.

**4. Average House Area**

Displays the average area of the houses.

**5. Area vs Price Chart**

Shows the relationship between house area and selling price.

**6. Bedroom Analysis**

Displays the distribution of houses according to the number of bedrooms.

**7. Bathroom Analysis**

Compares the house prices based on the number of bathrooms.

**8. Furnishing Status Analysis**

Displays the number of furnished, semi-furnished and unfurnished houses.

**9. Price Distribution**

Shows how house prices are distributed across the dataset.

**10. Interactive Filters**

Allows users to filter the dashboard based on property features such as bedrooms, bathrooms and furnishing status.

### Purpose of the dashboard

The dashboard makes housing information easier to understand. It helps users explore different property features and compare house prices without manually analysing the complete dataset.

## 11. PROJECT FILES

The project contains the following files and folders:

House_Price_Prediction/

1. Dataset/
   - Housing.csv
   - Original housing dataset downloaded from Kaggle.

2. Python_Analysis/
   - house_price_analysis.py
   - Python code for data loading, cleaning and exploratory analysis.

3. ML_Model/
   - house_price_model.py
   - Code for training and testing the Linear Regression model.
   - linear_regression_model.pkl
   - Saved trained model, if generated.

4. PowerBI_Dashboard/
   - House_Price_Prediction.pbix
   - Power BI dashboard file.

5. Visualizations/
   - price_distribution.png
   - area_vs_price.png
   - bedroom_analysis.png
   - correlation_heatmap.png
   - Exported charts and graphs.

6. README.md
   - Complete project documentation.

## 12. CONCLUSION

The House Price Prediction project demonstrates how data analysis, visualization and machine learning can be used to study residential property prices.

The project uses Python libraries such as Pandas, NumPy, Matplotlib and Scikit-learn to process housing data, perform exploratory analysis and develop a Linear Regression prediction model.

The Power BI dashboard provides an interactive way to explore house prices and understand the relationship between different property features.

This project provides practical experience in data preprocessing, statistical analysis, machine learning and dashboard development.

Overall, the project demonstrates how data-driven techniques can support approximate house price estimation and improve the understanding of real estate information.

## 13. FUTURE SCOPE

The project can be improved in several ways:

1. Advanced Machine Learning Algorithms:
   Random Forest, Decision Tree and Gradient Boosting can be tested to improve prediction performance.

2. More Dataset Information:
   Additional information such as city, locality, nearby facilities and transport availability can be included.

3. Real-Time House Price Prediction:
   The system can be developed into a web application where users enter property details and receive estimated prices.

4. Advanced Dashboard:
   More interactive charts, geographical maps and advanced filtering options can be added.

5. Model Improvement:
   Hyperparameter tuning and feature selection can be applied to improve model performance.

6. Larger Dataset:
   More housing records from different locations can be collected to improve the coverage of the analysis.

7. User-Friendly Application:
   A simple interface can be developed using Streamlit or Flask so that users can enter house details and obtain predicted prices.

8. Regular Model Updates:
   The model can be retrained using newer housing data to reflect changes in property prices.

## 14. REFERENCES

1. Kaggle – Housing Prices Dataset.
   https://www.kaggle.com/datasets/yasserh/housing-prices-dataset

2. Python Documentation.
   https://docs.python.org/3/

3. Pandas Documentation.
   https://pandas.pydata.org/docs/

4. Scikit-learn Documentation.
   https://scikit-learn.org/stable/

5. Microsoft Power BI Documentation.
   https://learn.microsoft.com/en-us/power-bi/
