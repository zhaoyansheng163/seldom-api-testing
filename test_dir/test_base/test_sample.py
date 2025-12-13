"""
requests doc: https://requests.readthedocs.io/en/master/
"""
import seldom


class TestRequest(seldom.TestCase):
    """
    http api test demo
    """

    def test_put_method(self):
        """
        test put request
        """
        self.put('/posts/1', json={'id': 1, 'title': 'foo', 'body': 'bar', 'userId': 1})
        self.assertStatusCode(200)

    def test_post_method(self):
        """
        test post request
        """
        self.post('/posts', json={'title': 'foo', 'body': 'bar', 'userId': 1})
        self.assertStatusCode(201)

    def test_get_method(self):
        """
        test get request
        """
        self.get("/posts")
        self.assertStatusCode(200)

    def test_delete_method(self):
        """
        test delete request
        """
        self.delete('/posts/1')
        self.assertStatusCode(200)


if __name__ == '__main__':
    seldom.main(debug=True, base_url="https://jsonplaceholder.typicode.com")

