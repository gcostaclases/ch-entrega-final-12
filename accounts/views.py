from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect
from .models import Perfil
from .forms import RegistroUsuarioForm, PerfilForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, UpdateView

# ---- REGISTRO DE USUARIO - Class-Based View ----
class RegistroView(CreateView):
    form_class = RegistroUsuarioForm
    template_name = "accounts/registro.html"

    def form_valid(self, form):
        user = form.save()
        Perfil.objects.create(user=user)
        messages.success(
            self.request,
            "Tu cuenta se creó correctamente. Ya podés iniciar sesión.",
        )
        return redirect("login")

    def form_invalid(self, form):
        messages.warning(
            self.request,
            "Revisá los errores del formulario para crear tu cuenta.",
        )
        return super().form_invalid(form)

# ---- PERFIL DE USUARIO - Class-Based View ----
class PerfilDetailView(LoginRequiredMixin, DetailView):
    model = Perfil
    template_name = "accounts/perfil.html"
    context_object_name = "perfil"

    def get_object(self):
        perfil, creado = Perfil.objects.get_or_create(user=self.request.user)
        if creado:
            messages.info(
                self.request,
                "Se creó tu perfil. Ya podés completar tus datos.",
            )
        return perfil

# ---- EDITAR PERFIL - Class-Based View ----
class EditarPerfilView(LoginRequiredMixin, UpdateView):
    model = Perfil
    form_class = PerfilForm
    template_name = "accounts/editar_perfil.html"
    success_url = reverse_lazy("lista_posts")

    def get_object(self):
        perfil, _ = Perfil.objects.get_or_create(user=self.request.user)
        return perfil

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["texto_boton"] = "Guardar cambios"
        return context

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "Tu perfil se actualizó correctamente.")
        return response

    def form_invalid(self, form):
        messages.warning(
            self.request,
            "Revisá los errores del formulario para actualizar tu perfil.",
        )
        return super().form_invalid(form)
