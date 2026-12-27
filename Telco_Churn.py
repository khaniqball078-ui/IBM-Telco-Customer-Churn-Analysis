# =========================================
# IBM Telco Customer Churn Analysis
# Author: Abdullah Khan
# Description: Exploratory Data Analysis using Pandas

# IMPORTING THE DATASETS AND REQUIRED LIBRARIES
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

# Display Setting
pd.set_option('Display.max_columns',  None)

#Visualization setting
sns.set_style('whitegrid')


Dats = pd.read_csv(r"C:\Users\Abdullah\Favorites\Downloads\d4214a6225cded7cb74ecffe5debd63e.csv")

print(Dats)
print(Dats.head())
print(Dats.tail())

print(Dats.shape)
print(Dats.columns)
print(Dats.info())
print(Dats.describe())
print(Dats.describe(include= 'all'))
print(Dats.nunique())
print(Dats.isnull())
print(Dats.duplicated().sum())



print(Dats.isnull().sum())

print(Dats.columns)

print(Dats.nunique())

print(Dats.info())

print(Dats['Churn'].count())

print(Dats['customerID'].nunique())



print(Dats['customerID'].value_counts().sum())

print(Dats.columns.value_counts().sum())



print(Dats.select_dtypes('number').shape[1])
print(Dats.select_dtypes('object').shape[1])


print(Dats['TotalCharges'].info())

Dats['TotalCharges'] = pd.to_numeric(Dats['TotalCharges'], errors= 'coerce')

print(Dats['TotalCharges'].dtype)
print(Dats['TotalCharges'].info())






print(F"The Percentage of missing values in each column")
print(Dats.isnull().sum() / len(Dats))
print(Dats['TotalCharges'].isnull().sum())

Dats['TotalCharges'] = Dats['TotalCharges'].interpolate()

print(Dats['TotalCharges'])
print(Dats['TotalCharges'].isnull().sum())



print(Dats['customerID'].duplicated().sum())

sat = Dats.apply(lambda x: x.str.strip() if x.dtype == 'object' else x)

print(sat)




# Dats['TotalCharges'].plot(kind= 'box', color = 'blue')
# plt.title("The Total Charges Box Plot")
# plt.show()

# Dats['MonthlyCharges'].plot(kind='box', color= 'green')
# plt.title('Monthly Charges Box Plot')
# plt.show()

# Dats['tenure'].plot(kind='box', color= 'red')
# plt.title('The Tenure Box Plot')
# plt.show()
print(Dats['customerID'].value_counts().sum())


sad = Dats['Churn'].value_counts()
print(sad)

sa = Dats['Churn'].value_counts()/ len(Dats) * 100
print(sa)

gends = Dats.groupby('Churn')['gender'].value_counts(normalize= True) / len(Dats) * 100

print(gends)

sen = Dats.groupby('SeniorCitizen')['Churn'].value_counts() / len(Dats) * 100
print(sen)

deps = Dats.groupby('Dependents')['Churn'].value_counts() / len(Dats) * 100
print(deps)

print(Dats.columns)

pays = Dats.groupby('PaymentMethod')['Churn'].value_counts() / len(Dats) * 100
print(pays)

# ser = Dats.groupby('InternetService')['Churn'].value_counts() / len(Dats) * 100
# print(ser)

# ten = Dats.groupby('tenure')['Churn'].value_counts() / len(Dats) * 100
# print(ten)

mon_charge = Dats.groupby('Churn')['MonthlyCharges'].mean()
print(mon_charge)


tot_Charge = Dats.groupby('Churn')['TotalCharges'].mean()
print(tot_Charge)


Dats.to_csv('Cleaned_Telco.csv', index= False)

ta = Dats['customerID'].value_counts().sum()
# sns.countplot(x= 'Churn', data= Dats, hue= 'gender', palette= 'cool')
# plt.show()

# Dats['Churn'].value_counts().plot(kind= 'pie',autopct = '%1.1f%%', colors = ['red', 'blue'])
# plt.title("The Pie Chart of churn percenatge")
# plt.show()


# sns.countplot(x= 'Churn', data= Dats, hue= 'gender', palette= 'cool')
# plt.show()
# sns.countplot(x= 'gender', hue= 'Churn', data= Dats, palette= 'cool')
# plt.title('Gender vs Churn')

# plt.show()


# sns.countplot(x= 'Contract', hue= 'Churn', data= Dats, palette= 'cool')
# plt.show()

# sns.countplot(x= 'PaymentMethod', hue= 'Churn', data= Dats, palette= 'cool')
# plt.show()



# sns.countplot(x= 'InternetService', hue= 'Churn', data= Dats, palette= 'cool')
# plt.title('Grouped Bar Chart of InternetService vs Churn')
# plt.show()

# sns.histplot(x='MonthlyCharges', data= Dats, color= 'green', kde= True)
# plt.title('Distribution of Monthly Charges')
# plt.show()

# sns.boxplot(x= "Churn", y= 'MonthlyCharges', data= Dats, palette= 'cool')
# plt.title('Monthly Charges and Churn Rate')
# plt.show()

# sns.histplot(x= 'tenure', data= Dats, color= 'blue', kde= True)
# plt.title('Distribution of tenure')
# plt.show()

# sns.boxplot(x= 'Churn', y= 'tenure', data= Dats, palette= 'cool')
# plt.title('Churn vs Tenure')
# plt.show()

# sar = Dats[['tenure', 'MonthlyCharges', 'TotalCharges']].corr()
# sns.heatmap(sar,annot= True, cmap= 'cool')
# plt.tight_layout()
# plt.show()


# sns.countplot(x= 'TechSupport', hue= 'Churn', data= Dats, palette= 'cool')
# plt.title('TechSupport and Churn')
# plt.tight_layout()
# plt.show()

# print(Dats['tenure'])

bin = [-1, 12, 24, 48, 72]
label = ('0-12 months', '13-24 months', '25-48 months', '49-72 months')


Dats['tenure_group'] = pd.cut(Dats['tenure'], bins= bin, labels= label)
print(Dats)
print(Dats.columns)

sats = Dats.groupby('tenure_group')['Churn'].value_counts() / len(Dats) * 100
print(sats)


med = Dats['MonthlyCharges'].median()
print(med)
custo = Dats['MonthlyCharges'] > med
print(custo)


Dats['Spending'] = Dats['MonthlyCharges'].apply(lambda x: 'High' if x> med else 'low')

print(Dats['Spending'])

spends = Dats.groupby('Spending')['Churn'].value_counts() / len(Dats) * 100
print(spends)



sed = Dats['tenure'].median()
print(sed)
Dats['Customer_Term'] = Dats['tenure'].apply(lambda x: 'Long_Term' if x > sed else 'Short_Term')

print(Dats['Customer_Term'])

Term = Dats.groupby('Customer_Term')['Churn'].value_counts() / len(Dats) * 100

print(Term)



print(Dats['Customer_Term'].value_counts())
print(Dats['Spending'].value_counts())




gends1 = Dats.groupby('gender')['Churn'].value_counts() / len(Dats) * 100
print(gends1)