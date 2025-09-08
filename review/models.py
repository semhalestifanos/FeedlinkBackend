from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator

class Review(models.Model):
    review_id = models.AutoField(primary_key=True)
    buyer = models.ForeignKey('user.User', related_name='buyer_reviews', on_delete=models.CASCADE)
    producer = models.ForeignKey('user.User', related_name='vendor_reviews', on_delete=models.CASCADE)
    ratings = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
