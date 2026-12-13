

def save_groupby_species(df):

    group=df.groupby("species").mean(numeric_only =True)

    with open ("output/analysis_reports/groupby_species.txt","w",encoding="utf-8") as f:
        f.write("====Trung bình theo loài====\n\n")
        f.write(group.round(2).to_string())
    # return(df.groupby("species").mean(numeric_only=True))

    
