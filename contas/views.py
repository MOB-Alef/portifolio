# contas/views.py
from django.shortcuts import render, redirect
from .forms import CadastroUsuarioForm
from django.contrib.auth import authenticate, login

def cadastro(request):
    if request.method == 'POST':
        form = CadastroUsuarioForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect('projetos_index')  # redireciona para a página principal
    else:
        form = CadastroUsuarioForm()
    return render(request, 'contas/cadastro.html', {'form': form})

def login_usuario(request):
    if request.method == 'POST':
        username = request.POST['username']
        senha = request.POST['password']
        usuario = authenticate(request, username=username, password=senha)
        if usuario is not None:
            login(request, usuario)
            return redirect('projetos_index')
        else:
            erro = "Usuário ou senha inválidos"
            return render(request, 'contas/login.html', {'erro': erro})
    return render(request, 'contas/login.html')
