

import matplotlib.pyplot as plt  # type: ignore[reportMissingModuleSource]
from core.load_data import load_iris

def save_boxplot():

    df=load_iris()

    # #tách dữ liệu thành 3 df theo loài hoa
    # setosa =df[df["species"]=="Iris-setosa"]
    # versicolor=df[df["species"] =="Iris-versicolor"]
    # virginica=df[df["species"] =="Iris-virginica"]

    # plt.figure()# tạo 1 trang để vẽ mới
    # #vẽ 3 boxplot cạnh nhau\
    # #mỗi phần tử trng list sẽ trở thành 1 boxplot riêng
    # plt.boxplot(
    #     [
    #         setosa["petal_length"],
    #         versicolor["petal_length"],
    #         virginica["petal_length"]
    #     ]
    # )

    # #đặt tên cho từng boxplot trên trục x
    # plt.xticks(
    #     [1,2,3],
    #     ["setosa","versicolor","virginica"]
    # )

    # plt.title("Petal length")
    # plt.savefig("output/visua/blot_petall.png")
    # plt.close() #giải phóng dung lượng



# Tạo dictionary chứa tên các loài và dữ liệu tương ứng
    species = {
        "setosa": df[df["species"] == "Iris-setosa"],
        "versicolor": df[df["species"] == "Iris-versicolor"],
        "virginica": df[df["species"] == "Iris-virginica"]
    }

    # Danh sách các thuộc tính cần vẽ và tên file tương ứng
    features = {
        "petal_length": "blot_petall.png",
        "sepal_width": "blot_sepalw.png",
        "sepal_length": "blot_sepall.png",
        "petal_width": "blot_petalw.png"
    }

    # Màu sắc tương ứng với từng loài
    colors = ["#A8DADC", "#B7E4C7", "#F4A6A6"]

    for feature, filename in features.items():#item() hco phép lấy cá key và value của dic

        plt.figure()  # tạo 1 trang để vẽ mới

        # Vẽ 3 boxplot cạnh nhau
        # Mỗi phần tử trong list sẽ trở thành 1 boxplot riêng
        bp = plt.boxplot(
            [data[feature] for data in species.values()],
            patch_artist=True#tham số trong hàm plt.boxplot,cho phép tô màu phần bên trong các hộp
        )

        # Tô màu riêng cho từng boxplot
        for box, color in zip(bp["boxes"], colors):#zip() ghép từng hộp với một màu tương ứng
            box.set_facecolor(color)#boxes là khóa định nghĩa sẵn của plt.boxplot()chứa các hộp

        # Đặt tên cho từng boxplot trên trục x
        plt.xticks(
            [1, 2, 3],
            ["setosa", "versicolor", "virginica"]
        )

        plt.title(feature.replace("_", " "))#.title() viết hoa chữ cái đầu tiên của mỗi từ
        plt.ylabel("Value (cm)")

        plt.savefig(f"output/visualizations_reports/{filename}", dpi=300, bbox_inches="tight")#dpi:số điểm ảnh trên mỗi inch
                                                                             #tight tự điều chỉnh vùng xuất ảnh để bao sát hơn
        plt.close()  # giải phóng dung lượng
