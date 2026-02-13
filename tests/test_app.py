import unittest
from flask import Flask

class FlaskAppTestCase(unittest.TestCase):
    def setUp(self):
        self.app = Flask(__name__)
        self.client = self.app.test_client()

    def test_home_page(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Hello, World!', response.data)

    def test_404_error(self):
        response = self.client.get('/nonexistent')
        self.assertEqual(response.status_code, 404)

    def test_post_method_not_allowed(self):
        response = self.client.post('/')
        self.assertEqual(response.status_code, 405)

if __name__ == '__main__':
    unittest.main()