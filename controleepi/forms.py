from django import forms
from .models import ControleEPI
from datetime import date

class ControleEPIForm(forms.ModelForm):
    class Meta:
        model = ControleEPI
        fields = '__all__'
        
        widgets = {
            'data_prevista_devolucao': forms.DateInput(attrs={'type': 'date'}),
            'data_devolucao_efetiva': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super(ControleEPIForm, self).__init__(*args, **kwargs)
        # Se for um novo registro (não tem Primary Key), limita as opções de status
        if not self.instance.pk:
            # Oculta 'Devolvido', 'Danificado' e 'Perdido' no cadastro
            self.fields['status'].choices = [
                choice for choice in self.fields['status'].choices
                if choice[0] in ['Emprestado', 'Em Uso', 'Fornecido']
            ]

    def clean_data_prevista_devolucao(self):
        data_prevista = self.cleaned_data.get('data_prevista_devolucao')
        # Validação para garantir que a data prevista seja no futuro
        if data_prevista and data_prevista <= date.today():
            raise forms.ValidationError(
                "A data prevista para devolução deve ser posterior à data atual."
            )
        return data_prevista