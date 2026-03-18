#NORMAL INHERITANCE
'''
class animal:
    def __init__(self,color,type , size ):
        self.color=color
        self.type=type
        self.size=size
    
    def life(self):
        print("it has life")

class dog(animal): #inheritant garna , parenthisis vitra base class name
    def __init__(self,color,type,size,teeth):
        super().__init__(color,type,size) #super ma ()
        self.teeth= teeth

    def features(self):
        print(f"it is {self.color} color of {self.type} type with {self.size} size , having {self.teeth} teeth")

    def sound(self):
        print("It barks:")
    
german=dog('grey','german','big','canine')
german.features()
german.sound()
german.life()
'''
#__init__ = INITIALIZE, initialize the object which means constructor

#MULTIPLE INHERITANCE
'''
class father:
    def __init__(self):
        self.fname='rohan' #esari afai value halna sakxau
    def skill(self):
        print("Skill of father is:Doctor")

class mother:
    def __init__(self):
        self.mname='nabina'

    def skill(self):
        print("skill of mother is: nurse")

class son (father,mother):
    def __init__(self):
        self.name='ram'
        father.__init__(self) #esari class name use garera constructor call garna sakinxa
        mother.__init__(self)

    def self(self,name):
        print(f'my name is {name},my father name is {self.fname},my mother name is {self.mname}.')
        print(father.skill(self), mother.skill(self))
me=son()
me.self('ram')
'''

#MULTILEVEL INHERITANCE
'''
class grandfather:
    def gname(self):
        return 'narendra das modi' #yeha datatype chahidaina , je pani return garna milxa

class father (grandfather):
    def fname(self):
        return 'yogi adityanath'

class son (father):
    def sname(self):
        return 'amit shah'

shah=son()
print(shah.sname()) #string matra lai double quotation
print(shah.fname())
print(shah.gname())
'''
