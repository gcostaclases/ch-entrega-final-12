from django.urls import path
from . import views
from .views import PostDetailView, PostCreateView, PostUpdateView, PostDeleteView, PostListView, AutorListView

urlpatterns = [
    path("", PostListView.as_view(), name="lista_posts"),
    path("autores/", AutorListView.as_view(), name="lista_autores"),
    path("crear/", PostCreateView.as_view(), name="crear_post"),
    path("<slug:slug>/editar/", PostUpdateView.as_view(), name="editar_post"),
    path("<slug:slug>/eliminar/", PostDeleteView.as_view(), name="eliminar_post"),
    path("<slug:slug>/", PostDetailView.as_view(), name="detalle_post"),
]
