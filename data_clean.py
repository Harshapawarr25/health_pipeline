import pandas as pd 
import warnings


warnings.filterwarnings('ignore')
# Load data 
def  load_raw_data(df):
    df=pd.read_csv("C:\\Users\\Aarti\\Documents\\htmlfolder\\cancer-\\dataseter (1).csv") 
    return(df)

def  view_raw_data(df):
    print('Head: ')
    #First five dataset
    print(df.head(5)) 

    print('Tail: ')
    #Last five dataset
    print(df.tail(5))
    print('info:')
    print(df.info())

    return df

def analyze_data(df):
    print("counting unique values for each features: ") 
    print(df.nunique())
    #find percentage of missing value
    print("total missing values for each field: ") 
    print(df.isnull().sum())
    print("missings values in perc:\n")
    print((df.isnull().sum() / len(df)) * 100)
    return df

def run_clean_pipeline():

    file_path = (
        "C:\\Users\\Aarti\\Documents\\htmlfolder\\cancer-\\dataseter (1).csv"
    )

    df = load_raw_data(file_path)
    df = view_raw_data(df)
    df = analyze_data(df)
    return df



if __name__ == "__main__":

    processed_df = run_clean_pipeline()