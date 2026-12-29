from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('posts/', views.lista_posts, name='lista_posts'),
    path('posts/<int:post_id>/', views.detalle_posts, name='detalle_posts'),
    path('crear-post/', views.crear_post, name='crear_post'),
    path('contacto/', views.contacto, name='contacto'),
    path('editar-post/<int:post_id>/', views.editar_post, name='editar_post'),
    path('eliminar-post/<int:post_id>/', views.eliminar_post, name='eliminar_post'),
    path('registro/', views.registro, name='registro'),
    path('perfil/', views.perfil, name='perfil'),
]
