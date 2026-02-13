import unittest
from flask import Flask, jsonify
import asyncio

class AsyncTestCase(unittest.TestCase):
    def setUp(self):
        self.app = Flask(__name__)

        @self.app.route('/async')
        async def async_route():
            await asyncio.sleep(0.1)
            return jsonify({'message': 'Async response'})

        self.client = self.app.test_client()

    def test_async_route(self):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        response = self.client.get('/async')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {'message': 'Async response'})

if __name__ == '__main__':
    unittest.main()