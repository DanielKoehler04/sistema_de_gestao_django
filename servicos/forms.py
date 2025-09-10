from django import forms
from servicos.models import Servicos
from django.core.exceptions import ValidationError

class ServicoForm(forms.ModelForm):
    name = forms.CharField(
        widget=forms.TextInput(
            attrs = {
                'placholder': 'Escreva seu nome...'
            },
        ),
        label='Nome:'
    )
    tel = forms.CharField(
        widget=forms.TextInput(
            attrs = {
                'placholder': 'Escreva seu telefone'
            },
        ),
        label='Telefone:'
    )
    first_value = forms.FloatField(
        widget=forms.NumberInput(
            attrs = {
                'placholder': 'Escreva o Valor pago...'
            },
        ),
        label='Valor Pago:'
    )
    end_value = forms.FloatField(
        widget=forms.NumberInput(
            attrs = {
                'placholder': 'Escreva o Valor que falta...'
            },
        ),
        label='Valor restante:'
    )
    date = forms.DateField(
        required=True,
        widget=forms.DateInput(
            attrs={
                'type': 'date'
            }
        ),
        label='Data do Pedido:'
    )
    description = forms.CharField(
        widget=forms.Textarea(),
        label='Descrição:',
        
    )

    class Meta:
        model = Servicos
        fields  = '__all__'


