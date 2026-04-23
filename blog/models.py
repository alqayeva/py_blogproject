from django.db import models
from django.contrib.auth.models import User


class Contact(models.Model):
    name = models.CharField(max_length=50, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    phone_number = models.CharField(max_length=50, default='0000000000')
    message = models.TextField()

    def __str__(self):
        return self.name


class Tags(models.Model):
    title=models.CharField(max_length=100)
    def __str__(self):
        return self.title
    
    
class Author(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    def __str__(self):
        return self.user.username
    
class Article(models.Model):
    title=models.CharField(max_length=100)
    description=models.TextField(null=True,blank=True)
    content=models.TextField()
    show=models.BooleanField(default=True)
    view_count=models.IntegerField(default=0)
    image=models.ImageField(null=True,blank=True)
    created=models.DateField(auto_now_add=True)
    author=models.ForeignKey(Author,on_delete=models.CASCADE,null=True,blank=True)    
    tags=models.ManyToManyField(Tags)
    def __str__(self):
        return self.title


