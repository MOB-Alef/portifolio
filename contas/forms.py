# contas/forms.py
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class CadastroUsuarioForm(UserCreationForm):
    email = forms.EmailField(required=True)
    nome = forms.CharField(max_length=100)

    class Meta:
        model = User
        fields = ['username', 'nome', 'email', 'password1', 'password2']
