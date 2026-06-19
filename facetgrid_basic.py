import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

# 1단계: 격자 구조 만들기
g = sns.FacetGrid(tips, col="time", row="smoker")

# 2단계: 각 칸에 차트 그리기
g.map_dataframe(sns.scatterplot, x="total_bill", y="tip")

plt.show()
