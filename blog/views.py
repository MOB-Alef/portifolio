from django.shortcuts import render 
from django.http import HttpResponseRedirect
from .models import Postagem , Comentario
from blog.forms import Comentarioform

def blog_index(request):
    postagens = Postagem.objects.all()
    context = {'postagens': postagens}
    return render(request, 'blog/index.html', context)

def blog_categoria(request, categoria):
    postagens = Postagem.objects.filter(
        categorias__nome__icontains=categoria
    ).order_by('-criado_em')

    context = {
        'postagens': postagens,
        'categoria': categoria,
    }
    return render(request, 'blog/categoria.html', context)

def blog_detalhe(request, pk):
    postagem = Postagem.objects.get(pk=pk)
    comentarios = Comentario.objects.filter(postagem=postagem)
    form = Comentarioform()

    if request.method == 'POST':
        form = Comentarioform(request.POST)
        if form.is_valid():
            comentario = Comentario(
                autor=form.cleaned_data['nome'],
                corpo=form.cleaned_data['corpo'],
                postagem=postagem
            )
            comentario.save()
            return HttpResponseRedirect(request.path_info)

    context = {
        'postagem': postagem,
        'comentarios': comentarios,
        'form': form,
    }
    return render(request, 'blog/detalhe.html', context)
