import pandas as pd

def test_cleaned_dataset_exists():
    df = pd.read_csv(r"C:\Users\KIIT\Desktop\Car_Manufacturing_Project\Car_Manufacturing_Project\data\cleaned\car_manufacturing_cleaned.csv")
    assert len(df) > 0


def test_required_columns():
    df = pd.read_csv( r"C:\Users\KIIT\Desktop\Car_Manufacturing_Project\Car_Manufacturing_Project\data\cleaned\car_manufacturing_cleaned.csv")

    expected_columns = [
        "Event_ID",
        "Line",
        "Station",
        "TS",
        "Part_No",
        "Torque_Nm",
        "Temp_C",
        "Defect",
        "VIN",
        "Supplier"
    ]

    for col in expected_columns:
        assert col in df.columns