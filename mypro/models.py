from django.db import models

class Owner(models.Model):
    name = models.CharField(max_length=50)
    phone = models.IntegerField(default=0)
    
    
    def __str__(self):
     return self.name
    

class Pet(models.Model):
    owner = models.ForeignKey(Owner, on_delete=models.CASCADE, related_name='pets')
    nickname = models.CharField(max_length=50)
    breed = models.CharField(max_length=50)
    color = models.CharField(max_length=50)
    age  = models.CharField(default=0)
    
    
    def __str__(self):
        return self.nickname
    
    
    
    
    
class Inspection(models.Model):
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='inspect')
    name_inspection = models.CharField(max_length=50)
    code = models.CharField(max_length=50)
    
    
    
    def __str__(self):
        return self.name_inspection
    
    
    

    
    

