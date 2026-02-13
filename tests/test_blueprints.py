import unittest
from flask import Flask, Blueprint

class BlueprintTestCase(unittest.TestCase):
    def setUp(self):
        self.app = Flask(__name__)
        self.client = self.app.test_client()

    def test_blueprint_registration(self):
        bp = Blueprint('test', __name__)

        @bp.route('/bp')
        def bp_route():
            return 'Blueprint route'

        self.app.register_blueprint(bp)

        response = self.client.get('/bp')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, b'Blueprint route')

if __name__ == '__main__':
    unittest.main()