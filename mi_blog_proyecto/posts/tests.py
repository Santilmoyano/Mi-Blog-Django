from django.test import TestCase


class ListaPostsViewTests(TestCase):
    def test_lista_posts_renders_template(self):
        response = self.client.get('/posts/')

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'lista_posts.html')
