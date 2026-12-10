import asyncio

import httpx

from app.main import app


def test_notes_endpoints_return_expected_shapes() -> None:
    async def check() -> None:
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url='http://test') as client:
            response = await client.get('/notes')
            assert response.status_code == 200
            assert isinstance(response.json(), list)

            response = await client.post('/notes', json={'title': 'A note', 'content': 'Details'})
            assert response.status_code == 201
            assert response.json()['title'] == 'A note'
            assert response.json()['content'] == 'Details'

    asyncio.run(check())


def test_note_requires_content() -> None:
    async def check() -> None:
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url='http://test') as client:
            response = await client.post('/notes', json={'title': 'A note'})
            assert response.status_code == 422

    asyncio.run(check())
