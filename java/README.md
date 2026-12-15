# Crawlora MTGGoldfish API client for Java

The official Java client for Crawlora's hosted MTGGoldfish API. It exposes 18 endpoints covering Magic card prices, deck search, tournament results, and format metagames. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-mtggoldfish</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-java-console) to get an API key.

```java
import net.crawlora.mtggoldfish.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.autocomplete(Map.ofEntries(Map.entry("q", "Lightning Bolt")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported MTGGoldfish API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-mtggoldfish/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-mtggoldfish)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-java-api-docs)
