import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

# col로 열 분할, hue로 색상 분류
g = sns.FacetGrid(tips, col="time", hue="sex")
g.map_dataframe(sns.scatterplot, x="total_bill", y="tip")
g.add_legend()

plt.show()
