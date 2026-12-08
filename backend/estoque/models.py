from django.db import models

class Produto(models.Model):
    prioridade = models.IntegerField(default=1, verbose_name="Ordem")
    nome = models.CharField(max_length=100)
    categoria = models.CharField(max_length=50)
    quantidade = models.IntegerField(default=0)
    validade = models.DateField()
    concluido = models.BooleanField(default=False, verbose_name="Reposto / Checado")
    descricao = models.TextField(blank=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['prioridade', 'validade']  # Ordena automaticamente pela prioridade e pela validade mais próxima!

    def __str__(self):
        return f"{self.prioridade}º - {self.nome}"