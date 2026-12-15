"""Typed Ticketmaster client for the Crawlora hosted API."""

from .platform import TicketmasterClient, AsyncTicketmasterClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = TicketmasterClient
AsyncClient = AsyncTicketmasterClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Ticketmaster'
PLATFORM = 'ticketmaster'
CONTRACT_REVISION = 'sha256:b1cdd3aebc8f0187ee294868319a1de6fd692920585804dd6537b17e313767cd'

__all__ = [
    "TicketmasterClient", "AsyncTicketmasterClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
