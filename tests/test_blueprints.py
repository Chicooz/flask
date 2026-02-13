import unittest
from flask import Flask, Blueprint, render_template_string

class BlueprintTestCase(unittest.TestCase):
    def setUp(self):
        self.app = Flask(__name__)
        self.client = self.app.test_client()

        simple_page = Blueprint('simple_page', __name__)

        @simple_page.route('/')
        def index():
            return render_template_string('<h1>Index Page</h1>')

        self.app.register_blueprint(simple_page)

    def test_blueprint_index(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Index Page', response.data)

if __name__ == '__main__':
    unittest.main()