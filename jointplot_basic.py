import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins")

# 기본 jointplot: 중앙에 산점도, 변두리에 히스토그램
sns.jointplot(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm"
)

plt.show()
