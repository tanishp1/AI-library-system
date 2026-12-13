from django.test import TestCase

from .models import User


class UserManagerTests(TestCase):
    def test_create_user_normalizes_email_and_sets_member_role(self):
        user = User.objects.create_user(
            email='library@EXAMPLE.COM',
            name='Library Member',
            password='strong-test-password',
        )

        self.assertEqual(user.email, 'library@example.com')
        self.assertEqual(user.role, User.Role.MEMBER)
        self.assertTrue(user.check_password('strong-test-password'))
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)

    def test_create_superuser_sets_admin_permissions(self):
        user = User.objects.create_superuser(
            email='admin@example.com',
            name='Library Admin',
            password='strong-test-password',
        )

        self.assertEqual(user.role, User.Role.ADMIN)
        self.assertTrue(user.is_staff)
        self.assertTrue(user.is_superuser)

# Create your tests here.
