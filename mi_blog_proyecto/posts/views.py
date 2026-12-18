from django.shortcuts import render

def inicio(request):
    return render(request, 'posts/inicio.html')


def lista_posts(request):
    return render(request, 'lista_posts.html')


def contacto(request):
    return render(request, 'posts/contacto.html')

def detalle_posts(request, post_id):
    return render(request, 'posts/detalle_posts.html')