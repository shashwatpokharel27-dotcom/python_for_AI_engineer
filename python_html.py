import pandas as pd

#BASIC READING HTML
'''
html=pd.read_html("https://worldpopulationreview.com/countries")
print(html)
print(type(html))
'''

#ACESSING HTML FROM LOOP
'''
html=pd.read_html("https://www.x-rates.com/table/?from=USD&amount=1")
print(f"There are {len(html)} tables") #esle table kati wota xa , tyo thaha pauxa
#yeha table matra dataframe hunxa so

count = len(html) #esle html ko length thaha pauxa vannu ko matlab 2 lai count ma assign garxa
for i in range(count): 
    df=html[i]
    print(df.head())
'''
'''
yeha range rakhnu parxa natra vane,int object iterable hudaina , esto dekhinxa 
for i in 2: # which makes no sense 
for i in [0, 1] : # esto hunxa range halda , so yo iterable hunxa
''' 

# MATCH HTML
'''
html = pd.read_html("https://www.x-rates.com/table/?from=USD&amount=1",match="Czech Koruna") #yeha match garxa kuna table ma czech xa tyo purai dataframe ma convert garera html ma assign garxa
print(html)
'''

# CONVERT DATAFRAME INTO HTML PAGE
'''
html=pd.read_html("https://www.x-rates.com/table/?from=USD&amount=1")
html[0].to_html("demo.html")
print("the html file has been saved as demo.html")
'''
