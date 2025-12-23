import unittest
from src.models.notification import Notification

def make_notification():
    return Notification(notification_id='testid', message='msg', title='title', ServiceID=None, type_id='typeid')

class TestNotificationModel(unittest.TestCase):
    def test_notification_creation(self):
        n = make_notification()
        self.assertEqual(n.message, 'msg')
        self.assertEqual(n.title, 'title')
        self.assertEqual(n.type_id, 'typeid')

if __name__ == '__main__':
    unittest.main()
