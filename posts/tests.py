from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse

from accounts.models import Perfil
from .models import Post


class PostListSearchTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="post-search-author",
            password="test-password",
        )
        Perfil.objects.create(user=self.user)

    def create_post(self, titulo, contenido, estado="publicado"):
        return Post.objects.create(
            titulo=titulo,
            contenido=contenido,
            autor=self.user,
            estado=estado,
        )

    def test_empty_post_list_shows_empty_state(self):
        response = self.client.get(reverse("lista_posts"))

        self.assertContains(response, "Todavía no hay posts publicados.")

    def test_search_matches_title_and_content_and_keeps_query(self):
        title_match = self.create_post("Exploración lunar", "Un artículo de ciencia.")
        content_match = self.create_post("Astronomía", "Observación de la luna.")
        self.create_post("Cocina", "Recetas para todos.")
        draft_match = self.create_post(
            "Luna en borrador",
            "Este contenido no debe aparecer en el listado.",
            estado="borrador",
        )

        response = self.client.get(reverse("lista_posts"), {"q": "luna"})

        self.assertEqual(
            set(response.context["posts"].values_list("pk", flat=True)),
            {title_match.pk, content_match.pk},
        )
        self.assertContains(response, 'value="luna"')
        self.assertContains(response, "Resultados para: “luna”")
        self.assertContains(response, "Limpiar búsqueda")
        self.assertContains(
            response,
            f'href="{reverse("lista_posts")}"',
        )
        self.assertNotContains(response, draft_match.titulo)
        self.assertNotContains(response, "Sin avatar")
        self.assertNotContains(
            response,
            "Este post todavía no tiene una imagen destacada.",
        )

    def test_search_without_matches_shows_search_empty_state(self):
        self.create_post(
            "Astronauta en borrador",
            "Recetas para todos.",
            estado="borrador",
        )

        response = self.client.get(reverse("lista_posts"), {"q": "astronauta"})

        self.assertContains(
            response,
            "No se encontraron publicaciones para “astronauta”.",
        )
        self.assertContains(response, "Limpiar búsqueda")

    def test_list_shows_only_published_posts(self):
        published = self.create_post("Post publicado", "Visible para todos.")
        draft = self.create_post(
            "Post borrador",
            "No visible en el listado.",
            estado="borrador",
        )
        archived = self.create_post(
            "Post archivado",
            "Tampoco visible en el listado.",
            estado="archivado",
        )

        response = self.client.get(reverse("lista_posts"))

        self.assertContains(response, published.titulo)
        self.assertNotContains(response, draft.titulo)
        self.assertNotContains(response, archived.titulo)
        self.assertNotContains(response, "Limpiar búsqueda")

    def test_edit_post_shows_styled_notice_when_image_is_missing(self):
        post = self.create_post("Post sin imagen", "Contenido de prueba.")
        self.client.force_login(self.user)

        response = self.client.get(reverse("editar_post", args=[post.slug]))

        self.assertContains(response, 'class="image-empty-state"')
        self.assertContains(response, "Sin imagen destacada")
