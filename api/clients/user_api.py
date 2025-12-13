from seldom.request import api
from seldom.request import HttpRequest


class UserApi(HttpRequest):

    @api(
        describe="获取登录用户名",
        status_code=201,
        ret="body",
        check={"userId": 1},
        debug=True
    )
    def user_account_login(self, username, password):
        """
        调用接口获得用户名
        :param username:
        :param password:
        """
        url = "/posts"
        json_data = {"title": username, "body": password, "userId": 1}
        r = self.post(url, json=json_data)
        return r


if __name__ == '__main__':
    c = UserApi()
    c.user_account_login("tom", "tom123")
