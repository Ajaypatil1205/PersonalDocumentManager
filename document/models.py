from django.db import models
from django.contrib.auth.models import User

class Document(models.Model):

    CATEGORY_CHOICES = [
        ('Educational', 'Educational'),
        ('Identity', 'Identity'),
        ('Banking', 'Banking'),
        ('Career', 'Career'),
        ('Personal', 'Personal'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length = 100)

    category = models.CharField(max_length = 50, choices = CATEGORY_CHOICES)

    file = models.FileField(upload_to = 'documents/')

    description = models.TextField(blank = True, null = True)

    upload_date = models.DateTimeField(auto_now_add = True)

    expiry_date = models.DateField(blank = True, null = True)


    def __str__(self):
        return self.title
    