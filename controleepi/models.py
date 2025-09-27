from django.db import models
from colaboradores.models import Colaborador
from equipamentos.models import Equipamento

class ControleEPI(models.Model):
    STATUS_CHOICES = [
        ('Emprestado', 'Emprestado'),
        ('Em Uso', 'Em Uso'),
        ('Fornecido', 'Fornecido'),
        ('Devolvido', 'Devolvido'),
        ('Danificado', 'Danificado'),
        ('Perdido', 'Perdido'),
    ]
    
    colaborador = models.ForeignKey(Colaborador,
on_delete=models.CASCADE)
    equipamento = models.ForeignKey(Equipamento,
on_delete=models.CASCADE)
    data_emprestimo = models.DateField(auto_now_add=True)
    data_prevista_devolucao = models.DateField()
    data_devolucao_efetiva = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    observacao_devolucao = models.TextField(blank=True, null=True)

def __str__(self):
    return f'{self.colaborador.nome} - {self.equipamento.nome}'