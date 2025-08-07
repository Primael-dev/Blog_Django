from django.db import models

# Create your models here.
class Blog (models.Model):
    nom=models.CharField(max_length=100)
    description=models.TextField(max_length=500)
    image=models.ImageField(upload_to='post_image')
    date=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nom
    
    
