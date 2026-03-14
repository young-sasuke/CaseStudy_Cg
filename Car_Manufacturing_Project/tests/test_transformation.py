import pandas as pd

def test_oee_values():
    df = pd.read_csv(r"C:\Users\KIIT\Desktop\Car_Manufacturing_Project\Car_Manufacturing_Project\data\transformed\oee_metrics.csv")

    assert (df["OEE"] >= 0).all()
    assert (df["OEE"] <= 1).all()


def test_fpy_values():
    df = pd.read_csv(r"C:\Users\KIIT\Desktop\Car_Manufacturing_Project\Car_Manufacturing_Project\data\transformed\fpy_metrics.csv")

    assert (df["FPY"] >= 0).all()
    assert (df["FPY"] <= 1).all()