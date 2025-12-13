"""
assert method:
 * assertJSON()
 * assertSchema()
 * assertPath()
"""
import seldom


class TestAssert(seldom.TestCase):
    """
    Test Assert
    """

    def test_json_assert(self):
        """
        JSON data assertion.
        """
        self.get("/posts/1")
        self.assertStatusCode(200)
        assert_data = {"userId": 1, "id": 1}
        self.assertJSON(assert_data)

    def test_schema_assert(self):
        """
        json-schema assertion.
        """
        self.get("/posts/1")
        self.assertStatusCode(200)
        # 数据校验
        schema = {
            "type": "object",
            "properties": {
                "userId": {"type": "number"},
                "id": {"type": "number"},
                "title": {"type": "string"},
                "body": {"type": "string"}
            },
            "required": ["userId", "id", "title", "body"]
        }
        self.assertSchema(schema)

    def test_path_assert(self):
        """
        JMESPath assertion.
        """
        self.get('/posts/1')
        self.assertPath("id", 1)


if __name__ == '__main__':
    seldom.main(debug=True, base_url="https://jsonplaceholder.typicode.com")
