from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth import get_user_model

User = get_user_model()

class UserModelTests(TestCase):

    def test_create_user_successfully(self):
        user = User.objects.create_user(
            email="dananit@gmail.com",
            password="danait123",
            first_name="danait",
            last_name="danu",
            role="buyer"
        )
        self.assertEqual(user.email, "dananit@gmail.com")
        self.assertEqual(user.first_name, "danait")
        self.assertEqual(user.last_name, "danu")
        self.assertEqual(user.role, "buyer")
        self.assertTrue(user.check_password("danait123"))

    def test_create_user_without_email_raises_error(self):
        with self.assertRaisesMessage(ValueError, "Email must be provided"):
            User.objects.create_user(
                email=None,
                password="semahl123",
                first_name="Semhal",
                last_name="Estifanos",
                role="buyer"
            )

    def test_create_superuser_flags(self):
        admin = User.objects.create_superuser(
            email="elleni@gmail.com",
            password="elleni123",
            first_name="Elleni",
            last_name="Dawit",
            role="producer"
        )
        self.assertTrue(admin.is_staff)
        self.assertTrue(admin.is_superuser)
        self.assertEqual(admin.email, "elleni@gmail.com")

    def test_str_method_returns_full_name_or_email(self):
        user_with_name = User.objects.create_user(
            email="eyeru@gmail.com",
            password="eyeru1234",
            first_name="Eyeru",
            last_name="Yirga",
            role="recycler"
        )
        self.assertEqual(str(user_with_name), "Eyeru Yirga")

        user_without_name = User.objects.create_user(
            email="berissa@gmail.com",
            password="berissa123",
            first_name="",
            last_name="",
            role="buyer"
        )
        self.assertEqual(str(user_without_name), "berissa@gmail.com")

    def test_invalid_role_validation(self):
        user = User(
            email="abebe@gmail.com",
            password="somepassword",
            first_name="Abebe",
            last_name="Mulatu",
            role="invalid_role"
        )
        with self.assertRaises(ValidationError):
            user.full_clean()
