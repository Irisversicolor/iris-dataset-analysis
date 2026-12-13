
from io import StringIO

def save_overview(df):

    butter= StringIO()
    df.info(buf=butter)

    with open ("output/analysis_reports/overview.txt","w",encoding="utf-8") as f:
        f.write("Tổng quan dữ liệu\n\n")
        f.write(butter.getvalue())
        f.write(df.head().to_string())

    # return(
    #     df.head(),#mặc định 5 dòng đầu
    #     df.shape,
    #     df.columns,
    #     df.info()
    # )

