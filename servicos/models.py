from django.db import models
from django.utils import timezone

# Create your models here.

class Servicos(models.Model):

    STATUS_CHOICES = [
        ("andamento", "Em andamento"),
        ("concluido", "Concluído")
    ]

    class Meta:
        verbose_name = 'Servico'
        verbose_name_plural = 'Servicos'

    name = models.CharField(max_length=50)
    tel = models.CharField(max_length=20)
    first_value = models.FloatField(max_length=20)
    end_value = models.FloatField(max_length=20)
    date = models.DateField()
    created_date = models.DateField(default=timezone.now)
    description = models.TextField()
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default=STATUS_CHOICES[0][0])

    def __str__(self):
        return self.name

