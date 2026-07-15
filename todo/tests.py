from django.test import SimpleTestCase
from django.urls import reverse


class ConnexionPageTests(SimpleTestCase):
    def test_connexion_page_renders(self):
        response = self.client.get(reverse('connexion'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Connexion')
        self.assertContains(response, 'Nom d\'utilisateur')
        self.assertContains(response, 'Mot de passe')
