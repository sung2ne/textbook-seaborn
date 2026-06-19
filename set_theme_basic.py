import seaborn as sns
import matplotlib.pyplot as plt

# 전역 테마 설정
sns.set_theme(style="whitegrid", palette="deep", font_scale=1.2)

tips = sns.load_dataset("tips")
sns.boxplot(data=tips, x="day", y="total_bill")
plt.title("요일별 총 금액")
plt.show()
