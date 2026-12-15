"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class TicketmasterClient(CrawloraClient):
    """Synchronous Ticketmaster API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-ticketmaster-python/0.1.0')
        super().__init__(*args, **kwargs)

    def attraction(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ticketmaster-attraction', params, response_type=response_type, timeout=timeout, headers=headers)

    def attraction_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ticketmaster-attraction-events', params, response_type=response_type, timeout=timeout, headers=headers)

    def attraction_related(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ticketmaster-attraction-related', params, response_type=response_type, timeout=timeout, headers=headers)

    def attraction_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ticketmaster-attraction-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def discover_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ticketmaster-discover-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def discover_category_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ticketmaster-discover-category-events', params, response_type=response_type, timeout=timeout, headers=headers)

    def discover_cities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ticketmaster-discover-cities', params, response_type=response_type, timeout=timeout, headers=headers)

    def discover_city_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ticketmaster-discover-city-events', params, response_type=response_type, timeout=timeout, headers=headers)

    def event(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ticketmaster-event', params, response_type=response_type, timeout=timeout, headers=headers)

    def search_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ticketmaster-search-events', params, response_type=response_type, timeout=timeout, headers=headers)

    def suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ticketmaster-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    def trending_attractions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ticketmaster-trending-attractions', params, response_type=response_type, timeout=timeout, headers=headers)

    def venue(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ticketmaster-venue', params, response_type=response_type, timeout=timeout, headers=headers)

    def venue_enhanced_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ticketmaster-venue-enhanced-details', params, response_type=response_type, timeout=timeout, headers=headers)

    def venue_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('ticketmaster-venue-events', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncTicketmasterClient(AsyncCrawloraClient):
    """Asynchronous Ticketmaster API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-ticketmaster-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def attraction(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ticketmaster-attraction', params, response_type=response_type, timeout=timeout, headers=headers)

    async def attraction_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ticketmaster-attraction-events', params, response_type=response_type, timeout=timeout, headers=headers)

    async def attraction_related(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ticketmaster-attraction-related', params, response_type=response_type, timeout=timeout, headers=headers)

    async def attraction_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ticketmaster-attraction-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def discover_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ticketmaster-discover-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def discover_category_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ticketmaster-discover-category-events', params, response_type=response_type, timeout=timeout, headers=headers)

    async def discover_cities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ticketmaster-discover-cities', params, response_type=response_type, timeout=timeout, headers=headers)

    async def discover_city_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ticketmaster-discover-city-events', params, response_type=response_type, timeout=timeout, headers=headers)

    async def event(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ticketmaster-event', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ticketmaster-search-events', params, response_type=response_type, timeout=timeout, headers=headers)

    async def suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ticketmaster-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trending_attractions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ticketmaster-trending-attractions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def venue(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ticketmaster-venue', params, response_type=response_type, timeout=timeout, headers=headers)

    async def venue_enhanced_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ticketmaster-venue-enhanced-details', params, response_type=response_type, timeout=timeout, headers=headers)

    async def venue_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('ticketmaster-venue-events', params, response_type=response_type, timeout=timeout, headers=headers)
