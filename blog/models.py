from django.db import models

# Create your models here.
# we have to create classes in here 
class BlogPost(models.Model):
    #every attribute we add or modify we need to use the commands makemigrations and migrate
    title = models.TextField()
    slug =models.SlugField(unique=True)
    content = models.TextField(null=True,blank=True)
  


