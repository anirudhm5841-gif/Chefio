from django.db import models

# Create your models here.
class login_table(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    type=models.CharField(max_length=100)

    
class user_table(models.Model):
    name=models.CharField(max_length=100)
    phone=models.BigIntegerField()
    email=models.CharField(max_length=100)
    image=models.FileField()
    address=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    LOGIN_ID=models.ForeignKey(login_table,on_delete=models.CASCADE)

    
class dish_table(models.Model):
    dish_name=models.CharField(max_length=100)
    ingredients=models.CharField(max_length=1000)
    instruction=models.CharField(max_length=1000)
    description=models.CharField(max_length=1000)
    image=models.FileField()
    category = models.CharField(max_length=100)
    cuisine = models.CharField(max_length=100)
    video_link=models.CharField(max_length=100)
    USER_ID=models.ForeignKey(user_table,on_delete=models.CASCADE)
class dish_rating_table(models.Model):
    DISH_ID=models.ForeignKey(dish_table,on_delete=models.CASCADE)
    USER_ID=models.ForeignKey(user_table,on_delete=models.CASCADE)
    rating=models.IntegerField()
    review=models.CharField(max_length=500)
    date=models.DateField()
    reply=models.CharField(max_length=500, default='pending')
class app_rating_table(models.Model):
    USER_ID=models.ForeignKey(user_table,on_delete=models.CASCADE)
    rating=models.IntegerField()
    review=models.CharField(max_length=100)
    date=models.DateField()
    reply=models.CharField(max_length=100)

