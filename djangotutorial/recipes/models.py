from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Recipe(models.Model):
    title = models.CharField(max_length=200, unique=True)
    region = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    image = models.ImageField(upload_to='recipes/images/')
    ingredients = models.CharField(max_length=200)
    allergens = models.CharField(max_length=200)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_on = models.DateTimeField(auto_now_add=True)