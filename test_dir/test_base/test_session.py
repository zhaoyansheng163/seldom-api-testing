import seldom


class TestSession(seldom.TestCase):

    def start(self):
        self.s = self.Session()
        # Session functionality adapted for JSONPlaceholder
        pass

    def test_get_cookie(self):
        """get cookie"""
        self.s.get('/users')


if __name__ == '__main__':
    seldom.main(debug=True, base_url="https://jsonplaceholder.typicode.com")
