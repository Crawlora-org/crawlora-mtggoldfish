<?php

declare(strict_types=1);

namespace Crawlora\Mtggoldfish;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'mtggoldfish';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 18;
    public const OPERATION_IDS = ["mtggoldfish-archetype", "mtggoldfish-autocomplete", "mtggoldfish-card", "mtggoldfish-card-decks", "mtggoldfish-deck", "mtggoldfish-deck-search", "mtggoldfish-filters", "mtggoldfish-metagame", "mtggoldfish-movers", "mtggoldfish-price-history", "mtggoldfish-price-index", "mtggoldfish-price-list", "mtggoldfish-search", "mtggoldfish-set", "mtggoldfish-sets", "mtggoldfish-staples", "mtggoldfish-tournament", "mtggoldfish-tournaments"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"mtggoldfish-archetype": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-archetype", "method": "GET", "params": [{"description": "Archetype slug or numeric id from /mtggoldfish/metagame or /mtggoldfish/card-decks", "in": "query", "name": "archetype", "required": true, "type": "string", "x-example": "standard-mono-green-landfall-woe"}], "path": "/mtggoldfish/archetype", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "archetype", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-autocomplete": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-autocomplete", "method": "GET", "params": [{"description": "Card name text, up to 120 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "lightning bolt"}], "path": "/mtggoldfish/autocomplete", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-card": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-card", "method": "GET", "params": [{"description": "card_path from any MTGGoldfish route, or the card page URL", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/price/war-of-the-spark/207/nicol-bolas-dragon-god"}], "path": "/mtggoldfish/card", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-card-decks": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-card-decks", "method": "GET", "params": [{"description": "card_id from /mtggoldfish/card or /mtggoldfish/autocomplete", "in": "query", "name": "card_id", "required": true, "type": "string", "x-example": "Orcish Bowmasters [LTR]"}, {"description": "Comma-separated formats; defaults to every format. Values: standard, modern, pioneer, historic, explorer, timeless, alchemy, pauper, legacy, vintage, penny_dreadful, premodern, duel_commander, commander, brawl, historic_brawl", "in": "query", "name": "formats", "type": "string", "x-example": "modern,legacy"}], "path": "/mtggoldfish/card-decks", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "card_id", "required": true, "type": "string"}, {"in": "query", "name": "formats", "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-deck": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-deck", "method": "GET", "params": [{"description": "Numeric deck id from tournament, archetype or deck-search results", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "8037058"}, {"description": "Price tab; defaults to paper", "enum": ["paper", "online", "arena"], "in": "query", "name": "type", "type": "string"}], "path": "/mtggoldfish/deck", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["paper", "online", "arena"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-deck-search": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-deck-search", "method": "GET", "params": [{"description": "Advanced Query (up to 240 characters), the site's own syntax; replaces every simple filter below except page", "in": "query", "name": "query", "type": "string", "x-example": "format:modern usd<=200 date>=30d"}, {"description": "Deck name contains, up to 120 characters", "in": "query", "name": "name", "type": "string", "x-example": "landfall"}, {"description": "Deck format", "enum": ["standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern", "duel_commander", "commander", "brawl", "arena_singleton", "gladiator", "artisan_historic", "cascade", "oathbreaker", "canadian_highlander", "old_school", "no_banned_list_modern", "frontier", "tiny_leaders", "limited", "block", "free_form"], "in": "query", "name": "format", "type": "string"}, {"description": "Comma-separated deck sources (tournament, user); defaults to both", "in": "query", "name": "types", "type": "string", "x-example": "tournament"}, {"description": "Player or author name, up to 120 characters", "in": "query", "name": "player", "type": "string"}, {"description": "Start date YYYY-MM-DD; defaults to 14 days before date_to", "in": "query", "name": "date_from", "type": "string", "x-example": "2026-10-01"}, {"description": "End date YYYY-MM-DD; defaults to today", "in": "query", "name": "date_to", "type": "string", "x-example": "2026-11-16"}, {"description": "A card the deck must contain", "in": "query", "name": "card", "type": "string", "x-example": "Llanowar Elves"}, {"description": "Minimum copies of card, 1-99; defaults to 1", "in": "query", "name": "card_quantity", "type": "integer", "x-example": 4}, {"description": "Where card must be", "enum": ["maindeck", "sideboard", "commander"], "in": "query", "name": "card_board", "type": "string"}, {"description": "A second card the deck must contain", "in": "query", "name": "card2", "type": "string"}, {"description": "Minimum copies of card2, 1-99; defaults to 1", "in": "query", "name": "card2_quantity", "type": "integer"}, {"description": "Where card2 must be", "enum": ["maindeck", "sideboard", "commander"], "in": "query", "name": "card2_board", "type": "string"}, {"description": "Page, 1-500; defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/mtggoldfish/deck-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "name", "type": "string"}, {"enum": ["standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern", "duel_commander", "commander", "brawl", "arena_singleton", "gladiator", "artisan_historic", "cascade", "oathbreaker", "canadian_highlander", "old_school", "no_banned_list_modern", "frontier", "tiny_leaders", "limited", "block", "free_form"], "in": "query", "name": "format", "type": "string"}, {"in": "query", "name": "types", "type": "string"}, {"in": "query", "name": "player", "type": "string"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}, {"in": "query", "name": "card", "type": "string"}, {"in": "query", "name": "card_quantity", "type": "integer"}, {"enum": ["maindeck", "sideboard", "commander"], "in": "query", "name": "card_board", "type": "string"}, {"in": "query", "name": "card2", "type": "string"}, {"in": "query", "name": "card2_quantity", "type": "integer"}, {"enum": ["maindeck", "sideboard", "commander"], "in": "query", "name": "card2_board", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-filters": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-filters", "method": "GET", "params": [], "path": "/mtggoldfish/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mtggoldfish-metagame": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-metagame", "method": "GET", "params": [{"description": "Metagame format", "enum": ["standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern", "duel_commander", "commander", "brawl"], "in": "query", "name": "format", "required": true, "type": "string", "x-example": "modern"}, {"description": "Page, 1-500; defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/mtggoldfish/metagame", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern", "duel_commander", "commander", "brawl"], "in": "query", "name": "format", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-movers": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-movers", "method": "GET", "params": [{"description": "Price type; defaults to paper", "enum": ["paper", "online"], "in": "query", "name": "type", "type": "string"}, {"description": "all, a format (standard, modern, pioneer, pauper, legacy, vintage) or a lower-case set code from /mtggoldfish/sets; defaults to all", "in": "query", "name": "scope", "type": "string", "x-example": "standard"}, {"description": "Defaults to winners", "enum": ["winners", "losers"], "in": "query", "name": "direction", "type": "string"}, {"description": "Day over day or week over week; defaults to dod", "enum": ["dod", "wow"], "in": "query", "name": "period", "type": "string"}], "path": "/mtggoldfish/movers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["paper", "online"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "scope", "type": "string"}, {"enum": ["winners", "losers"], "in": "query", "name": "direction", "type": "string"}, {"enum": ["dod", "wow"], "in": "query", "name": "period", "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-price-history": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-price-history", "method": "GET", "params": [{"description": "card_id from /mtggoldfish/card or autocomplete, or a set price_history_id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "Llanowar Elves [FDN]"}, {"description": "card or set; defaults to card", "enum": ["card", "set"], "in": "query", "name": "kind", "type": "string"}, {"description": "Price type; defaults to paper", "enum": ["paper", "online"], "in": "query", "name": "type", "type": "string"}], "path": "/mtggoldfish/price-history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["card", "set"], "in": "query", "name": "kind", "type": "string"}, {"enum": ["paper", "online"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-price-index": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-price-index", "method": "GET", "params": [{"description": "Price index", "enum": ["WOE_EOE", "pioneer", "modern", "legacy", "vintage", "PAUPER", "RESERVED_LIST"], "in": "query", "name": "index", "required": true, "type": "string", "x-example": "modern"}, {"description": "Price type; defaults to paper", "enum": ["paper", "online"], "in": "query", "name": "type", "type": "string"}], "path": "/mtggoldfish/price-index", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["WOE_EOE", "pioneer", "modern", "legacy", "vintage", "PAUPER", "RESERVED_LIST"], "in": "query", "name": "index", "required": true, "type": "string"}, {"enum": ["paper", "online"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-price-list": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-price-list", "method": "GET", "params": [{"description": "Price list", "enum": ["standard", "pioneer", "modern_one", "modern_two", "legacy_one", "legacy_two", "special", "boosters"], "in": "query", "name": "list", "required": true, "type": "string", "x-example": "standard"}, {"description": "Price type; defaults to paper", "enum": ["paper", "online"], "in": "query", "name": "type", "type": "string"}], "path": "/mtggoldfish/price-list", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["standard", "pioneer", "modern_one", "modern_two", "legacy_one", "legacy_two", "special", "boosters"], "in": "query", "name": "list", "required": true, "type": "string"}, {"enum": ["paper", "online"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-search": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-search", "method": "GET", "params": [{"description": "Search text, up to 120 characters", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "lightning bolt"}, {"description": "What to search; defaults to printings", "enum": ["cards", "printings", "decks", "tournaments"], "in": "query", "name": "mode", "type": "string"}, {"description": "Order of the card modes; defaults to name", "enum": ["name", "set", "rarity"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Direction of the card modes; defaults to asc", "enum": ["asc", "desc"], "in": "query", "name": "sort_direction", "type": "string"}, {"description": "Page, 1-500; defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/mtggoldfish/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"enum": ["cards", "printings", "decks", "tournaments"], "in": "query", "name": "mode", "type": "string"}, {"enum": ["name", "set", "rarity"], "in": "query", "name": "sort_by", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sort_direction", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-set": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-set", "method": "GET", "params": [{"description": "Set slug from /mtggoldfish/sets", "in": "query", "name": "set", "required": true, "type": "string", "x-example": "Bloomburrow"}, {"description": "Subset slug from the subsets list of this route; defaults to the main set", "in": "query", "name": "subset", "type": "string", "x-example": "Main Set Foils"}], "path": "/mtggoldfish/set", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set", "required": true, "type": "string"}, {"in": "query", "name": "subset", "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-sets": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-sets", "method": "GET", "params": [], "path": "/mtggoldfish/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mtggoldfish-staples": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-staples", "method": "GET", "params": [{"description": "Staples format", "enum": ["standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern", "duel_commander"], "in": "query", "name": "format", "required": true, "type": "string", "x-example": "modern"}, {"description": "Defaults to all", "enum": ["all", "creatures", "spells", "lands"], "in": "query", "name": "category", "type": "string"}], "path": "/mtggoldfish/staples", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern", "duel_commander"], "in": "query", "name": "format", "required": true, "type": "string"}, {"enum": ["all", "creatures", "spells", "lands"], "in": "query", "name": "category", "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-tournament": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-tournament", "method": "GET", "params": [{"description": "Tournament id or slug from /mtggoldfish/tournaments", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "68018"}], "path": "/mtggoldfish/tournament", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-tournaments": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-tournaments", "method": "GET", "params": [{"description": "Event name contains, up to 120 characters", "in": "query", "name": "name", "type": "string", "x-example": "Challenge"}, {"description": "Tournament format", "enum": ["standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern"], "in": "query", "name": "format", "type": "string"}, {"description": "Start date YYYY-MM-DD; defaults to 14 days before date_to", "in": "query", "name": "date_from", "type": "string", "x-example": "2026-10-01"}, {"description": "End date YYYY-MM-DD; defaults to today", "in": "query", "name": "date_to", "type": "string", "x-example": "2026-11-16"}, {"description": "Page, 1-500; defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/mtggoldfish/tournaments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "name", "type": "string"}, {"enum": ["standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern"], "in": "query", "name": "format", "type": "string"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-mtggoldfish-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function archetype(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mtggoldfish-archetype", $params, $responseType);
    }
    public function autocomplete(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mtggoldfish-autocomplete", $params, $responseType);
    }
    public function card(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mtggoldfish-card", $params, $responseType);
    }
    public function card_decks(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mtggoldfish-card-decks", $params, $responseType);
    }
    public function deck(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mtggoldfish-deck", $params, $responseType);
    }
    public function deck_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mtggoldfish-deck-search", $params, $responseType);
    }
    public function filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mtggoldfish-filters", $params, $responseType);
    }
    public function metagame(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mtggoldfish-metagame", $params, $responseType);
    }
    public function movers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mtggoldfish-movers", $params, $responseType);
    }
    public function price_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mtggoldfish-price-history", $params, $responseType);
    }
    public function price_index(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mtggoldfish-price-index", $params, $responseType);
    }
    public function price_list(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mtggoldfish-price-list", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mtggoldfish-search", $params, $responseType);
    }
    public function set(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mtggoldfish-set", $params, $responseType);
    }
    public function sets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mtggoldfish-sets", $params, $responseType);
    }
    public function staples(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mtggoldfish-staples", $params, $responseType);
    }
    public function tournament(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mtggoldfish-tournament", $params, $responseType);
    }
    public function tournaments(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("mtggoldfish-tournaments", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
