# Example test for user model
import unittest
from src.models.user_models import User

class TestUserModel(unittest.TestCase):
    def test_user_creation(self):
        user = User(username='test', email='test@example.com')
        self.assertEqual(user.username, 'test')
        self.assertEqual(user.email, 'test@example.com')

if __name__ == '__main__':
    unittest.main()
