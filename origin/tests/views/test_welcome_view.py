"""Tests of the welcome view."""
from django.test import TestCase
from django.urls import reverse
from origin.models import User

class WelcomeViewTestCase(TestCase):
    """Tests of the welcome view."""

    fixtures = ['origin/tests/fixtures/default_user.json']

    def setUp(self):
        self.url = reverse('welcome')
        self.user = User.objects.get(username='@johndoe')

    def test_welcome_url(self):
        self.assertEqual(self.url,'/')

    def test_get_welcome(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'welcome.html')

    def test_get_welcome_redirects_when_logged_in(self):
        self.client.login(username=self.user.username, password="Password123")
        response = self.client.get(self.url, follow=True)
        redirect_url = reverse('dashboard')
        self.assertRedirects(response, redirect_url, status_code=302, target_status_code=200)
        self.assertTemplateUsed(response, 'dashboard.html')