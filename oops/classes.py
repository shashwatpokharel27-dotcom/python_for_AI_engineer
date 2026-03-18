#NORMAL

'''
class car:
    def __init__(self, model , style ,speed):
        self.model=model
        self.style=style
        self.speed=speed

    def features(self):
        print("model:",self.model)
      

audi=car('3094','seran',400)
audi.features()
'''    
''' 
self chahinxa nai self le instance variable store garxa.yo 
isntance ko variable ho vanera store garxa .
'''

'''
class animal:
    teeth='canine'

    def __init__(self,color, shape,size,): #yeha single _ hoina double __ ho
        self.color=color
        self.shape=shape
        self.size=size
        print(f"it's shape is {shape},color is {color},size is{size} ")

    def behave(self,beha):
        print(f"it {beha}.so guess it, it have {self.teeth} teeth ")

dog=animal('grey','square','mid')
dog.behave('bark')
'''