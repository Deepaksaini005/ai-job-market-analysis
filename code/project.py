import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv(r'C:\Users\saini\Downloads\archive (1)\ai_job_market_insights.csv')


# data  cleaning and preprocessing and data analysis
print(data.head())
print(data.info())
print(data.describe())
print(data.dropna(inplace=True))
print(data.shape)
print(data['Job_Title'].value_counts().nunique())
print(data["Location"].value_counts())
print(data['Required_Skills'].nunique())
# Remote_Friendly  - Yes for remote jobs, No for on-site jobs [ remote jobe are do work from home jobs ] or   on site jobs are do work from office jobs]
print(data["Job_Growth_Projection"].value_counts())
print(data["Industry"].value_counts())  # IT, Finance, Healthcare, Retail, Manufacturing, Education, Transportation, Energy, Entertainment, Agriculture



# # Data visualization

# # Job Title distribution

plt.figure(figsize=(12, 6))
sns.countplot(x='Job_Title', data=data, order=data['Job_Title'].value_counts().index )
plt.title('Distribution of Job Titles')
plt.xlabel('Job Title')
plt.ylabel('Count')
plt.xticks(rotation=15)
plt.savefig("Distribution of Job Titles")
plt.show()

# Job Data scientist and location 
data_scientist = data[data["Job_Title"] == "Data Scientist"]
top5 = data_scientist["Location"].value_counts().head(5)

c=["#1f77b4","#43E97B","#0072FF","#FF6A00","#9733EE"]

plt.pie(top5, labels=top5.index, autopct="%1.1f%%",startangle=90, colors=c , explode=[0.1 , 0.1,0.1,0,0] )
donut_chart = plt.Circle((0,0), 0.70 , fc = "white" )
fig = plt.gcf()
fig.gca().add_artist(donut_chart)
plt.title("Distribution of Data Scientist Jobs in Top 5 Locations")
plt.savefig("Distribution of Data Scientist Jobs in Top 5 Locations")
plt.show()


# Salary_USD analysis 
plt.figure(figsize=(10,6))
sns.histplot(data['Salary_USD'], kde=True)
plt.title("Distribution of Salary")
plt.savefig("Distribution of Salary")
plt.show()

# Job Title vs Salary
plt.figure(figsize=(12,6))
sns.boxplot(x="Job_Title" , y = "Salary_USD" , data =data , palette="viridis")
plt.title("Job Title vs Salary")
plt.xlabel("Job Title")
plt.ylabel("Salary (USD)")
plt.savefig("Salary (USD)")
plt.xticks(rotation =15)
plt.show()

# Location Analysis
plt.figure(figsize=(12,6))
sns.countplot(x="Location" ,data =data )  # location wise jobs show kr  rha h isme countmeants jobs in these location 
plt.savefig("Location vs job count")
plt.show()


# Location vs Salary
plt.figure(figsize = (12,6))
sns.violinplot(x="Location" , y="Salary_USD" , data =data)
plt.title("Location Vs Salary")
plt.savefig("Location Vs Salary")
plt.show()


# Job Title vs Job_Growth_Projection
plt.figure(figsize=(12,6))
sns.barplot(
    x=data['Job_Title'].value_counts().index,
    y=data['Job_Title'].value_counts().values,
    palette="viridis"
)
plt.title("Distribution of Job Titles", fontsize=14)
plt.xlabel("Job Title")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.savefig("Distribution of Job Titles")
plt.tight_layout()
plt.show()

