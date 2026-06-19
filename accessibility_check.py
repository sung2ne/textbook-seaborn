import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib import cm

penguins = sns.load_dataset("penguins")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# 컬러 버전
sns.scatterplot(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm",
    hue="species",
    palette="colorblind",
    ax=ax1
)
ax1.set_title("컬러 버전")

# 흑백 변환: 마커 크기와 스타일로 구분
sns.scatterplot(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm",
    hue="species",
    style="species",
    palette=["#333333", "#777777", "#bbbbbb"],  # 명도 차이로 구분
    ax=ax2
)
ax2.set_title("흑백 인쇄 버전")

plt.tight_layout()
plt.show()
