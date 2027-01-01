class Student:
    def __init__(self,name,score):
        self.name=name
        self.score=score
    def is_pass(self):
        return self.score >= 60
s1 = Student("张三",85)
s2 = Student("李四",50)
print(s1.name,s1.is_pass())
print(s2.name,s2.is_pass())