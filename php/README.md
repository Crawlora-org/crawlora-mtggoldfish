# Crawlora MTGGoldfish API client for PHP (`crawlora/mtggoldfish`)

This PHP package calls Crawlora's hosted MTGGoldfish API at `https://api.crawlora.net/api/v1`. It exposes 18 endpoints covering Magic card prices, deck search, tournament results, and format metagames. It does not call or scrape MTGGoldfish directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-php-pricing)

## Install

```sh
composer require crawlora/mtggoldfish
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Mtggoldfish\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("mtggoldfish-autocomplete", ['q' => 'Lightning Bolt']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 18 API operations.

## Supported MTGGoldfish API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-mtggoldfish/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-mtggoldfish). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-mtggoldfish/blob/main/docs/usage.md).
