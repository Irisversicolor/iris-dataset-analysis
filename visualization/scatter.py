
import matplotlib.pyplot as plt  # type: ignore[reportMissingModuleSource]
from core.load_data import load_iris

def save_scatter():

    df=load_iris()

    setosa=df[df["species"]=="Iris-setosa"] #tạo một dataframe mới chỉ chứa Iris-setosa
    versicolor=df[df["species"]=="Iris-versicolor"]#tạo một dataframe mới chỉ chứa Iris-versicolor
    virginica=df[df["species"]=="Iris-virginica"] #tạo một dataframe mới chỉ chứa Iris-virginica

        # matplotlib có khái niệm gọi là color cycle-chu kì màu mặc định
        # tức nó sẽ tự lấy màu tiếp theo trong danh sách màu mặc định để vẽ
    plt.figure()

    plt.scatter( # blue
        setosa["petal_length"],
        setosa["petal_width"],
        label="Setosa",
        color="blue" # nếu muốn chỉ định màu thì như này
    )
    plt.scatter( #orange
        versicolor["petal_length"],
        versicolor["petal_width"],
        label="Versicolor"
    )
    plt.scatter(#green
        virginica["petal_length"],
        virginica["petal_width"],
        label="Virginica"
    )
    plt.xlabel("Petal Length")
    plt.ylabel("Petal Width")

    plt.legend()#hiển thị chú thích
    plt.savefig("output/visualizations_reports/scatter.png")
    plt.close()

