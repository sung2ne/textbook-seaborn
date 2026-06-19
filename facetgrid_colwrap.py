import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

# day 열은 4개 값: Thur, Fri, Sat, Sun
# col_wrap=2이면 2열씩 배치해서 2행 2열 격자가 됩니다
g = sns.FacetGrid(tips, col="day", col_wrap=2, height=4)
g.map_dataframe(sns.histplot, x="total_bill")

# 각 칸의 제목을 더 명확하게
g.set_titles(col_template="{col_name}요일")
g.set_axis_labels("총 금액", "빈도")

plt.show()
