import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

# 이 두 코드는 동일한 결과를 만듭니다

# 방법 1: relplot 사용 (내부에서 FacetGrid 생성)
g1 = sns.relplot(data=tips, x="total_bill", y="tip", col="time", kind="scatter")

# 방법 2: FacetGrid 직접 사용
g2 = sns.FacetGrid(tips, col="time")
g2.map_dataframe(sns.scatterplot, x="total_bill", y="tip")

plt.show()
