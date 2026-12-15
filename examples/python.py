import os

from crawlora_ticketmaster import TicketmasterClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with TicketmasterClient(api_key=api_key) as client:
    search_events = client.search_events(q='basketball')
    print('search_events', search_events)
    discover_categories = client.discover_categories()
    print('discover_categories', discover_categories)
