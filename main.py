import pandas as pd
import requests
data = pd.read_csv("E:\customer_master.csv")

print(data.head(6))

# payload = {'first name':'Rohith','Last Name':'Kumar'}
# response_put = requests.put("https://httpbin.org/anything",data= payload)
# print(response_put.json())
