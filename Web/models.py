from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class To_do(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    title=models.CharField(max_length=50,verbose_name='имя задачи',blank=False)
    descript=models.CharField(max_length=200,verbose_name='описание задачи',blank=True)
    date=models.DateField(auto_now=False,verbose_name='дата задачи')
    until=models.DateField(auto_now=False,verbose_name='До какого времени')
    class Importance(models.TextChoices):
        IMPORTANT ='Важный'
        NOT_IMPORTANT ='Не важный'

    important = models.CharField(
        max_length=15,
        choices=Importance.choices,
        default=Importance.NOT_IMPORTANT,
    )
    def __str__(self) -> str:
        return self.title