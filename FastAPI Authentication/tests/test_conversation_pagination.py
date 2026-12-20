from app.core.security import create_access_token
import pytest

def get_auth_headers(user):
    token=create_access_token(user_id=str(user.id))
    return {"Authorization":f"Bearer {token}"}

def test_conversation_pagination_limit(client,alice):
    headers=get_auth_headers(alice)

    #create 12 conversations
    for i in range(12):
        response=client.post(
            "/conversations/",
            json={"title":f"Conversation {i+1}"},
            headers=headers
        )

        assert response.status_code==201

    response=client.get(
        "/conversations/?skip=0&limit=5",
        headers=headers
    )
    assert response.status_code==200
    assert len(response.json())==5

def test_conversation_pagination_skip(client,alice):
    headers=get_auth_headers(alice)

    #create 12 conversations
    for i in range(12):
        response=client.post(
            "/conversations/",
            json={"title":f"Conversation {i+1}"},
            headers=headers
        )

        

    response=client.get(
        "/conversations/?skip=5&limit=5",
        headers=headers
    )
    assert response.status_code==200
    assert len(response.json())==5
    assert response.json()[0]["title"]=="Conversation 6"

def test_conversation_pagination_last_page(client,alice):
    headers=get_auth_headers(alice)

    #create 12 conversations
    for i in range(12):
        response=client.post(
            "/conversations/",
            json={"title":f"Conversation {i+1}"},
            headers=headers
        )

       
    response=client.get(
        "/conversations/?skip=10&limit=5",
        headers=headers
    )
    assert response.status_code==200
    assert len(response.json())==2

@pytest.mark.parametrize(
        "skip,limit",
        [
            (-1,10),
            (0,0),
            (0,-5),
            (0,101)
        ]
)
def test_invalid_pagination_parameters(client,alice,skip,limit):
    headers=get_auth_headers(alice)
    response=client.get(
        f"/conversations/?skip={skip}&limit={limit}",
        headers=headers
    )
    assert response.status_code==422