import pandas as pd
import requests

def getData(file):
    data = pd.read_csv(file)
    return data

df = getData("E:\customer_master.csv")
print(df.head())

def add(a,b):
    return a+b
# payload = {'first name':'Rohith','Last Name':'Kumar'}
# response_put = requests.put("https://httpbin.org/anything",data= payload)
# print(response_put.json())
