from django.db import models

class Author(models.Model):
    name=models.CharField()
    country=models.CharField()

class Book(models.Model):
    author=models.ForeignKey(Author, on_delete=models.SET_NULL, null=True)
    title=models.CharField()
    published_year=models.IntegerField()
    is_available=models.BooleanField(default=False)
