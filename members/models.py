from django.db import models



# Create your models here.
class Table(models.Model):
    name = models.CharField(max_length=20)
    text = models.CharField(max_length=255)
    phoneNumb = models.CharField(max_length=10,null=True)


    
    def __str__(self):
      return f"{self.name}"