import unittest
from flask import Flask, jsonify

class FlaskAppTestCase(unittest.TestCase):
    def setUp(self):
        self.app = Flask(__name__)
        self.client = self.app.test_client()

    def test_hello_world(self):
        @self.app.route('/')
        def hello():
            return 'Hello, World!'

        response = self.client.get('/')
        self.assertEqual(response.data, b'Hello, World!')
        self.assertEqual(response.status_code, 200)

    def test_json_response(self):
        @self.app.route('/json')
        def json_response():
            return jsonify(message='Hello, JSON!')

        response = self.client.get('/json')
        self.assertEqual(response.json, {'message': 'Hello, JSON!'})
        self.assertEqual(response.status_code, 200)

    def test_404_error(self):
        response = self.client.get('/nonexistent')
        self.assertEqual(response.status_code, 404)

if __name__ == '__main__':
    unittest.main()