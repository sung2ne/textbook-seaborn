import seaborn as sns
import matplotlib.pyplot as plt

flights = sns.load_dataset("flights")
flights_pivot = flights.pivot(index="month", columns="year", values="passengers")

# seagreen 계열 팔레트로 히트맵
sns.heatmap(
    flights_pivot,
    cmap=sns.light_palette("seagreen", as_cmap=True),
    annot=False
)
plt.title("light_palette를 히트맵에 적용")
plt.show()
