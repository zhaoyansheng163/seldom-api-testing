import seldom


class TestRespData(seldom.TestCase):
    """
    Test response data
    """

    def test_resp_data(self):
        """
        Get the returned data
        """
        payload = {'title': 'foo', 'body': 'bar', 'userId': 1}
        self.post("/posts", json=payload)
        self.assertStatusCode(201)
        self.assertPath("title", "foo")
        self.assertPath("body", "bar")

    def test_data_dependency(self):
        """
        Test for interface data dependencies
        """
        self.get("/users/1")
        self.assertStatusCode(200)

        username = self.response["username"]
        payload = {'title': f'post by {username}', 'body': 'bar', 'userId': 1}
        self.post("/posts", json=payload)
        self.assertStatusCode(201)


if __name__ == '__main__':
    seldom.main(debug=True, base_url="https://jsonplaceholder.typicode.com")
