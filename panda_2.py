import pandas as pd
from io import StringIO

#READING CSV FILE

'''
df = pd.read_csv('mercedesbenz.csv')
print(df)
print("type:-",type(df))
print("---------------------------------------------\n----------------------\n-------------------------------")
print(df.head())
print("---------------------------------------------\n----------------------\n-------------------------------")
print(df.tail())
'''

'''
df=pd.read_csv('mercedesbenz.csv',usecols=['X0','X1','X2','X3'])
print(df.head())
'''

# CREATION OF FILE
'''
#String creation
data=('col1,col2,col3\n'
      'a,b,c\n'
      'x,y,z\n')
print(data)
print(type(data))

memory_file = StringIO(data) #in memory file format object vannale virtual file that exists only in your computer's RAM (memory)
#instead of creating physical memory to be read in panda 


df=pd.read_csv(memory_file) #read csv file from virtual memory and store in df
print(df)

df.to_csv('text.csv',index=False)
print("file has been created")

'''

#PRACTICE OF ABOVE

#creation of string
'''
str=('Name,Age,Marks,Section\n'
     'shashwat,24,92,B \n'
     'Ram,24,91,B \n'
     'Chandan,23,95,A \n'
     'Neha,20,98,A \n')
print(str)

print(type(str))

#Creation of memory file format

v_file=StringIO(str) #File creation in virtual memory

df=pd.read_csv(v_file) #read file and store in df
print(df)

df.to_csv('practice.csv') #creation of physixal csv file

print("information:",df.info())
'''
#IS NULL,SUM
'''
data=('Name,Sex,Age,Nationality\n'
      'raman,m,23\n'
      'srihari,f,32,indian \n'
      'None,f,43,srilankan\n'
      'np.nan,m,53,bangladeshi\n'
      'charles,m,None,usa\n'
      'morica,f,43 \n')
print (data)
'''
'''
str_file=StringIO(data)
df=pd.read_csv(str_file)

print(df)

print(df.isnull()) # null vaeko row ma true ra aru ma false dekhauxa 
print(df.isnull().sum()) #sum garera dekhauxa ki kun column ma kati wota null xa vanera 
'''
#INDEXING
'''
print(df['Name'][1])
print(df.loc[1:3,'Name':'Nationality'])
print(df.iloc[1:4,2:5])
print("information:",df.info())
'''
#DATATYPE
'''
df=pd.read_csv(StringIO(data),dtype={'Name':str,'Sex':str,'Age':float,'Nationality':str})

print(df)
print(df.dtypes)
'''

#INDEX_COL
'''
df=pd.read_csv(StringIO(data))
print("without index_col")
print(df)
'''
# normally indexing chai by default niskeko ,row wala o,1,2,3 jasta le garthyo
'''
pf=pd.read_csv(StringIO(data),index_col=0) #yeha index column 0 ma vaeko 'name ' column vayo ra name ko data haru le row indexing garxa

print("with index_col")
print(pf)

cf=pd.read_csv(StringIO(data),index_col=1) # yeha index column 1 ma vaeko 'sex column vayo ra eslai refrence manera aru data ra column banxa

print("with index_col=1 \n", cf)

cf=pd.read_csv(StringIO(data),index_col=2) #same mathi ko jastai
print(cf)

ef=pd.read_csv(StringIO(data),index_col='Sex') #yeha sidhai directly column name lekhiyeko xa
int(ef)
'''
'''
url='https://www.bls.gov/cpi/data/cu.item'
df=pd.read_csv(url,sep='\t')    
print(df)
'''