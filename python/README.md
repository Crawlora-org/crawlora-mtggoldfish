# crawlora-mtggoldfish — MTGGoldfish API client for Python

Python client for Crawlora's hosted MTGGoldfish API. It exposes 18 API endpoints covering Magic card prices, deck search, tournament results, and format metagames. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-python-homepage); the package does not run a browser or scrape
MTGGoldfish locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
MTGGoldfish or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-python-pricing)

## Install

```sh
python -m pip install crawlora-mtggoldfish
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_mtggoldfish import MTGGoldfishClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with MTGGoldfishClient(api_key=api_key) as client:
    result_1 = client.autocomplete(q='Lightning Bolt')
    print(result_1)
    result_2 = client.metagame(format='modern')
    print(result_2)
```

The package also exports `Client` as an alias for `MTGGoldfishClient`. Operation
methods are available directly in snake_case and through the `mtggoldfish`
group. The async package client is `AsyncMTGGoldfishClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-mtggoldfish/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-mtggoldfish/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_mtggoldfish import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.autocomplete(q='Lightning Bolt')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-mtggoldfish/blob/main/examples/python.py) for a complete usage example.

## Supported MTGGoldfish API endpoints

This package exposes every route below through direct snake_case methods and the `mtggoldfish` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-mtggoldfish/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/mtggoldfish/archetype` | `mtggoldfish-archetype` | Get an MTGGoldfish archetype |
| `GET` | `/mtggoldfish/autocomplete` | `mtggoldfish-autocomplete` | Autocomplete MTGGoldfish card names |
| `GET` | `/mtggoldfish/card` | `mtggoldfish-card` | Get an MTGGoldfish card price page |
| `GET` | `/mtggoldfish/card-decks` | `mtggoldfish-card-decks` | Get MTGGoldfish archetypes that play a card |
| `GET` | `/mtggoldfish/deck` | `mtggoldfish-deck` | Get an MTGGoldfish decklist |
| `GET` | `/mtggoldfish/deck-search` | `mtggoldfish-deck-search` | Search MTGGoldfish decks |
| `GET` | `/mtggoldfish/filters` | `mtggoldfish-filters` | List MTGGoldfish filter values |
| `GET` | `/mtggoldfish/metagame` | `mtggoldfish-metagame` | Get an MTGGoldfish format metagame |
| `GET` | `/mtggoldfish/movers` | `mtggoldfish-movers` | Get MTGGoldfish price movers |
| `GET` | `/mtggoldfish/price-history` | `mtggoldfish-price-history` | Get MTGGoldfish price history |
| `GET` | `/mtggoldfish/price-index` | `mtggoldfish-price-index` | Get an MTGGoldfish price index |
| `GET` | `/mtggoldfish/price-list` | `mtggoldfish-price-list` | Get an MTGGoldfish price list |
| `GET` | `/mtggoldfish/search` | `mtggoldfish-search` | Search MTGGoldfish cards, decks and tournaments |
| `GET` | `/mtggoldfish/set` | `mtggoldfish-set` | Get an MTGGoldfish set price list |
| `GET` | `/mtggoldfish/sets` | `mtggoldfish-sets` | List MTGGoldfish sets |
| `GET` | `/mtggoldfish/staples` | `mtggoldfish-staples` | Get MTGGoldfish format staples |
| `GET` | `/mtggoldfish/tournament` | `mtggoldfish-tournament` | Get an MTGGoldfish tournament |
| `GET` | `/mtggoldfish/tournaments` | `mtggoldfish-tournaments` | Search MTGGoldfish tournaments |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
