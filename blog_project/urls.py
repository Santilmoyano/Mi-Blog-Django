#mapa de rutas del proyecto

from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    path('accounts/login/', auth_views.LoginView.as_view(
        template_name='posts/login.html'
    ), name='login'),

    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),

    path(
        'accounts/password_change/',
        auth_views.PasswordChangeView.as_view(
            template_name='posts/cambiar_password.html',
            success_url='/perfil/'
        ),
        name='cambiar_password'
    ),

    path('', include('posts.urls')),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
