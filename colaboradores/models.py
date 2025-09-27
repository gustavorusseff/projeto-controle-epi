from django.db import models

class Colaborador(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    telefone = models.CharField(max_length=20, blank=True, null=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome

class EquipamentoEmprestimo(models.Model):
    colaborador = models.ForeignKey(Colaborador, on_delete=models.CASCADE)
    equipamento = models.CharField(max_length=100)
    data_emprestimo = models.DateField()
    data_devolucao_prevista = models.DateField()
    status = models.CharField(max_length=20, choices=[('Em Andamento', 'Em Andamento'), ('Devolvido', 'Devolvido')])

    def __str__(self):
        return f'{self.equipamento} ({self.colaborador.nome})'