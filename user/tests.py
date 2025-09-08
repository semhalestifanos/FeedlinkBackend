from django.test import TestCase
from .models import User

class UserModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create(
            name="Test User",
            email="testuser@example.com",
            role_choice="buyer",
            till_number="12345",
            profile_picture="http://example.com/image.jpg",
        )
    
    def test_user_creation(self):
        self.assertEqual(self.user.name, "Test User")
        self.assertEqual(self.user.email, "testuser@example.com")
        self.assertEqual(self.user.role_choice, "buyer")
        self.assertEqual(self.user.till_number, "12345")
    
    def test_user_str(self):
        self.assertEqual(str(self.user), "Test User")
