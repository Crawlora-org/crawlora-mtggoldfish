# @crawlora-org/mtggoldfish — MTGGoldfish API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted MTGGoldfish API.
It exposes 18 API endpoints for Magic card prices, deck search, tournament results, and format metagames through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-javascript-homepage). It does not run a browser or scrape MTGGoldfish locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by MTGGoldfish or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-javascript-pricing)

## Install

```sh
npm install @crawlora-org/mtggoldfish
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { MTGGoldfishClient } from "@crawlora-org/mtggoldfish";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new MTGGoldfishClient({ apiKey });
const result1 = await client.autocomplete({ q: "Lightning Bolt" });
console.log(result1);
const result2 = await client.metagame({ format: "modern" });
console.log(result2);
```

The client also exports `Client` as an alias for `MTGGoldfishClient`. Operation
methods are available directly in camelCase and through the `mtggoldfish`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-mtggoldfish/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-mtggoldfish/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported MTGGoldfish API endpoints

This package exposes each route below as a direct method and through the `mtggoldfish` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-mtggoldfish/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
