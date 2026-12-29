from decimal import Decimal

from django.test import TestCase

from product.models import Category, Product
from order.serializers import OrderSerializer
from product.serializers import CategorySerializer, ProductSerializer


class SerializerTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(title="Livros", slug="livros")

    def test_product_valido(self):
        s = ProductSerializer(data={"title": "Dom Casmurro", "price": "39.90", "category": self.category.pk})
        self.assertTrue(s.is_valid(), s.errors)
        produto = s.save()
        self.assertEqual(produto.title, "Dom Casmurro")

    def test_product_preco_invalido(self):
        s = ProductSerializer(data={"title": "X", "price": "0", "category": self.category.pk})
        self.assertFalse(s.is_valid())
        self.assertIn("price", s.errors)

    def test_product_campo_obrigatorio(self):
        s = ProductSerializer(data={"price": "10.00", "category": self.category.pk})
        self.assertFalse(s.is_valid())

    def test_category_no_product(self):
        produto = Product.objects.create(title="Livro", price=Decimal("10.00"), category=self.category)
        dados = ProductSerializer(produto).data
        self.assertEqual(dados["category_detail"]["title"], "Livros")

    def test_category_serializer(self):
        s = CategorySerializer(data={"title": "Games", "slug": "games"})
        self.assertTrue(s.is_valid(), s.errors)

    def test_order_serializer(self):
        produto = Product.objects.create(title="Livro", price=Decimal("10.00"), category=self.category)
        s = OrderSerializer(data={"product": produto.pk, "quantity": 2})
        self.assertTrue(s.is_valid(), s.errors)
        pedido = s.save()
        self.assertEqual(pedido.quantity, 2)
