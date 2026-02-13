import unittest
from flask import Flask, jsonify
import asyncio

class AsyncFlaskAppTestCase(unittest.TestCase):
    def setUp(self):
        self.app = Flask(__name__)
        self.app.add_url_rule('/async', 'async_route', self.async_route)
        self.client = self.app.test_client()

    async def async_route(self):
        await asyncio.sleep(0.1)
        return jsonify({'message': 'Async response'})

    def test_async_route(self):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        response = self.client.get('/async')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Async response', response.data)

if __name__ == '__main__':
    unittest.main()