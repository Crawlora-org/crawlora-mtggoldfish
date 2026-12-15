# MTGGoldfish API endpoint reference and client usage

This reference lists all 18 public MTGGoldfish API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/mtggoldfish`, `crawlora-mtggoldfish`, and `crawlora-mtggoldfish` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape MTGGoldfish locally; Crawlora is independent from and not endorsed by MTGGoldfish or its owners.

The package tracks the public API contract revision `sha256:61782cbe2a8f3b73612afed9a05841bac3286662ed368512e1158e6eacd644cf` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `mtggoldfish`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `archetype` | `archetype` | `mtggoldfish.archetype` | `GET /mtggoldfish/archetype` | `archetype` (query, required) | Get an MTGGoldfish archetype |
| `autocomplete` | `autocomplete` | `mtggoldfish.autocomplete` | `GET /mtggoldfish/autocomplete` | `q` (query, required) | Autocomplete MTGGoldfish card names |
| `card` | `card` | `mtggoldfish.card` | `GET /mtggoldfish/card` | `path` (query, required) | Get an MTGGoldfish card price page |
| `cardDecks` | `card_decks` | `mtggoldfish.card_decks` | `GET /mtggoldfish/card-decks` | `card_id` (query, required), `formats` (query, optional) | Get MTGGoldfish archetypes that play a card |
| `deck` | `deck` | `mtggoldfish.deck` | `GET /mtggoldfish/deck` | `id` (query, required), `type` (query, optional; values: `paper`, `online`, `arena`) | Get an MTGGoldfish decklist |
| `deckSearch` | `deck_search` | `mtggoldfish.deck_search` | `GET /mtggoldfish/deck-search` | `query` (query, optional), `name` (query, optional), `format` (query, optional; values: `standard`, `modern`, `pioneer`, `historic`, `explorer`, `timeless`, `alchemy`, `pauper`, `legacy`, `vintage`, `penny_dreadful`, `premodern`, `duel_commander`, `commander`, `brawl`, `arena_singleton`, `gladiator`, `artisan_historic`, `cascade`, `oathbreaker`, `canadian_highlander`, `old_school`, `no_banned_list_modern`, `frontier`, `tiny_leaders`, `limited`, `block`, `free_form`), `types` (query, optional), `player` (query, optional), `date_from` (query, optional), `date_to` (query, optional), `card` (query, optional), `card_quantity` (query, optional), `card_board` (query, optional; values: `maindeck`, `sideboard`, `commander`), `card2` (query, optional), `card2_quantity` (query, optional), `card2_board` (query, optional; values: `maindeck`, `sideboard`, `commander`), `page` (query, optional) | Search MTGGoldfish decks |
| `filters` | `filters` | `mtggoldfish.filters` | `GET /mtggoldfish/filters` | — | List MTGGoldfish filter values |
| `metagame` | `metagame` | `mtggoldfish.metagame` | `GET /mtggoldfish/metagame` | `format` (query, required; values: `standard`, `modern`, `pioneer`, `historic`, `explorer`, `timeless`, `alchemy`, `pauper`, `legacy`, `vintage`, `penny_dreadful`, `premodern`, `duel_commander`, `commander`, `brawl`), `page` (query, optional) | Get an MTGGoldfish format metagame |
| `movers` | `movers` | `mtggoldfish.movers` | `GET /mtggoldfish/movers` | `type` (query, optional; values: `paper`, `online`), `scope` (query, optional), `direction` (query, optional; values: `winners`, `losers`), `period` (query, optional; values: `dod`, `wow`) | Get MTGGoldfish price movers |
| `priceHistory` | `price_history` | `mtggoldfish.price_history` | `GET /mtggoldfish/price-history` | `id` (query, required), `kind` (query, optional; values: `card`, `set`), `type` (query, optional; values: `paper`, `online`) | Get MTGGoldfish price history |
| `priceIndex` | `price_index` | `mtggoldfish.price_index` | `GET /mtggoldfish/price-index` | `index` (query, required; values: `WOE_EOE`, `pioneer`, `modern`, `legacy`, `vintage`, `PAUPER`, `RESERVED_LIST`), `type` (query, optional; values: `paper`, `online`) | Get an MTGGoldfish price index |
| `priceList` | `price_list` | `mtggoldfish.price_list` | `GET /mtggoldfish/price-list` | `list` (query, required; values: `standard`, `pioneer`, `modern_one`, `modern_two`, `legacy_one`, `legacy_two`, `special`, `boosters`), `type` (query, optional; values: `paper`, `online`) | Get an MTGGoldfish price list |
| `search` | `search` | `mtggoldfish.search` | `GET /mtggoldfish/search` | `query` (query, required), `mode` (query, optional; values: `cards`, `printings`, `decks`, `tournaments`), `sort_by` (query, optional; values: `name`, `set`, `rarity`), `sort_direction` (query, optional; values: `asc`, `desc`), `page` (query, optional) | Search MTGGoldfish cards, decks and tournaments |
| `set` | `set` | `mtggoldfish.set` | `GET /mtggoldfish/set` | `set` (query, required), `subset` (query, optional) | Get an MTGGoldfish set price list |
| `sets` | `sets` | `mtggoldfish.sets` | `GET /mtggoldfish/sets` | — | List MTGGoldfish sets |
| `staples` | `staples` | `mtggoldfish.staples` | `GET /mtggoldfish/staples` | `format` (query, required; values: `standard`, `modern`, `pioneer`, `historic`, `explorer`, `timeless`, `alchemy`, `pauper`, `legacy`, `vintage`, `penny_dreadful`, `premodern`, `duel_commander`), `category` (query, optional; values: `all`, `creatures`, `spells`, `lands`) | Get MTGGoldfish format staples |
| `tournament` | `tournament` | `mtggoldfish.tournament` | `GET /mtggoldfish/tournament` | `id` (query, required) | Get an MTGGoldfish tournament |
| `tournaments` | `tournaments` | `mtggoldfish.tournaments` | `GET /mtggoldfish/tournaments` | `name` (query, optional), `format` (query, optional; values: `standard`, `modern`, `pioneer`, `historic`, `explorer`, `timeless`, `alchemy`, `pauper`, `legacy`, `vintage`, `penny_dreadful`, `premodern`), `date_from` (query, optional), `date_to` (query, optional), `page` (query, optional) | Search MTGGoldfish tournaments |

## Client forms

- JavaScript: import `MTGGoldfishClient` (also exported as `Client`) from `@crawlora-org/mtggoldfish`; use `new MTGGoldfishClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `MTGGoldfishClient` (also exported as `Client`) from `crawlora_mtggoldfish`; use `with MTGGoldfishClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncMTGGoldfishClient`, used with `async with` and `await`.
- Rust: add `crawlora-mtggoldfish` with Cargo; import `Client` and the generated operation parameter struct, then call `client.mtggoldfish.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-mtggoldfish/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
