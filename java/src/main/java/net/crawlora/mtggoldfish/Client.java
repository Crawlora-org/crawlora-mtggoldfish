package net.crawlora.mtggoldfish;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the MTGGoldfish endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 18;
    public static final List<String> OPERATION_IDS = List.of(
            "mtggoldfish-archetype",
            "mtggoldfish-autocomplete",
            "mtggoldfish-card",
            "mtggoldfish-card-decks",
            "mtggoldfish-deck",
            "mtggoldfish-deck-search",
            "mtggoldfish-filters",
            "mtggoldfish-metagame",
            "mtggoldfish-movers",
            "mtggoldfish-price-history",
            "mtggoldfish-price-index",
            "mtggoldfish-price-list",
            "mtggoldfish-search",
            "mtggoldfish-set",
            "mtggoldfish-sets",
            "mtggoldfish-staples",
            "mtggoldfish-tournament",
            "mtggoldfish-tournaments"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("mtggoldfish-archetype", new Operation("mtggoldfish-archetype", "GET", "/mtggoldfish/archetype", Map.ofEntries(Map.entry("archetype", new Param("archetype", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mtggoldfish-autocomplete", new Operation("mtggoldfish-autocomplete", "GET", "/mtggoldfish/autocomplete", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mtggoldfish-card", new Operation("mtggoldfish-card", "GET", "/mtggoldfish/card", Map.ofEntries(Map.entry("path", new Param("path", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mtggoldfish-card-decks", new Operation("mtggoldfish-card-decks", "GET", "/mtggoldfish/card-decks", Map.ofEntries(Map.entry("card_id", new Param("card_id", "query", true, "string", List.of(), "csv")), Map.entry("formats", new Param("formats", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mtggoldfish-deck", new Operation("mtggoldfish-deck", "GET", "/mtggoldfish/deck", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("paper", "online", "arena"), "csv"))), List.of("application/json")));
        operations.put("mtggoldfish-deck-search", new Operation("mtggoldfish-deck-search", "GET", "/mtggoldfish/deck-search", Map.ofEntries(Map.entry("query", new Param("query", "query", false, "string", List.of(), "csv")), Map.entry("name", new Param("name", "query", false, "string", List.of(), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of("standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern", "duel_commander", "commander", "brawl", "arena_singleton", "gladiator", "artisan_historic", "cascade", "oathbreaker", "canadian_highlander", "old_school", "no_banned_list_modern", "frontier", "tiny_leaders", "limited", "block", "free_form"), "csv")), Map.entry("types", new Param("types", "query", false, "string", List.of(), "csv")), Map.entry("player", new Param("player", "query", false, "string", List.of(), "csv")), Map.entry("date_from", new Param("date_from", "query", false, "string", List.of(), "csv")), Map.entry("date_to", new Param("date_to", "query", false, "string", List.of(), "csv")), Map.entry("card", new Param("card", "query", false, "string", List.of(), "csv")), Map.entry("card_quantity", new Param("card_quantity", "query", false, "integer", List.of(), "csv")), Map.entry("card_board", new Param("card_board", "query", false, "string", List.of("maindeck", "sideboard", "commander"), "csv")), Map.entry("card2", new Param("card2", "query", false, "string", List.of(), "csv")), Map.entry("card2_quantity", new Param("card2_quantity", "query", false, "integer", List.of(), "csv")), Map.entry("card2_board", new Param("card2_board", "query", false, "string", List.of("maindeck", "sideboard", "commander"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("mtggoldfish-filters", new Operation("mtggoldfish-filters", "GET", "/mtggoldfish/filters", Map.of(), List.of("application/json")));
        operations.put("mtggoldfish-metagame", new Operation("mtggoldfish-metagame", "GET", "/mtggoldfish/metagame", Map.ofEntries(Map.entry("format", new Param("format", "query", true, "string", List.of("standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern", "duel_commander", "commander", "brawl"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("mtggoldfish-movers", new Operation("mtggoldfish-movers", "GET", "/mtggoldfish/movers", Map.ofEntries(Map.entry("type", new Param("type", "query", false, "string", List.of("paper", "online"), "csv")), Map.entry("scope", new Param("scope", "query", false, "string", List.of(), "csv")), Map.entry("direction", new Param("direction", "query", false, "string", List.of("winners", "losers"), "csv")), Map.entry("period", new Param("period", "query", false, "string", List.of("dod", "wow"), "csv"))), List.of("application/json")));
        operations.put("mtggoldfish-price-history", new Operation("mtggoldfish-price-history", "GET", "/mtggoldfish/price-history", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("kind", new Param("kind", "query", false, "string", List.of("card", "set"), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("paper", "online"), "csv"))), List.of("application/json")));
        operations.put("mtggoldfish-price-index", new Operation("mtggoldfish-price-index", "GET", "/mtggoldfish/price-index", Map.ofEntries(Map.entry("index", new Param("index", "query", true, "string", List.of("WOE_EOE", "pioneer", "modern", "legacy", "vintage", "PAUPER", "RESERVED_LIST"), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("paper", "online"), "csv"))), List.of("application/json")));
        operations.put("mtggoldfish-price-list", new Operation("mtggoldfish-price-list", "GET", "/mtggoldfish/price-list", Map.ofEntries(Map.entry("list", new Param("list", "query", true, "string", List.of("standard", "pioneer", "modern_one", "modern_two", "legacy_one", "legacy_two", "special", "boosters"), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("paper", "online"), "csv"))), List.of("application/json")));
        operations.put("mtggoldfish-search", new Operation("mtggoldfish-search", "GET", "/mtggoldfish/search", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("mode", new Param("mode", "query", false, "string", List.of("cards", "printings", "decks", "tournaments"), "csv")), Map.entry("sort_by", new Param("sort_by", "query", false, "string", List.of("name", "set", "rarity"), "csv")), Map.entry("sort_direction", new Param("sort_direction", "query", false, "string", List.of("asc", "desc"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("mtggoldfish-set", new Operation("mtggoldfish-set", "GET", "/mtggoldfish/set", Map.ofEntries(Map.entry("set", new Param("set", "query", true, "string", List.of(), "csv")), Map.entry("subset", new Param("subset", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mtggoldfish-sets", new Operation("mtggoldfish-sets", "GET", "/mtggoldfish/sets", Map.of(), List.of("application/json")));
        operations.put("mtggoldfish-staples", new Operation("mtggoldfish-staples", "GET", "/mtggoldfish/staples", Map.ofEntries(Map.entry("format", new Param("format", "query", true, "string", List.of("standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern", "duel_commander"), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of("all", "creatures", "spells", "lands"), "csv"))), List.of("application/json")));
        operations.put("mtggoldfish-tournament", new Operation("mtggoldfish-tournament", "GET", "/mtggoldfish/tournament", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("mtggoldfish-tournaments", new Operation("mtggoldfish-tournaments", "GET", "/mtggoldfish/tournaments", Map.ofEntries(Map.entry("name", new Param("name", "query", false, "string", List.of(), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of("standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern"), "csv")), Map.entry("date_from", new Param("date_from", "query", false, "string", List.of(), "csv")), Map.entry("date_to", new Param("date_to", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown MTGGoldfish operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object archetype(Map<String, ?> params) { return request("mtggoldfish-archetype", params); }
    public Object autocomplete(Map<String, ?> params) { return request("mtggoldfish-autocomplete", params); }
    public Object card(Map<String, ?> params) { return request("mtggoldfish-card", params); }
    public Object cardDecks(Map<String, ?> params) { return request("mtggoldfish-card-decks", params); }
    public Object deck(Map<String, ?> params) { return request("mtggoldfish-deck", params); }
    public Object deckSearch(Map<String, ?> params) { return request("mtggoldfish-deck-search", params); }
    public Object filters(Map<String, ?> params) { return request("mtggoldfish-filters", params); }
    public Object metagame(Map<String, ?> params) { return request("mtggoldfish-metagame", params); }
    public Object movers(Map<String, ?> params) { return request("mtggoldfish-movers", params); }
    public Object priceHistory(Map<String, ?> params) { return request("mtggoldfish-price-history", params); }
    public Object priceIndex(Map<String, ?> params) { return request("mtggoldfish-price-index", params); }
    public Object priceList(Map<String, ?> params) { return request("mtggoldfish-price-list", params); }
    public Object search(Map<String, ?> params) { return request("mtggoldfish-search", params); }
    public Object set(Map<String, ?> params) { return request("mtggoldfish-set", params); }
    public Object sets(Map<String, ?> params) { return request("mtggoldfish-sets", params); }
    public Object staples(Map<String, ?> params) { return request("mtggoldfish-staples", params); }
    public Object tournament(Map<String, ?> params) { return request("mtggoldfish-tournament", params); }
    public Object tournaments(Map<String, ?> params) { return request("mtggoldfish-tournaments", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
