

import pandas as pd
from pathlib import Path

COLUMNS=[
    "sepal_length",
    "sepal_width",
    "petal_length",
    "petal_width",
    "species"
]

def load_iris():
    project_root=Path(__file__).resolve().parent.parent
    file_path=project_root /"data"/"bezdekIris.data"
    return pd.read_csv(file_path,
        header=None,names=COLUMNS)