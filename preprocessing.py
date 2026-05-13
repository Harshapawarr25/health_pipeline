import pandas as pd
from sklearn.preprocessing import LabelEncoder # Load dataset



def load_data(file_path):
    df = pd.read_csv(file_path)
    return df

def view_data(df):

    print(df.head())
    print(df.info())
    print(df.describe(include="all"))
    print("\nMissing values per column:\n", df.isnull().sum())
    return df

def preprocesses(df):

    df = df.dropna()
    #clean column 
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    #deletes gender and age column
    binary_cols = df.columns.drop(["gender","age","lung_cancer"]) 

    #converts col into yes:1 and no:0
    for col in binary_cols:
        df[col] = df[col].map({"Yes": 1, "No": 0}) 


    #converts gender into M:1 and F:0
    label_enc = LabelEncoder()
    df["gender"] = label_enc.fit_transform(df["gender"])
    df["lung_cancer"] = df["lung_cancer"].map({"YES": 1, "NO": 0})

    return df

def save_data(df):
    df.to_csv("C:\\Users\\Aarti\\Documents\\htmlfolder\\cancer-\\processed_dataset.csv", index=False)
    print("Processes dataframe saved")
    return df

def data_preprocessing_pipeline(file_path):
    

    df = load_data(file_path)
    df = view_data(df)
    df = preprocesses(df)
    df = save_data(df)
    return (df)

  

if __name__ == "__main__":
    file_path = ("C:\\Users\\Aarti\\Documents\\htmlfolder\\cancer-\\dataseter (1).csv" )
    preprocessed_df = data_preprocessing_pipeline(file_path)