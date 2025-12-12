from django.db import models

class Portfolio(models.Model):
    image = models.ImageField()
    title = models.CharField()
    link = models.CharField()

    def __str__(self):
        return self.title

class Comment(models.Model):
    image = models.ImageField()
    full_name = models.CharField()
    job = models.CharField()

    def __str__(self):
        return self.full_name



class Service(models.Model):
    name = models.CharField()
    description = models.TextField()

class Contact(models.Model):
    name = models.CharField()
    email = models.EmailField()
    subject = models.CharField()
    message = models.TextField()