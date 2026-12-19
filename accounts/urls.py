from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .views import PerfilDetailView, RegistroView, EditarPerfilView

urlpatterns = [
    # path("registro/", views.registro, name="registro"),
    path("registro/", RegistroView.as_view(), name="registro"),
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="accounts/login.html"),
        name="login",
    ),
    path(
        "logout/",
        auth_views.LogoutView.as_view(),
        name="logout",
    ),
    # path("perfil/", views.perfil, name="perfil"),
    path("perfil/", PerfilDetailView.as_view(), name="perfil"),
    # path("perfil/editar/", views.editar_perfil, name="editar_perfil"),
    path("perfil/editar/", EditarPerfilView.as_view(), name="editar_perfil"),
    path(
        "password/cambiar/",
        auth_views.PasswordChangeView.as_view(
            template_name="accounts/password_change.html",
            success_url="/accounts/password/cambiada/"
        ),
        name="password_change",
    ),
    path(
        "password/cambiada/",
        auth_views.PasswordChangeDoneView.as_view(
            template_name="accounts/password_change_done.html"
        ),
        name="password_change_done",
    ),

]
