"""
📊 Dataset Information
You will work with the Heart Disease Dataset, which contains medical attributes related to cardiovascular health.

🔗 Dataset URL
https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset?select=heart.csv

Download the dataset from the link.

📄 Attribute Information
Each row represents a single patient.

●age – Age of the patient (in years)

●sex – Gender (1 = Male, 0 = Female)

●cp – Chest pain type (4 values)

vtrestbps – Resting blood pressure (mm Hg)

●chol – Serum cholesterol in mg/dl

●fbs – Fasting blood sugar (1 = >120 mg/dl, 0 = ≤120 mg/dl)

●restecg – Resting electrocardiographic results (0, 1, 2)

●thalach – Maximum heart rate achieved

●exang – Exercise-induced angina (1 = Yes, 0 = No)

●oldpeak – ST depression induced by exercise relative to rest

●slope – Slope of the peak exercise ST segment

●ca – Number of major vessels (0–3) colored by fluoroscopy

●thal – Thalassemia status

0 = Normal

1 = Fixed defect

2 = Reversible defect

Assignment Questions
Question 1: Dataset Loading and Initial Exploration

Download the dataset and load it into Pandas using the full file path.

Then:

1.Display the first five rows of the dataset

2.Display the last five rows of the dataset

3.Print the shape of the dataset

Question 2: Dataset Structure and Missing Value Analysis

Using Pandas functions:

1.Display all column names

2.Show dataset information including data types and non-null counts

3.Identify missing values in each column

Question 3: Categorical Data Analysis

Using appropriate Pandas methods:

1.Count the number of patients with heart disease (target = 1) and without heart disease (target = 0)

2.Count the number of male (sex = 1) and female (sex = 0) patients

Question 4: Data Selection Using iloc

Perform the following operations using iloc only:

1.Select the first 10 rows of the dataset

2.Extract the columns representing age, sex, and cholesterol

3.Select rows from index 20 to 30 and columns from index 0 to 4

Question 5: Data Filtering Using Conditions

Apply conditional filtering to:

1.Extract all patients older than 50 years

2.Extract patients who have heart disease and a cholesterol level greater than 240

3.Count how many patients satisfy both conditions

📤 Submission Instructions
Submit your assignment as:

●Google Colab Notebook

🔗 Link Submission Rules

1.Set access to “Anyone with the link → Viewer”

2.Submit the shareable link only
"""




###Question 1: Dataset Loading and Initial Exploration
import pandas as pd

# Load dataset using full file path
file_path = r'D:\Ostad\Code\Assignment_07_Pandas Data Analysis Using Heart Disease Dataset_M7\heart.csv'
df = pd.read_csv(file_path)

# 1. Display the first five rows of the dataset
print("--- First 5 Rows ---")
print(df.head())

# 2. Display the last five rows of the dataset
print("\n--- Last 5 Rows ---")
print(df.tail())

# 3. Print the shape of the dataset
print("\n--- Dataset Shape ---")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")








###Question 2: Dataset Structure and Missing Value Analysis
import pandas as pd

file_path = r'D:\Ostad\Code\Assignment_07_Pandas Data Analysis Using Heart Disease Dataset_M7\heart.csv'
df = pd.read_csv(file_path)

# 1. Display all column names
print("--- Column Names ---")
print(df.columns.tolist())

# 2. Show dataset information including data types and non-null counts
print("\n--- Dataset Info ---")
df.info()

# 3. Identify missing values in each column
print("\n--- Missing Values per Column ---")
print(df.isnull().sum())








###Question 3: Categorical Data Analysis
import pandas as pd

file_path = r'D:\Ostad\Code\Assignment_07_Pandas Data Analysis Using Heart Disease Dataset_M7\heart.csv'
df = pd.read_csv(file_path)

# 1. Count the number of patients with heart disease (target = 1) and without heart disease (target = 0)
print("--- Heart Disease Count (1 = Yes, 0 = No) ---")
print(df['target'].value_counts())

# 2. Count the number of male (sex = 1) and female (sex = 0) patients
print("\n--- Gender Count (1 = Male, 0 = Female) ---")
print(df['sex'].value_counts())








###Question 4: Data Selection Using iloc
# 1. Select the first 10 rows of the dataset
print("--- First 10 Rows ---")
print(df.iloc[:10])

# 2. Extract the columns representing age (index 0), sex (index 1), and cholesterol (index 4)
print("\n--- Age, Sex, and Cholesterol Columns ---")
print(df.iloc[:, [0, 1, 4]])

# 3. Select rows from index 20 to 30 and columns from index 0 to 4
# Note: In iloc, the stop index is exclusive, so use 31 for rows and 5 for columns to include index 30 and 4
print("\n--- Rows 20-30 and Columns 0-4 ---")
print(df.iloc[20:31, 0:5])











###Question 5: Data Filtering Using Conditions
# 1. Extract all patients older than 50 years
older_than_50 = df[df['age'] > 50]
print("--- Patients Older Than 50 ---")
print(older_than_50)

# 2. Extract patients who have heart disease (target == 1) and a cholesterol level greater than 240
hd_high_chol = df[(df['target'] == 1) & (df['chol'] > 240)]
print("\n--- Patients with Heart Disease & Cholesterol > 240 ---")
print(hd_high_chol)

# 3. Count how many patients satisfy both conditions
count_both = len(hd_high_chol) # Alternatively: hd_high_chol.shape[0]
print(f"\nNumber of patients with heart disease and cholesterol > 240: {count_both}")

#

##
#



#
#
##

#


###


##
# End of Assignment 07 - Heart Disease Data Analysis
# Dataset: heart.csv
# Module 7 - Pandas Data Analysis
# Analysis completed using pandas
