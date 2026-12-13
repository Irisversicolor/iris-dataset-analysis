
import matplotlib.pyplot as plt  # type: ignore[reportMissingModuleSource]
from core.load_data import load_iris
def save_histogram():

    df=load_iris()
    plt.figure()

    plt.hist(df["petal_length"],edgecolor="black",histtype="bar",linewidth=0.5,)
    plt.title("Petal Length Distribution")
    plt.savefig("output/visualizations_reports/histogram.png")
    plt.close()
