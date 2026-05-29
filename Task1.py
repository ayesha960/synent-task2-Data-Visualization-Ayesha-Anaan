# Data Visualization using Iris Dataset

# Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

# Load Dataset
iris = load_iris()

# Convert to DataFrame
data = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)

# Add Species Names
data['Species'] = iris.target
species_names = ['Setosa', 'Versicolor', 'Virginica']

data['Species'] = data['Species'].apply(
    lambda x: species_names[x]
)

# Display Dataset Information
print("\nFirst 5 Rows of Dataset:\n")
print(data.head())

print("\nDataset Shape:", data.shape)

# Set Graph Style
sns.set_style("whitegrid")


# BAR CHART

plt.figure(figsize=(8,5))

sns.countplot(
    x='Species',
    data=data
)

plt.title("Number of Flowers in Each Species")
plt.xlabel("Species Type")
plt.ylabel("Count")

plt.show()

#HISTOGRAM


plt.figure(figsize=(8,5))

plt.hist(
    data['petal width (cm)'],
    bins=12
)

plt.title("Petal Width Distribution")
plt.xlabel("Petal Width")
plt.ylabel("Frequency")

plt.show()

# SCATTER PLOT

plt.figure(figsize=(8,6))

sns.scatterplot(
    x='sepal width (cm)',
    y='petal length (cm)',
    hue='Species',
    data=data,
    s=100
)

plt.title("Sepal Width vs Petal Length")

plt.show()

# FEATURE COMPARISON USING BOXPLOT

plt.figure(figsize=(10,6))

sns.boxplot(
    x='Species',
    y='petal length (cm)',
    data=data
)

plt.title("Petal Length Comparison for all Species")

plt.show()

# CORRELATION HEATMAP

plt.figure(figsize=(8,6))

numeric_data = data.drop(columns=['Species'])

sns.heatmap(
    numeric_data.corr(),
    annot=True
)

plt.title("Feature Correlation Heatmap")

plt.show()



