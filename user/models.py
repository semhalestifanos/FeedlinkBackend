# from django.contrib.auth.models import AbstractUser, BaseUserManager
# from django.db import models


# class CustomUserManager(BaseUserManager):
#     use_in_migrations = True

#     def create_user(self, email, password=None, **extra_fields):
#         if not email:
#             raise ValueError("Email must be provided")
#         email = self.normalize_email(email)
#         user = self.model(email=email, **extra_fields)
#         user.set_password(password)
#         user.save(using=self._db)
#         return user

#     def create_superuser(self, email, password=None, **extra_fields):
#         extra_fields.setdefault('is_staff', True)
#         extra_fields.setdefault('is_superuser', True)
#         if extra_fields.get('is_staff') is not True:
#             raise ValueError("Superuser must have is_staff=True")
#         if extra_fields.get('is_superuser') is not True:
#             raise ValueError("Superuser must have is_superuser=True")
#         return self.create_user(email, password, **extra_fields)

# class CustomUserManager(BaseUserManager):
#     use_in_migrations = True

#     def create_user(self, email, password=None, **extra_fields):
#         if not email:
#             raise ValueError("Email must be provided")
#         email = self.normalize_email(email)
#         user = self.model(email=email, **extra_fields)
#         user.set_password(password)
#         user.save(using=self._db)
#         return user

#     def create_superuser(self, email, password=None, **extra_fields):
#         extra_fields.setdefault('is_staff', True)
#         extra_fields.setdefault('is_superuser', True)
#         if extra_fields.get('is_staff') is not True:
#             raise ValueError("Superuser must have is_staff=True")
#         if extra_fields.get('is_superuser') is not True:
#             raise ValueError("Superuser must have is_superuser=True")
#         return self.create_user(email, password, **extra_fields)

# class User(AbstractUser):
#     ROLE_CHOICES = [
#         ('recycler', 'Recycler'),
#         ('buyer', 'Buyer'),
#         ('vendor', 'Vendor'),
#     ]

#     role_choice = models.CharField(max_length=10, choices=ROLE_CHOICES)
#     till_number = models.CharField(max_length=20, blank=True, null=True)
#     profile_picture = models.ImageField(upload_to='profile_pictures/', blank=True, null=True)

#     def __str__(self):
#         full_name = f"{self.first_name} {self.last_name}".strip()
#         return full_name if full_name else self.email


from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models


class CustomUserManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Email must be provided")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        if extra_fields.get('is_staff') is not True:
            raise ValueError("Superuser must have is_staff=True")
        if extra_fields.get('is_superuser') is not True:
            raise ValueError("Superuser must have is_superuser=True")
        return self.create_user(email, password, **extra_fields)


class User(AbstractUser):
    username = None  # Remove username field since we use email as USERNAME_FIELD
    email = models.EmailField(unique=True)

    ROLE_CHOICES = [
        ('recycler', 'Recycler'),
        ('buyer', 'Buyer'),
        ('vendor', 'Vendor'),
    ]

    role_choice = models.CharField(max_length=10, choices=ROLE_CHOICES)
    till_number = models.CharField(max_length=20, blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profile_pictures/', blank=True, null=True)

    USERNAME_FIELD = 'email'  # use email instead of username
    REQUIRED_FIELDS = []  # Email and password are required by default

    objects = CustomUserManager()

    def __str__(self):
        full_name = f"{self.first_name} {self.last_name}".strip()
        return full_name if full_name else self.email