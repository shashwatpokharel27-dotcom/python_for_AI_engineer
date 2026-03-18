import numpy as np
import matplotlib.pyplot as plt

'''
All matplotlib plots need data in list-like structures, i.e. python list
,numpy arrays,tuples,Pandas series
'''

#value of x and y

x=np.arange(10,20)
y=np.arange(11,21)


#SCATTER

''''
np.arange(11,21) le 12 dekhi 20 samma ko value haru ascending ma arrange garera
dinxa.
'''
'''
plt.scatter(x,y,c='g')

plt.show()

'''
'''
scatter vanna le rice scatter vayo vanxa ni testai dot haru scatter hune
plot vaneko connected lines ho .
yeha c='g' vaneko color green vaneko ho.
'''
#PLOT
'''
plt.plot(x,y,c='r')
plt.xlabel('x-axis')
plt.ylabel('y_axis')
plt.title('Graph')
plt.savefig('test.png')
plt.show()
'''

'''
plt.xlabel vaneko x-axis ma label lekhnu ho ,plt.ylabel vaneko y-axis ma label gareko
plt.title vaneko graph ko title.

plt.savefig vanna le yo graph lai save garne , tyo pani test.png ko name ma
'''
#MARKER
'''
plt.scatter(x,y,c='r',marker='*')
plt.plot(x,y,'r*')

plt.show()
'''

'''
mathi scatter ma marker leknu parxa vane , plot ma sidhai
c ra marker na lekhe , eutai gari lekhne ho , color ko mathi marker rakhne 
'''
#LINESTYLE AND WIDTH
'''
plt.plot(x,y,'r*',linestyle='dashed',linewidth=2,markersize=1.2)
plt.show()
'''
'''
here r* means red color with * marker,linestyle means dashed , solid .
'''
#USING EQUATION FOR PLOTTING
x=np.arange(10,20)
y=5*x+10
'''
plt.plot(x,y,'r*--',markersize=2)
plt.show()
'''
#single plot
'''
plt.subplot(1,1,1)
plt.plot(x,y,'r--')
plt.show()
'''
'''
┌─────────────────┐
│                 │
│   SINGLE PLOT   │
│                 │
└─────────────────┘
'''
#Square plot
'''
plt.subplot(2,2,1)
plt.plot(x,y,'g--')

plt.subplot(2,2,2)
plt.plot(x,y,'r*')

plt.subplot(2,2,3)
plt.plot(x,y,'g--')

plt.subplot(2,2,4)
plt.plot(x,y,'g^',linestyle='solid',markersize=4)

plt.show()
'''
'''
mathi square plot ma (2,2)vanna le kati dimension ko 
pura graph ko grid banxa vanne ho ,ani last ko 1,2,3,4
vaneko tyo grid ma tyo graph ko position ho .

(2,2,1) TOP-LEFT     (2,2,2) TOP-RIGHT
┌─────────────────┬─────────────────┐
│       Red       │     Green       │
│     Dashed      │  Stars+Dashed   │
│                 │                 │
├─────────────────┼─────────────────┤
│     Blue        │     Green       │
│    Circles      │    Circles      │
│    (2,2,3)      │    (2,2,4)      │
└─────────────────┴─────────────────┘
'''
'''
plt.subplot(1,2,2) #1 rows 2 column
plt.plot(x,y,'r*')
plt.subplot(1,2,1)
plt.plot(x,y,'go')
plt.show()
'''
'''
┌─────────────────┬─────────────────┐
│   Left Plot     │   Right Plot    │
│   (1,2,1)       │   (1,2,2)       │
└─────────────────┴─────────────────┘
'''

'''
subplot vanna le plot haru ma  sobplot ho
'''
'''
x=np.arange(0,np.pi,0.1)
y=np.sin(x)

plt.plot(x,y,'ro',linestyle='solid',linewidth=3,markersize=6)
plt.show()
'''
'''
yeha 0 dekhi start hunxa ra np.pi samma pugxa , tyo pani 0.1 ko difference ma

'''
#SINE AND COSINE GRAPH
'''
x=np.arange(0,5*np.pi,0.1)
y_sin=np.sin(x)
y_cos=np.cos(x)

plt.subplot(2,1,1)
plt.plot(x,y_sin,'r*',linestyle='solid')

plt.subplot(2,1,2)
plt.plot(x,y_cos,'b*',linestyle='solid')

plt.show()
'''
#BAR


#SINGLE BAR
'''
a=[1,2,3,4]
b=[3,4,5,6]

plt.bar(a,b,color='r')
plt.show()

'''
#subplot bar

'''
a=[1,2,3,4]
b=[3,4,5,6]

x=[4,5,6,7]
y=[8,9,2,3]


plt.subplot(1,2,1)
plt.bar(a,b,color='r')

plt.subplot(1,2,2)
plt.bar(x,y,color='g')
plt.show()
'''

