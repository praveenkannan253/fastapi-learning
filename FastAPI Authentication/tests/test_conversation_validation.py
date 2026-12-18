from app.core.security import create_access_token

def get_auth_headers(user):
    token=create_access_token(user_id=str(user.id))
    return{
        "Authorization":f"Bearer {token}"
    }

def test_create_conversation_rejects_empty_title(
        client,
        alice
):
    response=client.post(
        "/conversations/",
        json={"title": ""},
        headers=get_auth_headers(alice)
    )
    assert response.status_code == 422

def test_create_conversation_rejects_long_title(
        client,
        alice
):
    response=client.post(
        "/conversations/",
        json={"title": "A"*151},
        headers=get_auth_headers(alice)
    )
    assert response.status_code == 422

def test_create_conversation_rejects_whitespace_title(
        client,
        alice
):
    response=client.post(
        "/conversations/",
        json={"title": "       "},
        headers=get_auth_headers(alice)
    )
    assert response.status_code == 422

def test_create_conversation_strips_extra_spaces(
        client,
        alice
):
    response=client.post(
        "/conversations/",
        json={"title": "    My AI Chatbot   "},
        headers=get_auth_headers(alice)
    )
    assert response.status_code == 201
    assert response.json()["title"]=="My AI Chatbot"