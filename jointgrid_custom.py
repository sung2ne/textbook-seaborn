import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins")

# JointGrid 생성
g = sns.JointGrid(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm"
)

# 중앙: 산점도, 변두리: 히스토그램
g.plot(sns.scatterplot, sns.histplot)

plt.show()
