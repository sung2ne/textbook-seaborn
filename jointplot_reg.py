import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins").dropna()

# kind="reg": 회귀선과 신뢰 구간 함께 표시
sns.jointplot(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm",
    kind="reg",
    line_kws={"color": "red"}
)

plt.show()
