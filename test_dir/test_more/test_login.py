"""
AOM: https://seldomqa.github.io/api-testing/api_object.html
"""
import seldom
from api.clients.user_api import UserApi


class TestRequest(seldom.TestCase):

    def start(self):
        self.user = UserApi()

    def test_user_login(self):
        """
        test case
        """
        resp = self.user.user_account_login("tom", "tom123")
        self.assertEqual(resp, "tom123")


if __name__ == '__main__':
    seldom.main(debug=True, base_url="https://jsonplaceholder.typicode.com")
