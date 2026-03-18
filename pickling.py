import seaborn as sns

#LOAD SAMPLE DATASET
'''
df=sns.load_dataset('tips') #tip variable ya keyword hoina so quotes vitra rakhnu parxa
print(df.head())
'''
'''
 This code loads a sample dataset from the Seaborn library for data analysis and visualization.
 sns is the conventional alias (short name) for seaborn
 load_dataset() is a function that downloads sample datasets
 The "tips" dataset contains information about restaurant tips and is commonly used for data analysis practice.
'''

#CREATE & WRITE PKL FILE
'''
import pickle
filename = 'file.pkl' 
pickle.dump(df,open(filename,'wb')) # wb ma esari quotes rakhenau vane, yo variable hunxa , jaba ki yo string ho
'''
'''
'wb' is a string that specifies the file mode for opening the file. 
'w' - Write Mode
'b' - Binary Mode

These are all string literals for file modes
open('file.txt', 'r')     Read text mode
open('file.txt', 'w')      Write text mode  
open('file.pkl', 'rb')     Read binary mode
open('file.pkl', 'wb')     Write binary mode ✅
'''

# R-W OPERATION USING DATASET
'''
cf =sns.load_dataset('planets')
print(cf.tail())

import pickle as pk
pk.dump(cf,open('planet.pkl','wb'))

resturant = pk.load(open('file.pkl','rb'))
print(resturant)
'''

#USING USERDEFINED DATA
'''
import pickle as pk
data={'name':'shashwat','age':'24','class':'2'}
pk.dump(data,open('dictionary.pkl','wb'))

redata=pk.load(open('dictionary.pkl','rb'))
print(redata)

set={1,2,3,4,5}
pk.dump(set,open('set.pkl','wb'))

reset=pk.load(open('set.pkl','rb'))
print(reset)
'''



