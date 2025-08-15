from django.db import models

# Create your models here.
class Task (models.Model):
    title=models.CharField(max_length=200)
    completed =models.BooleanField(default=False) #>when we crete task par defaut 
    created_at=models.DateTimeField(auto_now_add=True) #-> par defaut date de now 
    due_date = models.DateTimeField(null=True, blank=True)  # you set this manually
