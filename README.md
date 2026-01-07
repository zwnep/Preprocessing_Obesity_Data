# Preprocessing_Obesity_Data
This project is a machine learning study aimed at predicting obesity levels based on individuals' eating habits and physical condition. The project is built on the "ObesityDataSet," which includes real data collected from Mexico, Peru, and Colombia, as well as synthetically generated data.


# Obesity Level Prediction & Data Preprocessing Pipeline

This project focuses on analyzing and predicting obesity levels based on eating habits and physical conditions. It utilizes a dataset containing data from individuals in Mexico, Peru, and Colombia, alongside synthetically generated data. A key feature of this repository is the simulation of missing data to evaluate robust preprocessing and imputation techniques.

## 📂 Project Structure

* **`data_process.ipynb`**: The main notebook for data loading, visualization (histograms/KDE), and feature engineering. It includes steps for encoding categorical variables (specifically the target variable `NObeyesdad`).
* **`preprocess_the_data.ipynb`**: Focuses on Exploratory Data Analysis (EDA), univariate analysis, and setting up the environment for machine learning models (Regression, SVM, Trees).
* **`utils.py`**: A utility script containing the `introduce_nans` function. This is used to artificially inject missing values (NaNs) into the clean dataset to simulate real-world data imperfections and test imputation strategies.
* **`ObesityDataSet_raw_and_data_sinthetic.csv`**: The source dataset containing attributes like gender, age, height, weight, family history, and lifestyle habits.

## 🚀 Key Features

* **Exploratory Data Analysis (EDA):** Comprehensive visualization of feature distributions using Matplotlib and Seaborn.
* **Synthetic Noise Injection:** Custom logic to introduce random missing values into the dataset to test the resilience of data processing pipelines.
* **Data Preprocessing:**
    * Handling missing values using strategies like `KNNImputer`.
    * Encoding categorical features (Ordinal and One-Hot Encoding).
    * Data normalization and standardization.
* **Modeling Preparation:** Setup for various Scikit-Learn models including Linear Regression, Decision Tree Regressor, and Support Vector Regression (SVR).

## 🛠️ Installation & Usage

1.  Clone the repository.
2.  Install the required dependencies:
    ```bash
    pip install pandas numpy matplotlib seaborn scikit-learn scipy
    ```
3.  Run the Jupyter Notebooks to see the analysis:
    * Start with `preprocess_the_data.ipynb` for initial exploration.
    * Proceed to `data_process.ipynb` for detailed processing steps.

## 📊 Dataset Attributes

The dataset includes 17 attributes such as:
* **Physical:** Age, Height, Weight.
* **Habits:** FAVC (Frequent consumption of high caloric food), FCVC (Frequency of consumption of vegetables), NCP (Number of main meals), SMOKE, CH2O (Consumption of water daily).
* **Target:** `NObeyesdad` (Obesity Level - classified into 7 categories ranging from Insufficient Weight to Obesity Type III).

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.
