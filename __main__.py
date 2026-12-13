
from visualization.histogram import save_histogram
from visualization.boxplot import save_boxplot
from visualization.scatter import save_scatter
from visualization.heatmap import save_heatmap

from analysis.statistics import save_statistics
from analysis.correlation import save_correlation
from analysis.groupby_species import save_groupby_species
from analysis.overview import save_overview

from core.load_data import load_iris


def main():
    save_scatter()
    save_boxplot()
    save_heatmap()
    save_histogram()

    df = load_iris()

    save_statistics(df)
    save_correlation(df)
    save_groupby_species(df)
    save_overview(df)

# print("Done")
if __name__ == "__main__":
    main()