from django.db import models

# Create your models here.
class Record(models.Model):
    name = models.CharField(verbose_name="Имя ребёнка")
    description = models.TextField(verbose_name='Кем буит')