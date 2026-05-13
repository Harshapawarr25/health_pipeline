from data_clean import run_clean_pipeline
from preprocessing import data_preprocessing_pipeline
from output import run_output
from chart import chart_pipeline


def run_main_pipeline():

    df = run_clean_pipeline()

    df = data_preprocessing_pipeline(file_path)

    df = run_output(output_path)

    df = chart_pipeline(file_path)

    return df


if __name__ == "__main__":
    file_path = ("C:\\Users\\Aarti\\Documents\\htmlfolder\\cancer-\\dataseter (1).csv" )
    output_path = ("C:\\Users\\Aarti\\Documents\\htmlfolder\\cancer-\\processed_dataset.csv")
    processed_df = run_main_pipeline()

    print("\nPIPELINE COMPLETED\n")