import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load the exercise data
df = pd.read_csv("Exercise_Data.csv")

# Heatmap of pulse data
plt.figure(figsize=(10, 6))
sns.heatmap(df[['1 min', '15 min', '30 min']], cmap='coolwarm', annot=True)
plt.title("Heatmap of Pulse Data Over Time")
plt.xlabel("Time Point")
plt.ylabel("Participant Index")
plt.tight_layout()
plt.show()

# Categorical plot of pulse values by diet and exercise type
df_melted = df.melt(id_vars=['diet', 'kind'], value_vars=['1 min', '15 min', '30 min'],
                    var_name='Time', value_name='Pulse')

sns.catplot(data=df_melted, x='Time', y='Pulse', hue='diet', col='kind',
            kind='box', palette='Set2', height=5, aspect=1)
plt.subplots_adjust(top=0.85)
plt.suptitle("Pulse Distribution by Diet and Exercise Type")
plt.show()

# Load planets dataset
planets = sns.load_dataset('planets')

# Relational plots
sns.relplot(data=planets, x='distance', y='mass', hue='method', kind='scatter')
plt.title("Planet Mass vs Distance by Discovery Method")
plt.xlabel("Distance (light years)")
plt.ylabel("Mass (Jupiter Masses)")
plt.show()

sns.relplot(data=planets, x='year', y='orbital_period', hue='method', kind='line')
plt.title("Orbital Period Over Years by Discovery Method")
plt.xlabel("Year")
plt.ylabel("Orbital Period (days)")
plt.show()

# Distributional plots
plt.figure(figsize=(8, 5))
sns.histplot(planets['orbital_period'], bins=30, kde=True, color='skyblue')
plt.title("Distribution of Orbital Periods")
plt.xlabel("Orbital Period (days)")
plt.ylabel("Frequency")
plt.show()

plt.figure(figsize=(8, 5))
sns.kdeplot(planets['mass'].dropna(), shade=True, color='purple')
plt.title("Density Plot of Planet Mass")
plt.xlabel("Mass (Jupiter Masses)")
plt.ylabel("Density")
plt.show()

# Categorical plots
sns.boxplot(data=planets, x='method', y='mass')
plt.xticks(rotation=90)
plt.title("Planet Mass by Discovery Method")
plt.xlabel("Discovery Method")
plt.ylabel("Mass (Jupiter Masses)")
plt.tight_layout()
plt.show()

sns.countplot(data=planets, x='method', palette='Set3')
plt.xticks(rotation=90)
plt.title("Count of Planets by Discovery Method")
plt.xlabel("Discovery Method")
plt.ylabel("Count")
plt.tight_layout()
plt.show()