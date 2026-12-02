from django.test import SimpleTestCase


class HelloWorldTests(SimpleTestCase):
    def test_home_page(self):
        response = self.client.get("/")
        self.assertContains(response, "Hello, World!")
