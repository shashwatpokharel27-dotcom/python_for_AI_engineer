import pandas as pd
import numpy as np


#CREATING DATAFRAME

arr=np.array([[1,2,3],[2,3,4],[3,4,5],[5,6,7]])
print(arr)

df=pd.DataFrame(data=arr,index=["row 1","row 2","row 3","row 4"],columns=["column 1","column 2","column 3"])
print(df)


'''
a=np.arange(20).reshape(4,5)
print(a)

df=pd.DataFrame(data=np.arange(20).reshape(4,5),index=["row1","row2","row3","row4"],columns=["column1","column2","column3","column4","column5"])
print("Dataframe:",df)
print("head",df.head()) # default first five row shown
print("tail",df.tail()) # default last five row shown

print(df.head(2)) # first 2 row shown
print(df.tail(2)) #last 2 row 

print(df.info())
print(type(df))
'''
#INDEXING
'''
df=pd.DataFrame(data=np.random.randint(6,100,30).reshape(6,5),index=['r1','r2','r3','r4','r5','r6'],columns=['c1','c2','c3','c4','c5'])
print(df)
'''

'''
yeha 6 lower number , 100 higher ra 30 size ho
(6,5) array ho .
'''
#USING COLUMN NAME
'''
print("column 1",df['c1']) #one dimension ma sirf one [] bracket
print("Type single column:",type(df['c1']))

print("column 1, column 2 ,column 3 :\n",df[['c1','c2','c3']]) #2 dimension ma [[]]
print("Type multiple column:",type(df[['c1','c2','c3']]))
'''

#USING .loc[] 
'''
print(df.loc['r1'])
print(df.loc['r1','c1']) # yeha row ko r1 ra column ko c1 ko common element select garxa
print(df.loc[['r1','r2','r3']]) #double [] means multiple row
print(df.loc['r1',['c1','c2','c3']]) #yeha c1,c2,c3 ra r1 ko common element select , tyo vaneko r1 ko element c3 samma
print(df.loc['r1':'r4']) #from r1 to r4
print(df.loc['r1':'r3','c1']) #yeha row r1 dekhi r3 samma , ra column 1st

#let(a,b) xa vane jahele pani , a le row lai represent garxa ani b le column lai)

# yeha : esle kunai pani row ya column ko range vanxa,let(a:c,b:d) xa
#vane row a dekhi c samma acess , column ma b dekhi d samma
'''

#USING .iloc[]
'''
print(df.iloc[1:3,2:4]) #yeha row 1 index dekhi 3 samma(i.e 1,2) and column 2 dekhi 4 samma(i.e 2,3)
print(df.iloc[:,2:5]) #yeha all row ra 2,3,4 index column
#note:iloc means index location

print(df.iloc[::2,2:5]) #yeha :: vannale spacing between elements
#yeha row first dekhi 2 step hudai last samma , column 2 dekhi 5 samma
print(df.iloc[1::3,2:4]) #yeha row 1 index dekhi suru ani 3 step  hudai last samma 
print(df.iloc[::-1,1:4]) #yeha row pura reverse hunxa
print(df.iloc[::-2,1:4]) #yeha row pura reverse but 2 step le
#-1 vaneko last index , -2 vaneko second last index 
print(df.iloc[-1:,2:4]) #yo vaneko row -1(last) dekhi end samma , vannale last matra aune vayo
print(df.iloc[:-1,2:4]) #yo vaneko beginning dekhi -1(last) samma , vannale last vahek sabai aune vayo
#same esai gari -2 ,-3 
'''

'''
dt=[[1,2,3],[2,3,4],[4,5,6],[9,0,1]]
df=pd.DataFrame(data=np.array(dt),index=['r0','r1','r2','r3'],columns=['c0','c1','c2'])
print(df)

'''
'''
#convert dataframe into arrays
print(df.values) 
print(df.iloc[1:4,0:3].values)
print(df.loc['r1':'r4','c0':'c3'].values)
#note:jun pani dataframe .values halne bitikai array banxa
'''

#BASIC OPERATION
#CREATING DATAFRAME WITH DATA
'''
df=pd.DataFrame({'name':['ram','shyam','hari'],
                 'age':[12,23,32],
                 'marks':[32,65,43]})
print(df)
'''
'''
df=pd.DataFrame({'name':['hari','shyam','ram','krish','tom','kres'],
                 'age':[21,32,None,21,43,54],
                 'J_date':['2017-08-23','2023-04-12','2021-03-11',None,None,'2015-03-21']
                 })

print(df)
'''
#ISNULL
'''
print(df.isnull()) #esto garda tehi true ra false auxa ,null vaeko matra true auxa
print(df.isnull().sum()) #esto garda sum garera kun column ma kati wota null xa tyo dekhauxa
'''
'''
print(df['age']>40) #yeha comaprison hunxa , so true ,false ma ans aunxa
print(df[df['age']>40]) #yeha true vaeko data nai dekhauxa
'''
#UNIQUE
'''
df=pd.DataFrame({'c1':['a','b','c','a','d','c'],
                'c2':[1,2,3,4,1,4],
                'c3':['sue','poe','ren','poe','ran','poe']})

print(df)

print(df['c1'].unique()) #yeha unique elements matra auxa , repeating lai 1st ma aune matra rahanxa

print(df['c1'].value_counts())

print(df['c2'].unique())
print(df['c2'].value_counts())

print(df['c3'].unique())
print(df['c3'].value_counts())
'''
