from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Perfil


class PerfilEdicionTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="perfil-edit-author",
            password="test-password",
        )
        Perfil.objects.create(user=self.user)
        self.client.force_login(self.user)

    def test_edit_profile_shows_styled_notice_when_avatar_is_missing(self):
        response = self.client.get(reverse("editar_perfil"))

        self.assertContains(response, 'class="image-empty-state"')
        self.assertContains(response, "Sin avatar de perfil")