#Combine two data bar
'''
x = [2,8,10] 
y = [11,16,9]  

x2 = [3,9,11] 
y2 = [6,15,7]

plt.bar(x,y,color='r')
plt.bar(x2,y2,color='g')
plt.title('bar')
plt.xlabel('x_axis')
plt.ylabel('y_axis')
plt.show()
'''
'''
here,two bar is combined . 
'''

#HISTOGRAM
'''
a=[1,2,3,4,8,10,16,23,35,67]

plt.hist(a)
plt.show()
'''
'''
yeha histogram bata ke pata lagxa vane ,1-7 samma 4 wota number hunxa,
(1-7) x -axis ra (1-4) y-axis , same (8-20) samma 3 ,(21-30) samma 1,(31-50) samma 1 ,(51-74) samma 1 
'''
'''
ages = [18, 22, 25, 19, 30, 35, 40, 45, 28, 32, 27, 23, 
        29, 31, 24, 26, 33, 38, 41, 39]

plt.title('Histogram')
plt.xlabel('x_axis')
plt.ylabel('y_axis')
plt.hist(ages,color='red',edgecolor='black',bins=5)
plt.show()
'''

'''
yeha color vaneko histogram ko color ani tesko edge haru ma kasto color hunu parxa vanne
ho , edgecolor . bins vaneko range lai kati part ma divide garne ho
'''
#BOXPLOT

'''
data = [23, 45, 56, 78, 34, 67, 89, 12, 45, 67, 89, 90, 34, 56]
plt.title('BOXPLOT')
plt.xlabel('x_axis')
plt.ylabel('y_axis')
plt.boxplot(data)
plt.show()
'''

'''
aru sabai same ,sirf .boxplot rakhne ho ,yeha

        o (max outlier)

     max (excluding outliers)
        │
     Q3 ───────┐
        │      │
  Median ───   │ ← Box (IQR: Interquartile Range = Q3-Q1)
        │      │
     Q1 ───────┘
        │
     min (excluding outliers)

        o (min outlier)     

'''


#data = [np.random.normal(0, std, 100) for std in range(1, 4)]
'''
# rectangular box plot
plt.boxplot(data,vert=True,patch_artist=False) 
plt.show()
'''
'''
yeha  vert= true vaneko vertically boxplot dekhaunu vaneko , artist = false
vaneko , kunai pani color na hune 
'''
'''
plt.boxplot(data,vert=False,patch_artist=True)
plt.show()
'''
'''
vert =False vanna le horizontal , patch_artist =True vanna le , color dekhauxa
'''

#PIE

'''
subject=['nepali','science','math','economic']
marks=[50,60,90,43]
plt.pie(marks,labels=subject)
plt.show()
'''
'''
yeha number wala list main hunxa , ani tyo main number ko label hunxa
'''
#EXPLODE
'''
marks = [30, 25, 20, 15, 10]
subjects = ['Math', 'Science', 'English', 'History', 'Art']
explode=[0.2,0,0,0,0]
plt.pie(marks,explode=explode,labels=subjects)
plt.show()
'''

''''
explode vanna le , ali euta part ucheteko jasto 
'''
#COLORS , AUTOPCT
'''
marks = [30, 25, 20, 15, 10]
subjects = ['Math', 'Science', 'English', 'History', 'Art']
explode=[0.2,0,0,0,0]
color=['red','blue','green','brown','black']
plt.pie(marks,explode=explode,labels=subjects,colors=color,autopct='%1.1f%%')
plt.show()
'''
'''
yeha colors vaneko different part ko color ho , autopct vanna le ,
percentage dekhaune ,
'''


import matplotlib.pyplot as plt
import datetime

# Project Data
tasks = [
    "Planning",
    "Designing",
    "Dataset Preparation",
    "Implementation",
    "Testing",
    "Bug Fixing",
    "Presentation Preparation"
]

start_dates = [
    datetime.datetime(2026, 3, 12),
    datetime.datetime(2026, 3, 16),
    datetime.datetime(2026, 3, 23),
    datetime.datetime(2026, 3, 30),
    datetime.datetime(2026, 5, 4),
    datetime.datetime(2026, 5, 10),
    datetime.datetime(2026, 5, 12)
]

end_dates = [
    datetime.datetime(2026, 3, 15),
    datetime.datetime(2026, 3, 22),
    datetime.datetime(2026, 3, 29),
    datetime.datetime(2026, 5, 3),
    datetime.datetime(2026, 5, 9),
    datetime.datetime(2026, 5, 11),
    datetime.datetime(2026, 5, 13)
]

# Calculate duration
durations = [(end - start).days for start, end in zip(start_dates, end_dates)]

# Plot
plt.figure(figsize=(10, 6))

for i in range(len(tasks)):
    plt.barh(tasks[i], durations[i], left=start_dates[i])

# Labels
plt.xlabel("Timeline")
plt.ylabel("Project Phases")
plt.title("Gantt Chart for Smart Course & Book Recommender System")

plt.grid(True)
plt.tight_layout()

# Show chart
plt.show()