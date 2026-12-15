"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class MTGGoldfishClient(CrawloraClient):
    """Synchronous MTGGoldfish API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-mtggoldfish-python/0.1.0')
        super().__init__(*args, **kwargs)

    def archetype(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mtggoldfish-archetype', params, response_type=response_type, timeout=timeout, headers=headers)

    def autocomplete(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mtggoldfish-autocomplete', params, response_type=response_type, timeout=timeout, headers=headers)

    def card(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mtggoldfish-card', params, response_type=response_type, timeout=timeout, headers=headers)

    def card_decks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mtggoldfish-card-decks', params, response_type=response_type, timeout=timeout, headers=headers)

    def deck(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mtggoldfish-deck', params, response_type=response_type, timeout=timeout, headers=headers)

    def deck_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mtggoldfish-deck-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mtggoldfish-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def metagame(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mtggoldfish-metagame', params, response_type=response_type, timeout=timeout, headers=headers)

    def movers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mtggoldfish-movers', params, response_type=response_type, timeout=timeout, headers=headers)

    def price_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mtggoldfish-price-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def price_index(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mtggoldfish-price-index', params, response_type=response_type, timeout=timeout, headers=headers)

    def price_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mtggoldfish-price-list', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mtggoldfish-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def set(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mtggoldfish-set', params, response_type=response_type, timeout=timeout, headers=headers)

    def sets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mtggoldfish-sets', params, response_type=response_type, timeout=timeout, headers=headers)

    def staples(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mtggoldfish-staples', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournament(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mtggoldfish-tournament', params, response_type=response_type, timeout=timeout, headers=headers)

    def tournaments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mtggoldfish-tournaments', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncMTGGoldfishClient(AsyncCrawloraClient):
    """Asynchronous MTGGoldfish API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-mtggoldfish-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def archetype(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mtggoldfish-archetype', params, response_type=response_type, timeout=timeout, headers=headers)

    async def autocomplete(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mtggoldfish-autocomplete', params, response_type=response_type, timeout=timeout, headers=headers)

    async def card(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mtggoldfish-card', params, response_type=response_type, timeout=timeout, headers=headers)

    async def card_decks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mtggoldfish-card-decks', params, response_type=response_type, timeout=timeout, headers=headers)

    async def deck(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mtggoldfish-deck', params, response_type=response_type, timeout=timeout, headers=headers)

    async def deck_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mtggoldfish-deck-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mtggoldfish-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def metagame(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mtggoldfish-metagame', params, response_type=response_type, timeout=timeout, headers=headers)

    async def movers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mtggoldfish-movers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def price_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mtggoldfish-price-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def price_index(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mtggoldfish-price-index', params, response_type=response_type, timeout=timeout, headers=headers)

    async def price_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mtggoldfish-price-list', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mtggoldfish-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def set(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mtggoldfish-set', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mtggoldfish-sets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def staples(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mtggoldfish-staples', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournament(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mtggoldfish-tournament', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tournaments(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mtggoldfish-tournaments', params, response_type=response_type, timeout=timeout, headers=headers)
