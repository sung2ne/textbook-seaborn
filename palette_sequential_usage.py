import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 히트맵에 순차형 팔레트 적용
flights = sns.load_dataset("flights")
flights_pivot = flights.pivot(index="month", columns="year", values="passengers")

sns.heatmap(flights_pivot, cmap="rocket")
plt.title("월별·연도별 항공 승객 수 (팔레트: rocket)")
plt.show()
