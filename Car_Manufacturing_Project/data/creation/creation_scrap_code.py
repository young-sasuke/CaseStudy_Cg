import pandas as pd
scrap_master = pd.DataFrame({
    "Scrap_Code":["S01","S02","S03","S04","S05"],
    "Scrap_Reason":[
        "Dimensional Defect",
        "Surface Damage",
        "Material Failure",
        "Assembly Error",
        "Electrical Fault"
    ]
})

scrap_master.to_csv(r"C:\Users\KIIT\Desktop\Car_Manufacturing_Project\data\raw\scrap_master.csv",index=False)