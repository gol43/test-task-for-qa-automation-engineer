import pytest

class TestPosts:

    @pytest.mark.parametrize("post_id,expected_status", [
        (1, 200),
        (100, 200),
        (101, 404),
    ])
    def test_get_post(self, session, base_url, post_id, expected_status):
        """Тест GET"""
        url = f"{base_url}/posts/{post_id}"
        response = session.get(url)
        assert response.status_code == expected_status

        if expected_status == 200:
            json_data = response.json()
            assert "id" in json_data
            assert "title" in json_data
            assert "body" in json_data
            assert json_data["id"] == post_id

    @pytest.mark.parametrize("data", [
        {"title": "foo",
         "body": "bar",
         "userId": 1},
        
        {"title": "hello",
         "body": "world",
         "userId": 2},
    ])
    def test_create_post(self, session, base_url, data):
        """Тест POST"""
        response = session.post(f"{base_url}/posts", json=data)
        assert response.status_code == 201
        json_data = response.json()
        for key in data:
            assert json_data[key] == data[key]

    def test_update_post(self, session, base_url):
        """Тест PUT"""
        post_id = 1
        
        update_data = {"title": "updated",
                       "body": "updated body",
                       "userId": 1}
        
        response = session.put(f"{base_url}/posts/{post_id}", json=update_data)
        assert response.status_code == 200
        json_data = response.json()
        for key in update_data:
            assert json_data[key] == update_data[key]

    def test_delete_post(self, session, base_url):
        """Тест DELETE"""
        post_id = 1
        response = session.delete(f"{base_url}/posts/{post_id}")
        assert response.status_code == 200
