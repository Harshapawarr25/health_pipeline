import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns

# Load CSV file
def load_file(filepath):
    data = pd.read_csv(filepath) 
    return data
#Data Vizualisation of age 
def age_visualisation(data):
    sns.scatterplot(data['AGE'], color = 'r',)
    plt.title("Histogram") 
    plt.xlabel("Age")
    plt.ylabel("Frequency") 
    plt.show()

def chart_pipeline(filepath):
    data = load_file(filepath)
    data = age_visualisation(data)
    return data
if __name__ == "__main__":
    filepath =  "C:\\Users\\Aarti\\Documents\\htmlfolder\\cancer-\\dataseter (1).csv"
    chart = chart_pipeline(filepath)