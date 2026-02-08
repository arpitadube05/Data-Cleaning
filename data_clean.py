#imporing necessary libraries
import pandas as pd
import numpy as np

#loading the dataset

df = pd.read_excel(r'C:\Users\Arpita Dubey\OneDrive\Desktop\Python\Indian Employee Dataset\indian_employee_data_practice.xlsx')
print(df.head())

#Checking the missing values
print('Missing Values in each Column :-')
print(df.isnull().sum())

df['Salary (INR)'] = df['Salary (INR)'].fillna(df['Salary (INR)'].mean())

df['Performance Rating'] = df['Performance Rating'].fillna(df['Performance Rating'].median())

df.replace([np.inf,-np.inf],np.nan, inplace = True)

df.fillna(df.mean(numeric_only=True))

#Remove Duplicate Records
df.drop_duplicates(inplace=True)

#replace negative salaries
df['Salary (INR)'] = np.where(df['Salary (INR)']< 0 , df['Salary (INR)'].mean(),df['Salary (INR)'])

salary_mean = df['Salary (INR)'].mean()
salary_std = df['Salary (INR)'].std()

lower_bound = salary_mean - (3* salary_std)
upper_bound = salary_mean + (3* salary_std)

# remove row where salary is too high or too low
df = df[(df['Salary (INR)'] >= lower_bound) & (df['Salary (INR)'] <= upper_bound)]

df.to_excel('Indian Employee Dataset\cleaned_indian_employee_Data.xlsx',index = False)
print('Data Cleaning completed! Saved as "Indian Employee Dataset\cleaned_indian_employee_Data.xlsx"')