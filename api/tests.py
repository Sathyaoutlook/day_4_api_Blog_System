# ...existing code...
from django.test import TestCase
from rest_framework.test import APIClient
from .models import Post, Category

class APITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.cat1 = Category.objects.create(name='Tech', description='Tech stuff')
        self.cat2 = Category.objects.create(name='Life', description='Life stuff')
        self.post = Post.objects.create(title='First Post', content='Hello World!')
        self.post.categories.set([self.cat1, self.cat2])

    def test_get_post(self):
        response = self.client.get(f'/api/posts/{self.post.id}/')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Tech', response.data['category_names'])
        self.assertIn('Life', response.data['category_names'])

    def test_get_category(self):
        response = self.client.get(f'/api/categories/{self.cat1.id}/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['name'], 'Tech')
