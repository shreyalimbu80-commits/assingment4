'''
This program reads health_data.csv using pandas
and creates scatter plots using matplotlib.
'''

import os
import pandas as pd
import matplotlib.pyplot as plt

# Check file exists (temporary test)
print(os.path.exists(r"C:\Users\user\OneDrive\Desktop\FODS\assingment4\health_data.csv"))

# Read CSV file
df = pd.read_csv(r"C:\Users\user\OneDrive\Desktop\FODS\assingment4\health_data.csv")

# Convert gender to numeric values
df['gender_num'] = df['gender'].map({'M': 1, 'F': 0})

# 1. Weight vs Height
plt.scatter(df['weight'], df['height'])
plt.title("Weight vs Height")
plt.xlabel("Weight")
plt.ylabel("Height")
plt.show()

# 2. Age vs Weight
plt.scatter(df['age'], df['weight'])
plt.title("Age vs Weight")
plt.xlabel("Age")
plt.ylabel("Weight")
plt.show()

# 3. Height vs Age
plt.scatter(df['height'], df['age'])
plt.title("Height vs Age")
plt.xlabel("Height")
plt.ylabel("Age")
plt.show()

# 4. Gender vs Height
plt.scatter(df['gender_num'], df['height'])
plt.title("Gender vs Height")
plt.xlabel("Gender (0=F, 1=M)")
plt.ylabel("Height")
plt.show()

# 5. Gender vs Weight
plt.scatter(df['gender_num'], df['weight'])
plt.title("Gender vs Weight")
plt.xlabel("Gender (0=F, 1=M)")
plt.ylabel("Weight")
plt.show()