from django.test import TestCase
from user.models import User
from .models import Review

class ReviewModelTest(TestCase):
    def setUp(self):
        self.buyer = User.objects.create(
            name="Buyer User",
            email="buyer@example.com",
            role_choice="buyer"
        )
        self.producer = User.objects.create(
            name="Producer User",
            email="producer@example.com",
            role_choice="vendor"
        )
        self.review = Review.objects.create(
            buyer=self.buyer,
            producer=self.producer,
            ratings=4
        )
    
    def test_review_creation(self):
        self.assertEqual(self.review.buyer.email, "buyer@example.com")
        self.assertEqual(self.review.producer.email, "producer@example.com")
        self.assertEqual(self.review.ratings, 4)
    
    def test_ratings_valid_range(self):
        with self.assertRaises(Exception):
         
            review = Review(
                buyer=self.buyer,
                producer=self.producer,
                ratings=6
            )
            review.full_clean()
        
        with self.assertRaises(Exception):
        
            review = Review(
                buyer=self.buyer,
                producer=self.producer,
                ratings=0
            )
            review.full_clean()
