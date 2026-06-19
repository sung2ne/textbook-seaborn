import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# 기본 팔레트 (색맹 비친화적)
sns.boxplot(
    data=tips,
    x="day",
    y="total_bill",
    hue="sex",
    palette="deep",
    ax=ax1
)
ax1.set_title("deep 팔레트 (색맹 비주의)")

# colorblind 팔레트
sns.boxplot(
    data=tips,
    x="day",
    y="total_bill",
    hue="sex",
    palette="colorblind",
    ax=ax2
)
ax2.set_title("colorblind 팔레트 (접근성 고려)")

plt.tight_layout()
plt.show()
