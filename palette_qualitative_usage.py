import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins")

# Set2: 인쇄에서도 구분 잘 되는 범주형 팔레트
sns.scatterplot(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm",
    hue="species",
    palette="Set2"
)
plt.title("팔레트: Set2")
plt.show()
