import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins")

# height: 전체 높이(인치), ratio: 중앙과 주변의 비율
sns.jointplot(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm",
    hue="species",
    height=7,
    ratio=3    # 중앙이 주변보다 3배 크게
)

plt.show()
