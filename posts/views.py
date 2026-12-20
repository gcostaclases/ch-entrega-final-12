from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse, HttpResponseForbidden
from .models import Post
from .forms import PostForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.db.models import Q
from django.core.exceptions import PermissionDenied
from django.contrib import messages

from django.contrib.auth import get_user_model
from django.db.models import Count

# ---- READ POSTS - Class-Based View ----
class PostListView(ListView):
    model = Post
    template_name = "posts/lista_posts.html"
    context_object_name = "posts"

    def get_queryset(self):
        # Obtenemos el parámetro de búsqueda de la URL
        busqueda = self.request.GET.get("q", "").strip()
        posts = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")

        if busqueda:
            posts = posts.filter(
                Q(titulo__icontains=busqueda) |
                Q(contenido__icontains=busqueda)
            )

        return posts

    # Agregamos un título a la página con el método get_context_data que nos permite agregar contexto adicional a la vista
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["busqueda"] = self.request.GET.get("q", "").strip()
        context["page_title"] = "Últimos posts"
        return context

# Class-Based View
class PostDetailView(DetailView):
    model = Post
    template_name = 'posts/detalle_post.html'
    context_object_name = 'post'

# ---- CREATE POST - Class-Based View ----
class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'posts/post_form.html'
    success_url = reverse_lazy('lista_posts')

    # Sobrescribimos el método form_valid para asignar el autor del post al usuario que está creando el post
    def form_valid(self, form):
        form.instance.autor = self.request.user
        response = super().form_valid(form)
        messages.success(self.request, "El post fue creado correctamente.")
        return response

    def form_invalid(self, form):
        messages.warning(
            self.request,
            "Revisá los errores del formulario para crear el post.",
        )
        return super().form_invalid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_title"] = "Crear nuevo post"
        context["texto_boton"] = "Crear post"
        return context

# ---- UPDATE POST - Class-Based View ----
class PostUpdateView(LoginRequiredMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'posts/post_form.html'
    success_url = reverse_lazy('lista_posts')

    def get_object(self, queryset=None):
        post = super().get_object(queryset)
        if post.autor != self.request.user:
            raise PermissionDenied("No tenés permiso para editar este post.")
        return post

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_title"] = "Editar post"
        context["texto_boton"] = "Guardar cambios"
        return context

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(
            self.request, "El post fue actualizado correctamente.")
        return response

    def form_invalid(self, form):
        messages.warning(
            self.request,
            "Revisá los errores del formulario para actualizar el post.",
        )
        return super().form_invalid(form)

# ---- DELETE POST - Class-Based View ----
class PostDeleteView(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = 'posts/post_confirm_delete.html'
    success_url = reverse_lazy('lista_posts')

    def get_object(self, queryset=None):
        post = super().get_object(queryset)
        if post.autor != self.request.user:
            raise PermissionDenied("No tenés permiso para eliminar este post.")
        return post

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(
            self.request,
            "El post fue eliminado correctamente.",
        )
        return response


# Obtenemos el modelo de usuario activo en el proyecto
User = get_user_model()

# ---- LISTA AUTORES - Class-Based View ----
class AutorListView(ListView):
    model = User
    template_name = "posts/lista_autores.html"
    context_object_name = "autores"

    def get_queryset(self):
        return (
            User.objects
            .filter(post__isnull=False)
            .annotate(cantidad_posts=Count("post", distinct=True))
            .distinct()
            .order_by("username")
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_title"] = "Autores"
        return context
