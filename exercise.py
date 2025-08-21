import requests

# JSONPlaceholder API (fake REST API for testing)
BASE_URL = "https://jsonplaceholder.typicode.com"

def get_posts():
    """GET request - Retrieve data"""
    response = requests.get(f"{BASE_URL}/posts")
    print(f"Status Code: {response.status_code}")
    print(f"Number of posts: {len(response.json())}")
    return response.json()

def create_post():
    """POST request - Create new data"""
    new_post = {
        "title": "My First Task",
        "body": "Learn Django development",
        "userId": 1
    }
    response = requests.post(f"{BASE_URL}/posts", json=new_post)
    print(f"Status Code: {response.status_code}")
    print(f"Created post ID: {response.json()['id']}")

def update_post(post_id):
    """PUT request - Update existing data"""
    updated_post = {
        "id": post_id,
        "title": "Updated Task",
        "body": "Master Django development",
        "userId": 1
    }
    response = requests.put(f"{BASE_URL}/posts/{post_id}", json=updated_post)
    print(f"Status Code: {response.status_code}")

def delete_post(post_id):
    """DELETE request - Remove data"""
    response = requests.delete(f"{BASE_URL}/posts/{post_id}")
    print(f"Status Code: {response.status_code}")

if __name__ == "__main__":
    get_posts()
    create_post()
    update_post(1)
    delete_post(1)