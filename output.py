import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns

# Load processed dataset
def load_data(output_path):
    df = pd.read_csv(output_path)
    return df
def dataset_info(df):
    print("Dataset shape:", df.shape) 
    print("\nData Types:\n", df.dtypes)
    print("\nClass distribution:\n", df["lung_cancer"].value_counts)
    return df

#Histogram of Age Distribution
def plot_age_distribution(df):
    plt.figure(figsize=(8,5))
    sns.histplot(df["age"], bins=20, kde=True) 
    plt.title("Age Distribution")
    plt.show() 

#Chart of Gender Distribution
def plot_gender_distribution(df):
    plt.figure(figsize=(6,4))
    sns.countplot(x="gender", data=df) 
    plt.title("Gender Distribution") 
    plt.show()

#Chart of Gender Distribution
def plot_lung_cancer_distribution(df):
    plt.figure(figsize=(6,4))
    sns.countplot(x="lung_cancer", data=df) 
    plt.title("Lung Cancer Cases")
    plt.show()

#Barchart of Smoking vs Lung Cancer
def plot_smoking_vs_cancer(df):
    plt.figure(figsize=(6,4))
    sns.countplot(x="smoking", hue="lung_cancer", data=df) 
    plt.title("Smoking vs Lung Cancer")
    plt.show() 

#Barchart of Alcohol vs Lung Cancer
def plot_alcohol_vs_cancer(df):
    plt.figure(figsize=(6,4))
    sns.countplot(x="alcohol_consuming", hue="lung_cancer", data=df) 
    plt.title("Alcohol vs Lung Cancer")
    plt.show()

#heatmap for data visualization
def plot_heatmap(df):
    df_corr = df.copy()
    plt.figure(figsize=(12,8))
    sns.heatmap(df_corr.corr(), annot=True, cmap="coolwarm", fmt=".2f") 
    plt.title("Correlation Heatmap")
    plt.show()

def run_output(file_path):


    df = load_data(file_path)

    dataset_info(df)

    plot_age_distribution(df)

    plot_gender_distribution(df)

    plot_lung_cancer_distribution(df)

    plot_smoking_vs_cancer(df)

    plot_alcohol_vs_cancer(df)

    plot_heatmap(df)

    return df

if __name__ == "__main__":
    
    output_path = "C:\\Users\\Aarti\\Documents\\htmlfolder\\cancer-\\processed_dataset.csv"
    processed_df = run_output(output_path)
