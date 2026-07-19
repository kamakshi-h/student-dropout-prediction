import pandas as pd
import matplotlib.pyplot as plt

print("--- Practical 2: EDA and Data Visualization ---")

# 1. Real-world jaisa dataset create karna
data = {
    'Car_Model': ['Maruti Swift', 'Hyundai i20', 'Tata Nexon', 'Mahindra XUV700', 'Toyota Fortuner'],
    'Units_Sold': [1200, 950, 1500, 1100, 600],
    'Average_Price_Lakhs': [7.5, 8.2, 9.5, 16.0, 35.0],
    'Fuel_Type': ['Petrol', 'Petrol', 'Diesel', 'Diesel', 'Diesel']
}

df = pd.DataFrame(data)

# 2. EDA (Exploratory Data Analysis) Part
print("\n1. Dataset ke shuruati kuch rows:")
print(df.head())

print("\n2. Dataset ki basic information:")
print(df.info())

print("\n3. Dataset ka Statistical Summary:")
print(df.describe())

print("\n4. Fuel Type ke basis par group karke total sales:")
print(df.groupby('Fuel_Type')['Units_Sold'].sum())


# 3. Data Visualization Part
print("\nGenerating Plots... (Check the pop-up windows)")

# Plot 1: Bar Chart (Car Models vs Units Sold)
plt.figure(figsize=(8, 5))
plt.bar(df['Car_Model'], df['Units_Sold'], color='skyblue', edgecolor='black')
plt.title('Car Models vs Units Sold (EDA)')
plt.xlabel('Car Model')
plt.ylabel('Units Sold')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show() # Isse pehla graph screen par show hoga

# Plot 2: Line Plot (Car Models vs Price)
plt.figure(figsize=(8, 5))
plt.plot(df['Car_Model'], df['Average_Price_Lakhs'], marker='o', color='red', linewidth=2)
plt.title('Car Models vs Average Price (Lakhs)')
plt.xlabel('Car Model')
plt.ylabel('Price (in Lakhs)')
plt.grid(True, linestyle=':', alpha=0.6)
plt.show() # Isse dusra graph screen par show hoga