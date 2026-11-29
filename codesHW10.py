# Task 1a
import pandas as pd

# 1. Let's read the csv file
df = pd.read_csv('Puud_põõsad - Kõik.csv')

# 2. What's the shape of the table?
print("-------- Shape of the table --------")
print(df.shape)

# 3. Let's print the names of the columns
print("\n-------- Column names --------")
print(df.columns.tolist())

# 4. Let's print the first few rows
print("\n-------- First few rows of the table --------")
print(df.head())


# Task 4a
# Distribution based on bark color
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv('Puud_põõsad - Kõik.csv')

plt.figure(figsize=(10, 6))

sns.countplot(data=df, y='Koore värvus', order=df['Koore värvus'].value_counts().index, palette='flare')

plt.title('Tree and bush bark colors in dataset', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Number of species', fontsize=12)
plt.ylabel('Color of bark', fontsize=12)

plt.tight_layout()
plt.savefig('Bark_color.png', dpi=300)
plt.show()


# Task 4a
# Distribution based on the type of tree and if it's a bush or tree or inbetween
df = pd.read_csv('Puud_põõsad - Kõik.csv')

crosstab_data = pd.crosstab(df['Leht / okas'], df['Puu / põõsas'])

plt.figure(figsize=(8, 6))
crosstab_data.plot(kind='bar', figsize=(8, 6), colormap='flare', edgecolor='black')

plt.title('How many bushes vs trees based on thorns vs leaves', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Leaf vs thorn', fontsize=12)
plt.ylabel('Number of species', fontsize=12)
plt.xticks(rotation=0, fontsize=11)
plt.legend(title='Tree (puu) or bush (põõsas)', fontsize=11, title_fontsize=11)

plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('tree_vs_bush.png', dpi=300)
plt.show()
