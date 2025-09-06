from django.db import models

# Create your models here.

class user(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    email = models.EmailField()

    def __str__(self):
        return f"{self.name}"
    
    class Meta:
        db_table = "users"
    
    def save(self, *args, **kwargs):
        return super().save(*args, **kwargs)

    