import seaborn as sns
import matplotlib.pyplot as plt

penguins = sns.load_dataset("penguins")

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# kind="scatter" (기본값): 산점도
g1 = sns.jointplot(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm",
    kind="scatter"
)
g1.figure.suptitle("scatter", y=1.02)

# kind="kde": KDE 등고선
g2 = sns.jointplot(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm",
    kind="kde"
)
g2.figure.suptitle("kde", y=1.02)

# kind="hist": 2D 히스토그램
g3 = sns.jointplot(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm",
    kind="hist"
)
g3.figure.suptitle("hist", y=1.02)

plt.show()
