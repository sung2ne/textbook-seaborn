import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins").dropna()

# 상관계수 히트맵에 발산형 팔레트 적용
corr = penguins[["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]].corr()

sns.heatmap(
    corr,
    cmap="coolwarm",
    center=0,          # 0이 중앙 기준
    annot=True,        # 숫자 표시
    fmt=".2f",
    vmin=-1, vmax=1    # 색 범위 고정
)
plt.title("변수 간 상관계수 (팔레트: coolwarm)")
plt.show()
