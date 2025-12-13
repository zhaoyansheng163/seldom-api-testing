"""
requests doc: https://requests.readthedocs.io/en/master/
"""
import seldom
from seldom import label, data


class TestLabel(seldom.TestCase):
    """
    测试标签
    """

    @label("put")
    def test_put_method(self):
        """
        PUT请求
        """
        self.put('/posts/1', json={'id': 1, 'title': 'foo', 'body': 'bar', 'userId': 1})
        self.assertStatusCode(200)

    @label("post")
    def test_post_method(self):
        """
        POST请求
        """
        self.post('/posts', data={'title': 'foo', 'body': 'bar', 'userId': 1})
        self.assertStatusCode(201)

    @data([
        ("case_one", "1"),
        ("case_two", "2"),
        ("case_three", "3"),
    ])
    @label("get")
    def test_get_method(self, _, value):
        """
        GET请求，参数化
        """
        self.get(f"/posts/{value}")
        self.assertStatusCode(200)



if __name__ == '__main__':
    seldom.main(debug=True, base_url="https://jsonplaceholder.typicode.com")

