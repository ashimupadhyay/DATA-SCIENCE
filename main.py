#data visualixation using pandas matplotlib seaborn
import pandas as pd
#proess of tpday project
#1 load data usig panda
#2. clean the data
#3 analysis the data
#4 graph ->isuwalixation 
#5 report generate graph using fpdf2
import matplotlib.pyplot as plt
import seaborn as sns
# pip install fpdf2
#import fpdf2 as FPDF
#data load and cleaning
#try and catch
print("1.....................cleaning data....................")
try:
    df=pd.read_csv("titanic.csv")
    print("Data loaded successfully")
    print(df.head)#.columns for headings
except FileNotFoundError:
    print("not found")
    exit()

#data cleaning
if "AGE" in df.columns:
    #medium of the age
    df ['AGE'] = df['AGE'].fillna(df["AGE"].median())
    
print(" data cleaned successfully")
print
#perform statistical analyiss

print("perform statistical analyiss")
#gender overall survival rate ,perventage, class
overall_survival_rate=df['Survived'].mean()*100
survival_by_gender=df.groupby('Sex')['Survived'].mean()*100 #male ,female -> percentage
survival_by_class=df.groupby('Pclass')['Survived'].mean()*100 
#print
print(f'overall survived rate\n : {overall_survival_rate:.2f}')
print(f"\n survival rate by gender\n {survival_by_gender}")
print(f"\n survival rate by class\n {survival_by_class}")


#plotting
print("3 . plotting the graph using metaplot and seaborn")
#sns
sns.set_theme(style="whitegrid")
#barchart
plt.figure(figsize=(8,6))
sns.barplot(x=survival_by_class.index,y=survival_by_class.values,palette="coolwarm")
plt.title("graph1 : survival rate by class")
plt.ylabel("survived by %")
plt.ylim(0,100)
plt.savefig("graph.png")
plt.close()


#show the age survival rate using histogram
plt.figure(figsize=(8,6))
sns.histplot(data=df, x="Age",hue="Survived",kde=True,palette="Set2",multiple="stack",bins=30)
plt.title("graph2 : Age survival rate ")
plt.xlabel("Age")
plt.legend(title="Survived", labels=["Yes","No"])
plt.savefig("graph2.png")
plt.close()


#scattterplot
#show the age survival rate using histogram
plt.figure(figsize=(8,6))
sns.scatterplot(data=df, x="Age",y="Fare",hue="Survived",palette="Set2",alpha=0.7)
plt.title("graph3 : Age survival rate ")
plt.xlabel("Age")
plt.ylabel("Fare")
plt.ylim(0,300)
plt.legend(title="Survived", labels=["Dies","Survived"])
plt.savefig("graph3.png")
plt.close()

