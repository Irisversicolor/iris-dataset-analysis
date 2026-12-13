


def save_statistics(df):
    # print("done")

    with open("output/analysis_reports/statistics.txt","w",encoding="utf-8")  as f:
        cols = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
        f.write("THỐNG KÊ MÔ TẢ CÁC THUỘC TÍNH\n\n")
        f.write(df[cols].describe().round(2).to_string() + "\n\n")

        f.write("PHÂN BỐ SỐ LƯỢNG CÁC LOÀI\n\n")
        f.write(df["species"].value_counts().to_string())
    # return(
    #     df["sepal_length"].describe(), #gom nhiều thống kê lại một lần
    #     df["species"].value_counts()   #đếm số lượng từng loại hoa
        
    # )
