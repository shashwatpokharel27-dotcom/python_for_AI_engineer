import pandas as pd
#READING XML FILE
'''
xml= pd.read_xml('data.xml')
print(xml)
'''

#READING FROM XML STRING
'''
xml_string= '''
# <data>
#     <row>
#         <name>John</name>
#         <age>25</age>
#         <city>New York</city>
#     </row>
#     <row>
#         <name>Alice</name>
#         <age>30</age>
#         <city>London</city>
#     </row>
#     <row>
#         <name>Bob</name>
#         <age>35</age>
#         <city>Tokyo</city>
#     </row>
# </data>
'''
#Note kehi lai pani string ma convert garna , three quotes use garne

df=pd.read_xml(xml_string) #yeha quotes hudaina, quotes sirf name ma dihithyo , quotes hune bitikai file name hunxa
print(df)
'''

#READING FROM FILE 
'''
ef=pd.read_xml('data.xml')
print("printing data from data.xml:\n",ef)
df=pd.read_xml('products .xml')
print("printing data from products.xml:\n",df)
'''


# from io import StringIO

# # XML with data at multiple levels
# multi_level_xml = '''
# <organization>
#     <company id="1" industry="Tech">
#         <departments>
#             <department name="IT" budget="1000000">
#                 <employees>
#                     <employee>
#                         <name>John</name>
#                         <position>Developer</position>
#                     </employee>
#                 </employees>
#             </department>
#             <department name="HR" budget="500000">
#                 <employees>
#                     <employee>
#                         <name>Alice</name>
#                         <position>Manager</position>
#                     </employee>
#                 </employees>
#             </department>
#         </departments>
#     </company>
# </organization>
# '''

# print("Different levels that work:")

# # Department level (has attributes + structure)
# df_dept = pd.read_xml(multi_level_xml, xpath='.//department') #XPath stands for XML Path Language.
# print("Department level:")
# print(df_dept)

# # Employee level (has data structure)
# df_emp = pd.read_xml(multi_level_xml, xpath='.//employee')
# print("\nEmployee level:")
# print(df_emp)

# # Company level (has attributes)
# df_comp = pd.read_xml(multi_level_xml, xpath='.//company')
# print("\nCompany level:")
# print(df_comp)

'''
 FutureWarning: Passing literal xml to 'read_xml' is deprecated and will be removed in a future version. To read from a literal string, wrap it in a 'StringIO' object.
  df_comp = pd.read_xml(multi_level_xml, xpath='.//company')

aehele chaliraheko xa ,but future ma na chalna sakxa ,
so StringIo use garera string lai wrap garera matra dataframe ma convert garnu

df_dept = pd.read_xml(StringIO(multi_level_xml), xpath='.//department')
df_emp = pd.read_xml(StringIO(multi_level_xml), xpath='.//employee')
df_comp = pd.read_xml(StringIO(multi_level_xml), xpath='.//company')


yeha .//department vaneko , department tag vitra raheko sabai data 
.//company vaneo, company tag vitra

<department name="IT" budget="1000000"> lai esari pani lekhna milxa 

<department>
            <name>"IT"</name> 
            <budget>"1000000"</budget>
</department>

xml ma aru kehi hoina ,je pani lai tag banauna milxa ra tyo vitra aru sub tag banauna milxa 
ra kun kun tag ma ke ke data halne tyo afno decison ho , bas tag open xa vane close garnu 
yedi open close xaina vane ,eutai bracket vitra nai sabai halidine , mathi jasto
'''
# DECODING
'''
Decoding .//employee XPath

. (Dot) -"start from the current node" 
// means "look everywhere below this point"
employee is the element name we're searching for

'''

'''
/ - Child Selector
/company/employees/employee
(yeha chai company ko employess ko employee lai select garxa) 

// - Descendant Selector

//employee

(yeha jati pani emplyee tag xa , teslai select garxa,mathi chai tyo company) , employees vitra raheko employee tag select garxa

@ - Attribute Selector
//employee[@id]
//employee[@department="IT"]
(yeha employee tag lai ta select ta garxa , tara @ ko karan le id ra it vaeko tag matra select garxa)

[] - Predicate (Filter)
//employee[1]                    # First employee
//employee[last()]               # Last employee  
//employee[position() < 3]       # First two employees
//employee[age > 30]             # Employees with age > 30

(yesle same array indexing ko kaam garxa)

'''
import pandas as pd
from io import StringIO

# XML with data at multiple levels
multi_level_xml = '''
<organization>
    <company id="1" industry="Tech">
        <departments>
            <department name="IT" budget="1000000">
                <employees>
                    <employee id="101" status="active">
                        <name>John</name>
                        <position>Developer</position>
                        <salary>75000</salary>
                    </employee>
                    <employee id="102" status="active">
                        <name>Mike</name>
                        <position>Designer</position>
                        <salary>70000</salary>
                    </employee>
                </employees>
            </department>
            <department name="HR" budget="500000">
                <employees>
                    <employee id="201" status="active">
                        <name>Alice</name>
                        <position>Manager</position>
                        <salary>65000</salary>
                    </employee>
                    <employee id="202" status="inactive">
                        <name>Sarah</name>
                        <position>Recruiter</position>
                        <salary>60000</salary>
                    </employee>
                </employees>
            </department>
        </departments>
    </company>
</organization>
'''

print("=" * 60) # yesle ============== 60 times garera euta line banauxa

# 1. / - Direct child
print("\n1. / - DIRECT CHILD")
df1 = pd.read_xml(StringIO(multi_level_xml), xpath='/organization/company')
print("'/organization/company' - Direct child of organization:")
print(df1)

# 2. // - Any descendant  
print("\n2. // - ANY DESCENDANT")
df2 = pd.read_xml(StringIO(multi_level_xml), xpath='//employee')
print("'//employee' - Any employee at any level:")
print(df2)

# 3. @ - Attribute
print("\n3. @ - ATTRIBUTE SELECTOR")
df3 = pd.read_xml(StringIO(multi_level_xml), xpath='//employee[@id]')
print("'//employee[@id]' - Employees with id attribute:")
print(df3)

# 4. [] - Filter/Predicate
print("\n4. [] - FILTER/PREDICATE")
df4 = pd.read_xml(StringIO(multi_level_xml), xpath='//employee[salary > 70000]')
print("'//employee[salary > 70000]' - High salary employees:")
print(df4)

#yeha salary 7000 vanda jyada hune ko select garxa

df4b = pd.read_xml(StringIO(multi_level_xml), xpath='//employee[1]')
print("\n'//employee[1]' - First employee:")
print(df4b)

#yeha pratek employees tag vitra ko 1st employee tag lai select garxa

