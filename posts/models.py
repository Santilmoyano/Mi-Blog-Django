from django.db import models


from django.conf import settings


class Post(models.Model):

    titulo = models.CharField(max_length=200)

    contenido = models.TextField()

    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='posts'
    )

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    estado_publicacion = models.BooleanField(default=False)

    imagen = models.ImageField(
        upload_to='posts/',
        blank=True,
        null=True
    )


    def __str__(self):
        return self.titulo

class Perfil(models.Model):
    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='perfil'
    )

    avatar = models.ImageField(
        upload_to='avatares/',
        blank=True,
        null=True
    )

    def __str__(self):
        return f'Perfil de {self.usuario.username}'