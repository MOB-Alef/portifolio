from django.db import models

class Projeto(models.Model):
    titulo = models.CharField(verbose_name='Título', max_length=200)
    descricao = models.TextField(verbose_name='Descrição')
    tecnologia = models.CharField(verbose_name='Tecnologia', max_length=100)
    imagem = models.ImageField(
        verbose_name='Imagem', 
        upload_to='imagens_projetos/', 
        blank=True, 
        null=True, 
        default='img/placeholder.png'
    )
    publicado = models.BooleanField(verbose_name='Publicado', default=True)

    def __str__(self):
        return self.titulo.title()
