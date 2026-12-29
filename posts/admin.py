from django.contrib import admin


from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):

    list_display = ('titulo', 'autor', 'fecha_creacion', 'estado_publicacion')

    list_filter = ('estado_publicacion', 'fecha_creacion')

    search_fields = ('titulo', 'contenido', 'autor__username')

    ordering = ('-fecha_creacion',)

    