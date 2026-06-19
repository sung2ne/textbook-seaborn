import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

# map_dataframe 방식 (권장)
g = sns.FacetGrid(tips, col="time")
g.map_dataframe(sns.boxplot, x="day", y="total_bill", order=["Thur", "Fri", "Sat", "Sun"])
g.set_axis_labels("요일", "총 금액 ($)")
g.set_titles("{col_name}")

plt.tight_layout()
plt.show()
