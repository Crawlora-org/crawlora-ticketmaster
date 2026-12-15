# crawlora-ticketmaster — Ticketmaster API client for Python

Python client for Crawlora's hosted Ticketmaster API. It exposes 15 API endpoints covering event discovery, attractions, venues, and city and category event listings. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-python-homepage); the package does not run a browser or scrape
Ticketmaster locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Ticketmaster or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-python-pricing)

## Install

```sh
python -m pip install crawlora-ticketmaster
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_ticketmaster import TicketmasterClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with TicketmasterClient(api_key=api_key) as client:
    result_1 = client.search_events(q='basketball')
    print(result_1)
    result_2 = client.discover_categories()
    print(result_2)
```

The package also exports `Client` as an alias for `TicketmasterClient`. Operation
methods are available directly in snake_case and through the `ticketmaster`
group. The async package client is `AsyncTicketmasterClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-ticketmaster/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-ticketmaster/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_ticketmaster import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search_events(q='basketball')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-ticketmaster/blob/main/examples/python.py) for a complete usage example.

## Supported Ticketmaster API endpoints

This package exposes every route below through direct snake_case methods and the `ticketmaster` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-ticketmaster/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/ticketmaster/attraction` | `ticketmaster-attraction` | Get a Ticketmaster attraction |
| `GET` | `/ticketmaster/attraction-events` | `ticketmaster-attraction-events` | List an attraction's Ticketmaster events |
| `GET` | `/ticketmaster/attraction-related` | `ticketmaster-attraction-related` | List a Ticketmaster attraction's related attractions |
| `GET` | `/ticketmaster/attraction-reviews` | `ticketmaster-attraction-reviews` | List a Ticketmaster attraction's fan reviews |
| `GET` | `/ticketmaster/discover-categories` | `ticketmaster-discover-categories` | List Ticketmaster discover categories |
| `GET` | `/ticketmaster/discover-category-events` | `ticketmaster-discover-category-events` | List events in a Ticketmaster discover category |
| `GET` | `/ticketmaster/discover-cities` | `ticketmaster-discover-cities` | List Ticketmaster discover cities |
| `GET` | `/ticketmaster/discover-city-events` | `ticketmaster-discover-city-events` | List events in a Ticketmaster discover city |
| `GET` | `/ticketmaster/event` | `ticketmaster-event` | Get a Ticketmaster event |
| `GET` | `/ticketmaster/search-events` | `ticketmaster-search-events` | Search Ticketmaster events |
| `GET` | `/ticketmaster/suggest` | `ticketmaster-suggest` | Suggest Ticketmaster artists, events, and venues |
| `GET` | `/ticketmaster/trending-attractions` | `ticketmaster-trending-attractions` | List trending Ticketmaster attractions |
| `GET` | `/ticketmaster/venue` | `ticketmaster-venue` | Get a Ticketmaster venue |
| `GET` | `/ticketmaster/venue-enhanced-details` | `ticketmaster-venue-enhanced-details` | Get a Ticketmaster venue's enhanced branding details |
| `GET` | `/ticketmaster/venue-events` | `ticketmaster-venue-events` | List a venue's Ticketmaster events |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
