



def save_correlation(df):
    cor=df.corr(numeric_only=True)

    with open("output/analysis_reports/correlation.txt","w",encoding="utf-8") as f:
        f.write("Ma trận tương quan\n\n")
        f.write(cor.to_string())

