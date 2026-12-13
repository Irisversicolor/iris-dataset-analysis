

import matplotlib.pyplot as plt  # type: ignore[reportMissingModuleSource]
from core.load_data import load_iris


def save_heatmap():

    df=load_iris()
    plt.figure()# tạo trang vẽ mới,quy tắc: luôn nằm trước các lệnh vẽ

    correlation=df.corr(numeric_only=True)#tao ma tran tuoong quan ( 4*4)
    plt.imshow(correlation,cmap="coolwarm")# cmap:them mau,imshow:image show: nhận và mảng 2 chiều và biến ns thành ảnh
    plt.colorbar()#them thang mau

    

    plt.xticks(
        range(len(correlation.columns)),
        correlation.columns,  # -> đặt tên các vị trí trên trục x
        rotation=15,#xoay  độ

    )
    plt.yticks(
        range(len(correlation.columns)),
        correlation.columns,

    )
    plt.title("Correlation Heatmap")
    plt.savefig("output/visualizations_reports/heatmap.png")
    plt.close()