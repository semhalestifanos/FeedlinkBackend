from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()
def listing_image_upload_path(instance, filename):
    # Upload to: media/listings/LST0000001/waste.png
    return f'listings/{instance.listing_id}/{filename}'

def generate_listing_id():
    last = Listing.objects.all().order_by('id').last()
    if last:
        num = int(last.listing_id[3:])  
        return f"LST{num + 1:07d}"
    return "LST0000001"

class Listing(models.Model):
    PRODUCT_TYPE_CHOICES = [('edible', 'Edible'), ('inedible', 'Inedible')]
    CATEGORY_CHOICES = [
        ('food', 'Food'),
        ('drink', 'Drink'),
        ('dairy', 'Dairy')
    ]
    STATUS_CHOICES = [
        ('available', 'Available'),
        ('claimed', 'Claimed'),
        ('collected', 'Collected'),
        ('expired', 'Expired')
    ]
    UPLOAD_METHOD_CHOICES = [('manual', 'Manual'), ('csv', 'CSV')]

    listing_id = models.CharField(max_length=10, unique=True, editable=False)
    producer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='listings')
    product_type = models.CharField(max_length=10, choices=PRODUCT_TYPE_CHOICES)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    original_price = models.DecimalField(max_digits=10, decimal_places=2)
    expiry_date = models.DateField()
    discounted_price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to=listing_image_upload_path)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    upload_method = models.CharField(max_length=10, choices=UPLOAD_METHOD_CHOICES)
    pickup_window_duration = models.DateTimeField()

    def save(self, *args, **kwargs):
        if not self.listing_id:
            self.listing_id = generate_listing_id()  
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.listing_id} - {self.category}"