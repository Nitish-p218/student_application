from django.db import models

# Create your models here.
class Application(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    roll_no = models.CharField(max_length=50)
    course = models.CharField(max_length=100)

    def __str__(self):
        return self.name