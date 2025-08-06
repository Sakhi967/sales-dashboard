#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd

# Read the CSV file (make sure it's uploaded in the same folder)
df = pd.read_csv("sales_data_final_year_project.csv")

# Show first few rows
df.head()


# In[3]:


# Check the shape of the data
print("Shape:", df.shape)

# Check column names
print("\nColumns:", df.columns.tolist())

# Basic summary of each column
df.info()

# Summary statistics for numeric columns
df.describe()


# In[4]:


# Check how many missing values are in each column
missing = df.isnull().sum()
print("Missing values in each column:\n", missing)

# Optionally, show rows with any missing data
print("\nRows with missing data:")
print(df[df.isnull().any(axis=1)])


# In[5]:


import matplotlib.pyplot as plt
import seaborn as sns

# Optional: make plots look better
sns.set(style="whitegrid")


# In[6]:


get_ipython().system('pip install matplotlib seaborn')



# In[11]:


import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")


# In[12]:


df.info()
df.describe()
df.head()



# In[13]:


import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(8, 6))
sns.barplot(data=df, x='Category', y='Sales', estimator=sum)
plt.title('Total Sales by Category')
plt.ylabel('Total Sales')
plt.xlabel('Category')
plt.show()



# In[14]:


plt.figure(figsize=(8, 6))
sns.barplot(data=df, x='Category', y='Profit', estimator=sum)
plt.title('Total Profit by Category')
plt.ylabel('Total Profit')
plt.xlabel('Category')
plt.show()


# In[15]:


df['Date'] = pd.to_datetime(df['Date'])

plt.figure(figsize=(10, 6))
sns.lineplot(data=df, x='Date', y='Sales', marker='o')
plt.title('Sales Over Time')
plt.ylabel('Sales')
plt.xlabel('Date')
plt.xticks(rotation=45)
plt.show()



# In[16]:


plt.figure(figsize=(10, 6))
sns.barplot(data=df, x='Product', y='Profit')
plt.title('Profit by Product')
plt.ylabel('Profit')
plt.xlabel('Product')
plt.xticks(rotation=45)
plt.show()


# In[17]:


plt.figure(figsize=(10, 6))
sns.lineplot(data=df, x='Date', y='Sales', hue='Product', marker='o')
plt.title('Sales Trend Over Time by Product')
plt.xticks(rotation=45)
plt.show()


# In[18]:


plt.figure(figsize=(8, 6))
sns.boxplot(data=df, x='Category', y='Profit')
plt.title('Profit Distribution by Category')
plt.show()



# In[19]:


total_profit = df.groupby('Product')['Profit'].sum().sort_values(ascending=False)
print(total_profit)



# In[20]:


df.to_csv("sales.csv", index=False)


# In[ ]:




