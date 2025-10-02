from django.db import models


class Author(models.Model):
    name=models.CharField(max_length=100)
    bio=models.TextField(null=True, blank=True)

class Post(models.Model):
    title=models.CharField(max_length=100)
    content=models.TextField(null=True, blank=True)
    image=models.ImageField(null=True, blank=True, upload_to='post_images/')
    published_date=models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE,related_name='posts')


    