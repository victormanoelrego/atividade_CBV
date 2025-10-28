from django.db import models
from django.urls import reverse

class Filme(models.Model):
    titulo = models.CharField(max_length=100)
    diretor = models.CharField(max_length=100)
    ano_lancamento = models.IntegerField()
    genero = models.CharField(max_length=50)
    sinopse = models.TextField()

    def __str__(self):
        return self.titulo

    def get_absolute_url(self):
        return reverse('detalhe_filme', args=[str(self.id)])
