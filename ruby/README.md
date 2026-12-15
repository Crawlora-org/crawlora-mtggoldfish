# Crawlora MTGGoldfish API client for Ruby (`crawlora-mtggoldfish`)

This Ruby gem calls Crawlora's hosted MTGGoldfish API at `https://api.crawlora.net/api/v1`. It exposes 18 endpoints covering Magic card prices, deck search, tournament results, and format metagames; it does not call or scrape MTGGoldfish directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-ruby-pricing)

## Install

```ruby
gem "crawlora-mtggoldfish"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/mtggoldfish"

client = Crawlora::Mtggoldfish::Client.new
result = client.request("mtggoldfish-autocomplete", JSON.parse("{\"q\": \"Lightning Bolt\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 18 API operations.

```ruby
client = Crawlora::Mtggoldfish::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported MTGGoldfish API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-mtggoldfish/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-mtggoldfish) for account setup, the API operation reference, and release history.
