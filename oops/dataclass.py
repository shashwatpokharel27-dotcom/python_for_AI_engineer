from dataclasses import dataclass
#simple dataclass
'''
@dataclass
class student:
    name:str
    age:int
    grade:int

std=student('ram',20,5)
print(std.name)
'''

#DATACLASS WITH FUNCTION
'''
@dataclass
class teacher:
    name:str
    t_id:int
    t_subject:str

    def t_method (self ):
        print(f"the name {self.name} of teacher with teacher id{self.t_id} and teach the subject{self.t_subject}")
t=teacher('ram',12,'math')
t.t_method()
'''
#DEFAULT VALUES
'''
@dataclass
class rectangle:
    length:int
    name:str='side'
    breadth:int=5
    
rec=rectangle(2,'char',4)
rec1=rectangle(3,'ram')
rec2=rectangle('sita')
rec3=rectangle(3,4)
print(rec.name)
print(rec1.name)
print(rec2.name)
print(rec3.name)
'''
#FROZEN 
'''
@dataclass (frozen=True)
class api:
    key:str
    passw:str
    grade:int

a=api('boy','five',5)
a.key='girl' #error 
a.grade=6   #error
'''
'''
error kinaki mathi nai frozen =true garisakeko xa so esma ekchoti 
value assign garepaxi feri assign garna mildaina
'''
#INHERITANCE
'''
@dataclass
class animal:
    a_species:str
    a_num:int
    m_species:str
    m_num:int


    def eat(self):
     print(f'{self.a_species} eats a food . They are in {self.a_num}')

class mammal(animal):
    def birth(self):
       print(f"{self.m_species} gives birth .They are in {self.m_num}")

mam=mammal('animourus',12,'mamourous',6)
mam.eat()
mam.birth()
'''
'''
@dataclass
class animal:
    a_species:str
    a_num:int
    m_species:str
    m_num:int
    d_species:str
    d_num:int


    def eat(self):
     print(f'{self.a_species} eats a food . They are in {self.a_num}')

class mammal(animal):
    def birth(self):
       print(f"{self.m_species} gives birth .They are in {self.m_num}")

class dog(mammal):
   def bark(self):
      print(f'{self.d_species} barks. They are in {self.d_num}')

d=dog('animourus',12,'mamourous',6,'german sepherd',2)
d.eat()
d.birth()
d.bark()
'''
'''
yeha dataclass ma inheritance normal aru language ko jasari nai run hunxa
'''

#NESTED DATACLASS
'''
@dataclass
class Address:
    country:str
    streetname:str
    house_no:int

@dataclass
class person:
    name:str
    age:int
    address:Address

    def per(self):
        print(f'{self.name}of {self.age}resides in {self.address}')

Ad=Address('nepal','rajbhawan',2)

p=person('shyam',20,Ad)

p.per()
print(p.address.streetname)
'''
'''
nested ma duetai class ma @dataclass lekhnu parxa kinaki they are both different class .
don't confuse it with inheritance
'''
'''
@dataclass
class Marks:
    science:int
    math:int
    nepali:int
    
    def total(self):
        tot=self.science+self.math+self.nepali
        return tot
    
    

@dataclass
class student:
    name:str
    age:int
    S_class:int
    total:int
    marks:Marks

    def detail(self):
        print(f'{self.name} of {self.age} studing in class {self.S_class} having total {self.total} in {self.marks}  ')

m = Marks(80,75,69)
t=m.total()
std=student('ram',20,5,t,m)
std.detail()
'''



    
