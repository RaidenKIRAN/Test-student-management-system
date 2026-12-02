from django.db import models

# Create your models here.



class CourseChoices(models.TextChoices):

    DJANGO = 'Django','Django'

    MERN = 'MERN','MERN'

    DATA_SCIENCE = 'DATA_SCIENCE','DATA_SCIENCE'



    

class Student(models.Model):

    name =  models.CharField(max_length=100)

    roll_number = models.IntegerField(unique=True)

    course = models.CharField(max_length=150,choices=CourseChoices.choices)

    age = models.IntegerField()

    place = models.TextField()

    def __str__(self):

        return(self).name

    class Meta:

        verbose_name = "Student"

        verbose_name_plural =  'Students'

        