import seaborn as sns
import matplotlib.pyplot as plt

sns.set_theme(style="dark", font_scale=2.0)

tips = sns.load_dataset("tips")

# 설정 초기화
sns.reset_defaults()

# 이후 차트는 Matplotlib 기본 스타일로 그려집니다
sns.boxplot(data=tips, x="day", y="total_bill")
plt.show()
