from django.db import models

# Create your models here.
class Product(models.Model):
    title=models.CharField(max_length=50)
    price=models.IntegerField()
    image=models.ImageField(upload_to='images')
    describe=models.TextField(blank=True)

class   Form(models.Model):
    name=models.CharField(max_length=20)
    age=models.IntegerField()
    email=models.EmailField()
    message=models.TextField(blank=True)

    def __str__(self):
        return self.title
    def __str__(self):
        return self.name
