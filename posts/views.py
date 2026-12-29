from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Post
from .forms import PostForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Perfil
from .forms import PerfilForm

def inicio(request):
    return render(request, 'posts/inicio.html')


def lista_posts(request):

    posts = Post.objects.filter(estado_publicacion=True).order_by('-fecha_creacion')

    return render(request, 'posts/lista_posts.html', {
        'posts': posts
    })


def detalle_posts(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id,
        estado_publicacion=True
    )

    return render(request, 'posts/detalle_posts.html', {
        'post': post
    })


def contacto(request):
    return render(request, 'posts/contacto.html')

@login_required
def crear_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)

        if form.is_valid():
            post = form.save(commit=False)
            post.autor = request.user
            post.estado_publicacion = True
            post.save()

            return redirect('lista_posts')
    else:
        form = PostForm()

    return render(request, 'posts/crear_post.html', {
        'form': form
    })

@login_required
def editar_post(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id,
        autor=request.user
    )

    if request.method == 'POST':

        form = PostForm(request.POST, request.FILES, instance=post)

        if form.is_valid():

            form.save()

            return redirect('detalle_posts', post_id=post.id)

    else:

        form = PostForm(instance=post)

    return render(request, 'posts/editar_post.html', {
        'form': form,
        'post': post
    })

@login_required
def eliminar_post(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id,
        autor=request.user
    )

    if request.method == 'POST':

        post.delete()

        return redirect('lista_posts')

    return render(request, 'posts/eliminar_post.html', {
        'post': post
    })

def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect('inicio')

    else:
        form = UserCreationForm()

    return render(request, 'posts/registro.html', {'form': form})

@login_required
def perfil(request):
    perfil, creado = Perfil.objects.get_or_create(
        usuario=request.user
    )

    if request.method == 'POST':
        form = PerfilForm(
            request.POST,
            request.FILES,
            instance=perfil
        )

        if form.is_valid():
            form.save()
            return redirect('perfil')
    else:
        form = PerfilForm(instance=perfil)

    return render(request, 'posts/perfil.html', {
        'form': form,
        'perfil': perfil
    })
