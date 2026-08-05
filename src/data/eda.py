from src.data.load_data import load_data
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
def basic_eda(df):
    print("First five rows")
    print(df.head())
    print("Last five rows")
    print(df.tail())
    print("25 to 35 rows")
    print(df.iloc[25:36])
    print("Sample of 10 records")
    print(df.sample(10))
    print("Column names")
    print(df.columns)
    print("="*50)
    print("datatypes")
    print(df.dtypes)
    print("complete infmation")
    print(df.info())
    missing=df.isnull().sum()
    print(missing[missing>0])
    print(df["PlacementStatus"].value_counts())
    count=df["PlacementStatus"].value_counts()
    plt.figure(figsize = (6,5))
    plt.bar(count.index,count.values)
    plt.title("Distribution of Placement Status")
    plt.xlabel("Placement Status")
    plt.ylabel("Count")
    plt.savefig(r"C:\Users\hp\PycharmProjects\Placementpredict\results\placement_status_bar.png")
    plt.show()


def univariate(df):
    plt.figure(figsize=(6, 5))
    plt.hist(df["CGPA"], bins=10, edgecolor="black")
    plt.title("CGPA Histogram")
    plt.xlabel("CGPA")
    plt.ylabel("Frequency")
    plt.savefig(r"C:\Users\hp\PycharmProjects\Placementpredict\app\static\charts\CGPA_hist.png")
    plt.show()
    gendercount = df["Gender"].value_counts()
    plt.figure(figsize=(6, 5))
    plt.pie(gendercount, labels=gendercount.index, autopct="%1.1f%%", startangle=90)
    plt.title("Gender Distribution Piechart")
    plt.savefig(r"C:\Users\hp\PycharmProjects\Placementpredict\app\static\charts\gender_distribution_pie.png")
    plt.show()
def bivariate(df):
    plt.figure(figsize=(6, 5))
    plt.scatter(df["CGPA"], df["AptitudeTestScore"])
    plt.title("CGPA vs Aptitude Test Score")
    plt.xlabel("CGPA")
    plt.ylabel("Aptitude Test Score")
    plt.savefig(r"C:\Users\hp\PycharmProjects\Placementpredict\app\static\charts\scattor.png")
    plt.show()
    plt.close()
    plt.figure(figsize=(6, 5))
    placed = df[df["PlacementStatus"] == 1]["CGPA"]
    not_placed = df[df["PlacementStatus"] == 0]["CGPA"]
    plt.boxplot([placed, not_placed], label=["placed", "not_placed"])
    plt.title("CGPA vs PlacementStatus")
    plt.xlabel("PlacementStatus")
    plt.ylabel("GGPA")
    plt.savefig(r"C:\Users\hp\PycharmProjects\Placementpredict\app\static\charts\CGPA_PlacementStatus_box.png")
    plt.show()
    plt.close()
    count = pd.crosstab(df["Gender"], df["PlacementStatus"])
    count.plot(kind="bar", figsize=(6,5))
    plt.title("Gender vs Placement Status")
    plt.xlabel("Gender")
    plt.ylabel("Count")
    plt.savefig(r"C:\Users\hp\PycharmProjects\Placementpredict\app\static\charts\counterplot.png")
    plt.show()
    plt.close()

def multivariate(df):
    # Select only numerical columns
    data = df[["CGPA", "AptitudeTestScore", "PlacementStatus"]]
    correlation = data.corr()
    plt.figure(figsize=(6, 5))
    sns.heatmap(correlation,
                annot=True,
                cmap="coolwarm",
                fmt=".2f")

    plt.title("Correlation Heatmap")
    plt.savefig(r"C:\Users\hp\PycharmProjects\Placementpredict\app\static\charts\correlation_heatmap.png")
    plt.show()
    plt.close()

    correlation = df.corr(numeric_only=True)
    plt.figure(figsize=(8, 6))
    sns.heatmap(correlation,
                annot=True,
                cmap="coolwarm",
                fmt=".2f")
    plt.title("Correlation Heatmap")
    plt.savefig(r"C:\Users\hp\PycharmProjects\Placementpredict\results\correlation_heatmap.png")
    plt.show()
    plt.close()


if __name__ == "__main__":
    df=load_data()
    basic_eda(df)
    univariate(df)
    bivariate(df)
    multivariate(df)