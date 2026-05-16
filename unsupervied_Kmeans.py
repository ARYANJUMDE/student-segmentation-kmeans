# Importing Libraries
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score
from matplotlib import pyplot as plt
import seaborn as sns

# Loading the dataset
df=pd.read_csv("student_data.csv")

# Data Preprocessing

# Information about dataset

print(df.info())

# Describing mathematical aspects of dataset
print(df.describe())

# Columns present in dataset
print(df.columns)

# Number of rows and number of columns
print(df.shape)

# Checking Null values is columns 
print(df.isnull().sum())

# Removing Null values if present
df=df.dropna()

# Printing top 5 rows of each column
print(df.head(5))


# One Hot Encoding for categorical variables
df_categorical=df.select_dtypes(include="object").columns
df = pd.get_dummies(df, columns=df_categorical, drop_first=True)
df = df.astype(int)

X=df[["studytime","absences","G1","G2","failures"]]
scaler=StandardScaler()
X_scaled=scaler.fit_transform(X)

# Elbow Method to find optimal number of clusters
inertia=[]
for k in range(1,11):
    kmeans=KMeans(n_clusters=k,random_state=42)
    kmeans.fit(X_scaled)
    inertia.append(kmeans.inertia_)

# Plotting the Elbow Curve
plt.plot(
    range(1,11),
    inertia,
    marker="o"
)
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia")
plt.title("Elbow Method")
plt.show()

# Fitting KMeans with optimal number of clusters (K=2)
kmeans=KMeans(n_clusters=2,random_state=42)
kmeans.fit(X_scaled)
clusters=kmeans.labels_
df["Cluster"]=clusters

# Printing the first 5 rows of the dataset with cluster labels
print(df[["studytime","absences","G1","G2","failures","Cluster"]].head())

# Evaluating the clustering using Silhouette Score
score=silhouette_score(X_scaled,clusters)
print("Silhouette Score:", score)

# Visualizing the clusters using a scatter plot
plt.figure(figsize=(8,6))
sns.scatterplot(
    x=df["G1"],
    y=df["G2"],
    hue=df["Cluster"],
    palette="deep"
)
plt.title("Student Clusters")
plt.show()
