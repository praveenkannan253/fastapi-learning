from app.models.conversation import Conversation
from app.core.security import create_access_token

def get_auth_headers(user):
    token=create_access_token(user_id=str(user.id))
    return{
        "Authorization":f'Bearer {token}'
    }

def test_user_can_only_see_own_conversation(
        client,
        db_session,
        alice,
        bob
):
    alice_conversation=Conversation(
        title="Alice's Conversation",
        user_id=alice.id
    )
    bob_conversation=Conversation(
        title="Bob's Conversation",
        user_id=bob.id
    )

    db_session.add_all([alice_conversation,bob_conversation])
    db_session.commit()

    response=client.get(
        '/conversations/',
        headers=get_auth_headers(alice)
    )

    assert response.status_code==200
    conversations=response.json()
    assert len(conversations)==1
    assert conversations[0]["title"]=="Alice's Conversation"
    assert conversations[0]["user_id"]==alice.id

def test_user_can_access_own_conversation(
        client,
        db_session,
        alice
):
    conversation=Conversation(
        title="Alice's Private Conversation",
        user_id=alice.id
    )

    db_session.add(conversation)
    db_session.commit()
    db_session.refresh(conversation)

    response=client.get(
        f"/conversations/{conversation.id}",
        headers=get_auth_headers(alice)
    )

    assert response.status_code==200
    assert response.json()["title"]=="Alice's Private Conversation"
    assert response.json()["user_id"]==alice.id


def test_user_cannot_access_others_conversation(
        client,
        db_session,
        alice,
        bob
):
    conversation=Conversation(
        title="Bob's Private Conversation",
        user_id=bob.id
    )

    db_session.add(conversation)
    db_session.commit()
    db_session.refresh(conversation)

    response=client.get(
        f"/conversations/{conversation.id}",
        headers=get_auth_headers(alice)
    )

    assert response.status_code==404


def test_user_cannot_delete_others_conversation(
        client,
        db_session,
        alice,
        bob
):
    bob_conversation=Conversation(
        title="Bob's Private Conversation",
        user_id=bob.id
    )

    db_session.add(bob_conversation)
    db_session.commit()
    db_session.refresh(bob_conversation)

    response=client.delete(
        f"/conversations/{bob_conversation.id}",
        headers=get_auth_headers(alice)
    )

    assert response.status_code==404

    bob_convo=db_session.query(Conversation).filter(
        Conversation.id==bob_conversation.id
    ).first()

    assert bob_convo is not None


def test_get_nonexistent_conversation(client, alice):
    headers = get_auth_headers(alice)

    response = client.get(
        "/conversations/999999",
        headers=headers
    )

    assert response.status_code == 404


def test_get_conversation_without_token(client):
    response = client.get("/conversations/1")

    assert response.status_code == 401


def test_delete_nonexistent_conversation(client, alice):
    headers = get_auth_headers(alice)

    response = client.delete(
        "/conversations/999999",
        headers=headers
    )

    assert response.status_code == 404
