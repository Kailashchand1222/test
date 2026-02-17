from django.test import TestCase
from django.urls import reverse
from product_app.models import Products

#python manage.py test product_app.tests_integration

class productIntegrationTestCase(TestCase):
    def test_create_cheap_product(self):
        #test  that a cheap product(price<100)is NOT saved via the
        
        response =self.client.post(
            reverse("home"),
            {"name":"Cheap product","price":"50"}
        )
        self.assertEqual(response.status_code,302)
        
        
        
        with self.assertRaises(Products.DoesNotExist):
            Products.objects.get(name="Cheap Product")