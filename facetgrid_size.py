import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

# height: 각 칸의 높이(인치), aspect: 가로/세로 비율
g = sns.FacetGrid(tips, col="time", row="smoker", height=3, aspect=1.2)
g.map_dataframe(sns.scatterplot, x="total_bill", y="tip", alpha=0.6)
g.set_axis_labels("총 금액 ($)", "팁 ($)")

plt.show()
