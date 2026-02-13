import unittest
from flask import Flask, g

class FlaskContextTestCase(unittest.TestCase):
    def setUp(self):
        self.app = Flask(__name__)

    def test_app_context(self):
        with self.app.app_context():
            self.assertIsNotNone(g)

    def test_request_context(self):
        with self.app.test_request_context('/test'):  
            self.assertIsNotNone(g)

if __name__ == '__main__':
    unittest.main()