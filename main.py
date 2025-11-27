# Write a program using Object-Oriented Programming to create a class called Student.
#  The class should store the marks obtained by a student in three different subjects.
#  Your task is to define a method inside the class that:
# 
# Calculates the average of the three marks, and


# Calculates the percentage based on the total marks (each subject is out of 100).


# After creating the class, create an object for any one student by entering the three subject marks of your choice.
#  Finally, display the average marks and the percentage scored by that student.






class student:
    def __init__ (self,math,english,science):
        self.math=math
        self.english=english
        self.science=science
    def avarge(self):
        totalmarks=(self.math + self.english + self.science )
        print(totalmarks/3)
    def perctange(self):
        totalmarks=(self.math + self.english + self.science )
        print(totalmarks/300)

s=student(94,93,74)
s.avarge()
s.perctange()

