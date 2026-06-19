import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

# talk 컨텍스트에 font_scale=1.5 적용
sns.set_theme(style="whitegrid", context="talk", font_scale=1.5)

sns.barplot(data=tips, x="day", y="total_bill")
plt.title("요일별 평균 금액")
plt.xlabel("요일")
plt.ylabel("평균 금액 ($)")
plt.show()
