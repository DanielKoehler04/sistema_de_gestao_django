from django.db import models

# Create your models here.

class Servicos(models.Model):

    class Meta:
        verbose_name = 'Servico'
        verbose_name_plural = 'Servicos'

    name = models.CharField(max_length=50)
    tel = models.CharField(max_length=20)
    first_value = models.FloatField(max_length=20)
    end_value = models.FloatField(max_length=20)
    date = models.DateField()
    description = models.TextField()

    def __str__(self):
        return self.name