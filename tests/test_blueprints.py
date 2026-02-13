import unittest
from flask import Flask, Blueprint

class FlaskBlueprintTestCase(unittest.TestCase):
    def setUp(self):
        self.app = Flask(__name__)
        self.blueprint = Blueprint('test', __name__)

        @self.blueprint.route('/blueprint')
        def blueprint_route():
            return 'Blueprint Response'

        self.app.register_blueprint(self.blueprint)
        self.client = self.app.test_client()

    def test_blueprint_route(self):
        response = self.client.get('/blueprint')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Blueprint Response', response.data)

if __name__ == '__main__':
    unittest.main()