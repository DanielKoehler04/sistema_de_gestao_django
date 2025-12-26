from django import forms
from servicos.models import Servicos
from django.core.exceptions import ValidationError
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import password_validation, authenticate
from django.contrib.auth.models import User


class ServicoForm(forms.ModelForm):
    name = forms.CharField(
        widget=forms.TextInput(
            attrs = {
                'placeholder': 'Nome do cliente'
            },
        ),
        label='Nome:'
    )
    tel = forms.CharField(
        widget=forms.TextInput(
            attrs = {
                'placeholder': 'Telefone do cliente'
            },
        ),
        label='Telefone:'
    )
    first_value = forms.FloatField(
        widget=forms.NumberInput(
            attrs = {
                'placeholder': 'Valor pago'
            },
        ),
        label='Valor Pago:'
    )
    end_value = forms.FloatField(
        widget=forms.NumberInput(
            attrs = {
                'placeholder': 'Valor total'
            },
        ),
        label='Valor Total:'
    )
    date = forms.DateField(
        
        widget=forms.DateInput(
            attrs={
                'type': 'date'
            },
            format='%Y-%m-%d' 
        ),
        label='Prazo de entrega:'
    )
    description = forms.CharField(
        widget=forms.Textarea(
            attrs={
                'placeholder': 'Descrição do serviço'
            }
        ),
        label='Descrição:',
        
    )

    class Meta:
        model = Servicos
        fields  = ['name', 'tel','description', 'end_value', 'first_value', 'date', ]


class ServicoFormUpdate(forms.ModelForm):
    name = forms.CharField(
        widget=forms.TextInput(
            attrs = {
                'placeholder': 'Nome do cliente'
            },
        ),
        label='Nome:'
    )
    tel = forms.CharField(
        widget=forms.TextInput(
            attrs = {
                'placeholder': 'Telefone do cliente'
            },
        ),
        label='Telefone:'
    )
    first_value = forms.FloatField(
        widget=forms.NumberInput(
            attrs = {
                'placeholder': 'Valor pago'
            },
        ),
        label='Valor Pago:'
    )
    end_value = forms.FloatField(
        widget=forms.NumberInput(
            attrs = {
                'placeholder': 'Valor Total'
            },
        ),
        label='Valor Total:'
    )
    date = forms.DateField(
     
        widget=forms.DateInput(
            attrs={
                'type': 'date',
                
            },
            format='%Y-%m-%d' 
        ),
        label='Prazo de entrega:'
    )
    description = forms.CharField(
        widget=forms.Textarea(),
        label='Descrição:',
        
    )
    

    class Meta:
        model = Servicos
        fields  = ['name', 'tel', 'description', 'end_value', 'first_value',  'date', 'status']
        labels = {
            'status': 'Status:'
        }


class RegisterForm(UserCreationForm):
     
     class Meta:
        model = User
        fields = (
            'username', 'email', 'password1', 'password2'
        )

     def clean_email(self):
        email = self.cleaned_data.get('email')

        if User.objects.filter(email=email).exists():
            self.add_error(
                'email',
                ValidationError('E-mail já cadastrado', code='invalid')
            )   

        return email

class UsernameForm(AuthenticationForm):
    username = forms.CharField(
        label="Usuário:",
        widget=forms.TextInput(attrs={'placeholder': 'Digite seu usuário ou e-mail'})
    )
    password = forms.CharField(
        label="Senha:",
        widget=forms.TextInput(attrs={'placeholder': 'Digite sua senha'})
    )

    def clean(self):
        username = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')

        if username and password:
            try:
                user = User.objects.get(email=username)
                username = user.username
            except User.DoesNotExist:
                pass
            
            self.user_cache = authenticate(self.request, username=username)

            if self.user_cache is None:
                raise forms.ValidationError("Usuário ou senha inválidos")

        return self.cleaned_data
                