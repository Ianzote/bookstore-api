from decimal import Decimal

from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient, APITestCase

from product.models import Category, Order, Product


class ViewSetTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = get_user_model().objects.create_user(username="ian", password="senha12345")
        self.token = Token.objects.create(user=self.user)
        self.category = Category.objects.create(title="Livros", slug="livros")
        self.product = Product.objects.create(title="Livro", price=Decimal("10.00"), active=True, category=self.category)

    def test_product_crud(self):
        self.assertEqual(self.client.get("/api/product/").status_code, 200)
        r = self.client.post("/api/product/", {"title": "Novo", "price": "20.00", "category": self.category.pk}, format="json")
        self.assertEqual(r.status_code, 201)
        novo_id = r.data["id"]
        r = self.client.put(f"/api/product/{novo_id}/", {"title": "Novo 2", "price": "25.00", "category": self.category.pk}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(self.client.delete(f"/api/product/{novo_id}/").status_code, 204)

    def test_category_crud(self):
        self.assertEqual(self.client.get("/api/category/").status_code, 200)
        r = self.client.post("/api/category/", {"title": "Games", "slug": "games"}, format="json")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.data["title"], "Games")

    def test_order_exige_token(self):
        self.assertIn(self.client.get("/api/order/").status_code, (401, 403))

    def test_order_crud_com_token(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.token.key}")
        r = self.client.post("/api/order/", {"product": self.product.pk, "quantity": 1}, format="json")
        self.assertEqual(r.status_code, 201)
        pedido_id = r.data["id"]
        r = self.client.put(f"/api/order/{pedido_id}/", {"product": self.product.pk, "quantity": 2}, format="json")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["quantity"], 2)
        self.assertEqual(self.client.delete(f"/api/order/{pedido_id}/").status_code, 204)
