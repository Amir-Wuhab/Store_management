from rest_framework.test import APITestCase
from customers.models import User


class TokenLoginTests(APITestCase):
    def test_access_token_opens_a_protected_page(self):
        User.objects.create_user("sara@example.com", "Sara", "a-Strong-pass1")
        login = self.client.post(
            "/customer/api/token/",
            {"email": "sara@example.com", "password": "a-Strong-pass1"},
        )
        self.assertEqual(login.status_code, 200)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {login.data['access']}")
        response = self.client.get("/customer/list/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
