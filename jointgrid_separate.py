import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins")

g = sns.JointGrid(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm"
)

# 중앙, 변두리(x축 위), 변두리(y축 오른쪽)를 각각 다르게 지정
g.plot_joint(sns.kdeplot, fill=True, cmap="Blues")
g.plot_marginals(sns.histplot, kde=True)

plt.show()
