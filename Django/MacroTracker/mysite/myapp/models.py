from django.db import models

# Create your models here.
class Food(models.Model):
    name = models.CharField(max_length=100, default="Add Food")
    carbs = models.FloatField()
    protein = models.FloatField()
    fats = models.FloatField()
    caloories = models.IntegerField()

    def __str__(self):
        return self.name


