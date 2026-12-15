"""Typed MTGGoldfish client for the Crawlora hosted API."""

from .platform import MTGGoldfishClient, AsyncMTGGoldfishClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = MTGGoldfishClient
AsyncClient = AsyncMTGGoldfishClient
__version__ = '0.1.0'
DISPLAY_NAME = 'MTGGoldfish'
PLATFORM = 'mtggoldfish'
CONTRACT_REVISION = 'sha256:61782cbe2a8f3b73612afed9a05841bac3286662ed368512e1158e6eacd644cf'

__all__ = [
    "MTGGoldfishClient", "AsyncMTGGoldfishClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
