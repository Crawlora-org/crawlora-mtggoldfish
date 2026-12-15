require "json"
require "net/http"
require "uri"

module Crawlora
  module Mtggoldfish
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"mtggoldfish-archetype": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-archetype", "method": "GET", "params": [{"description": "Archetype slug or numeric id from /mtggoldfish/metagame or /mtggoldfish/card-decks", "in": "query", "name": "archetype", "required": true, "type": "string", "x-example": "standard-mono-green-landfall-woe"}], "path": "/mtggoldfish/archetype", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "archetype", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-autocomplete": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-autocomplete", "method": "GET", "params": [{"description": "Card name text, up to 120 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "lightning bolt"}], "path": "/mtggoldfish/autocomplete", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-card": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-card", "method": "GET", "params": [{"description": "card_path from any MTGGoldfish route, or the card page URL", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "/price/war-of-the-spark/207/nicol-bolas-dragon-god"}], "path": "/mtggoldfish/card", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-card-decks": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-card-decks", "method": "GET", "params": [{"description": "card_id from /mtggoldfish/card or /mtggoldfish/autocomplete", "in": "query", "name": "card_id", "required": true, "type": "string", "x-example": "Orcish Bowmasters [LTR]"}, {"description": "Comma-separated formats; defaults to every format. Values: standard, modern, pioneer, historic, explorer, timeless, alchemy, pauper, legacy, vintage, penny_dreadful, premodern, duel_commander, commander, brawl, historic_brawl", "in": "query", "name": "formats", "type": "string", "x-example": "modern,legacy"}], "path": "/mtggoldfish/card-decks", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "card_id", "required": true, "type": "string"}, {"in": "query", "name": "formats", "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-deck": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-deck", "method": "GET", "params": [{"description": "Numeric deck id from tournament, archetype or deck-search results", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "8037058"}, {"description": "Price tab; defaults to paper", "enum": ["paper", "online", "arena"], "in": "query", "name": "type", "type": "string"}], "path": "/mtggoldfish/deck", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["paper", "online", "arena"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-deck-search": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-deck-search", "method": "GET", "params": [{"description": "Advanced Query (up to 240 characters), the site's own syntax; replaces every simple filter below except page", "in": "query", "name": "query", "type": "string", "x-example": "format:modern usd<=200 date>=30d"}, {"description": "Deck name contains, up to 120 characters", "in": "query", "name": "name", "type": "string", "x-example": "landfall"}, {"description": "Deck format", "enum": ["standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern", "duel_commander", "commander", "brawl", "arena_singleton", "gladiator", "artisan_historic", "cascade", "oathbreaker", "canadian_highlander", "old_school", "no_banned_list_modern", "frontier", "tiny_leaders", "limited", "block", "free_form"], "in": "query", "name": "format", "type": "string"}, {"description": "Comma-separated deck sources (tournament, user); defaults to both", "in": "query", "name": "types", "type": "string", "x-example": "tournament"}, {"description": "Player or author name, up to 120 characters", "in": "query", "name": "player", "type": "string"}, {"description": "Start date YYYY-MM-DD; defaults to 14 days before date_to", "in": "query", "name": "date_from", "type": "string", "x-example": "2026-10-01"}, {"description": "End date YYYY-MM-DD; defaults to today", "in": "query", "name": "date_to", "type": "string", "x-example": "2026-11-16"}, {"description": "A card the deck must contain", "in": "query", "name": "card", "type": "string", "x-example": "Llanowar Elves"}, {"description": "Minimum copies of card, 1-99; defaults to 1", "in": "query", "name": "card_quantity", "type": "integer", "x-example": 4}, {"description": "Where card must be", "enum": ["maindeck", "sideboard", "commander"], "in": "query", "name": "card_board", "type": "string"}, {"description": "A second card the deck must contain", "in": "query", "name": "card2", "type": "string"}, {"description": "Minimum copies of card2, 1-99; defaults to 1", "in": "query", "name": "card2_quantity", "type": "integer"}, {"description": "Where card2 must be", "enum": ["maindeck", "sideboard", "commander"], "in": "query", "name": "card2_board", "type": "string"}, {"description": "Page, 1-500; defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/mtggoldfish/deck-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "name", "type": "string"}, {"enum": ["standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern", "duel_commander", "commander", "brawl", "arena_singleton", "gladiator", "artisan_historic", "cascade", "oathbreaker", "canadian_highlander", "old_school", "no_banned_list_modern", "frontier", "tiny_leaders", "limited", "block", "free_form"], "in": "query", "name": "format", "type": "string"}, {"in": "query", "name": "types", "type": "string"}, {"in": "query", "name": "player", "type": "string"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}, {"in": "query", "name": "card", "type": "string"}, {"in": "query", "name": "card_quantity", "type": "integer"}, {"enum": ["maindeck", "sideboard", "commander"], "in": "query", "name": "card_board", "type": "string"}, {"in": "query", "name": "card2", "type": "string"}, {"in": "query", "name": "card2_quantity", "type": "integer"}, {"enum": ["maindeck", "sideboard", "commander"], "in": "query", "name": "card2_board", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-filters": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-filters", "method": "GET", "params": [], "path": "/mtggoldfish/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mtggoldfish-metagame": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-metagame", "method": "GET", "params": [{"description": "Metagame format", "enum": ["standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern", "duel_commander", "commander", "brawl"], "in": "query", "name": "format", "required": true, "type": "string", "x-example": "modern"}, {"description": "Page, 1-500; defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/mtggoldfish/metagame", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern", "duel_commander", "commander", "brawl"], "in": "query", "name": "format", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-movers": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-movers", "method": "GET", "params": [{"description": "Price type; defaults to paper", "enum": ["paper", "online"], "in": "query", "name": "type", "type": "string"}, {"description": "all, a format (standard, modern, pioneer, pauper, legacy, vintage) or a lower-case set code from /mtggoldfish/sets; defaults to all", "in": "query", "name": "scope", "type": "string", "x-example": "standard"}, {"description": "Defaults to winners", "enum": ["winners", "losers"], "in": "query", "name": "direction", "type": "string"}, {"description": "Day over day or week over week; defaults to dod", "enum": ["dod", "wow"], "in": "query", "name": "period", "type": "string"}], "path": "/mtggoldfish/movers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["paper", "online"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "scope", "type": "string"}, {"enum": ["winners", "losers"], "in": "query", "name": "direction", "type": "string"}, {"enum": ["dod", "wow"], "in": "query", "name": "period", "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-price-history": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-price-history", "method": "GET", "params": [{"description": "card_id from /mtggoldfish/card or autocomplete, or a set price_history_id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "Llanowar Elves [FDN]"}, {"description": "card or set; defaults to card", "enum": ["card", "set"], "in": "query", "name": "kind", "type": "string"}, {"description": "Price type; defaults to paper", "enum": ["paper", "online"], "in": "query", "name": "type", "type": "string"}], "path": "/mtggoldfish/price-history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["card", "set"], "in": "query", "name": "kind", "type": "string"}, {"enum": ["paper", "online"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-price-index": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-price-index", "method": "GET", "params": [{"description": "Price index", "enum": ["WOE_EOE", "pioneer", "modern", "legacy", "vintage", "PAUPER", "RESERVED_LIST"], "in": "query", "name": "index", "required": true, "type": "string", "x-example": "modern"}, {"description": "Price type; defaults to paper", "enum": ["paper", "online"], "in": "query", "name": "type", "type": "string"}], "path": "/mtggoldfish/price-index", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["WOE_EOE", "pioneer", "modern", "legacy", "vintage", "PAUPER", "RESERVED_LIST"], "in": "query", "name": "index", "required": true, "type": "string"}, {"enum": ["paper", "online"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-price-list": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-price-list", "method": "GET", "params": [{"description": "Price list", "enum": ["standard", "pioneer", "modern_one", "modern_two", "legacy_one", "legacy_two", "special", "boosters"], "in": "query", "name": "list", "required": true, "type": "string", "x-example": "standard"}, {"description": "Price type; defaults to paper", "enum": ["paper", "online"], "in": "query", "name": "type", "type": "string"}], "path": "/mtggoldfish/price-list", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["standard", "pioneer", "modern_one", "modern_two", "legacy_one", "legacy_two", "special", "boosters"], "in": "query", "name": "list", "required": true, "type": "string"}, {"enum": ["paper", "online"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-search": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-search", "method": "GET", "params": [{"description": "Search text, up to 120 characters", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "lightning bolt"}, {"description": "What to search; defaults to printings", "enum": ["cards", "printings", "decks", "tournaments"], "in": "query", "name": "mode", "type": "string"}, {"description": "Order of the card modes; defaults to name", "enum": ["name", "set", "rarity"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Direction of the card modes; defaults to asc", "enum": ["asc", "desc"], "in": "query", "name": "sort_direction", "type": "string"}, {"description": "Page, 1-500; defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/mtggoldfish/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"enum": ["cards", "printings", "decks", "tournaments"], "in": "query", "name": "mode", "type": "string"}, {"enum": ["name", "set", "rarity"], "in": "query", "name": "sort_by", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sort_direction", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-set": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-set", "method": "GET", "params": [{"description": "Set slug from /mtggoldfish/sets", "in": "query", "name": "set", "required": true, "type": "string", "x-example": "Bloomburrow"}, {"description": "Subset slug from the subsets list of this route; defaults to the main set", "in": "query", "name": "subset", "type": "string", "x-example": "Main Set Foils"}], "path": "/mtggoldfish/set", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set", "required": true, "type": "string"}, {"in": "query", "name": "subset", "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-sets": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-sets", "method": "GET", "params": [], "path": "/mtggoldfish/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "mtggoldfish-staples": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-staples", "method": "GET", "params": [{"description": "Staples format", "enum": ["standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern", "duel_commander"], "in": "query", "name": "format", "required": true, "type": "string", "x-example": "modern"}, {"description": "Defaults to all", "enum": ["all", "creatures", "spells", "lands"], "in": "query", "name": "category", "type": "string"}], "path": "/mtggoldfish/staples", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern", "duel_commander"], "in": "query", "name": "format", "required": true, "type": "string"}, {"enum": ["all", "creatures", "spells", "lands"], "in": "query", "name": "category", "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-tournament": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-tournament", "method": "GET", "params": [{"description": "Tournament id or slug from /mtggoldfish/tournaments", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "68018"}], "path": "/mtggoldfish/tournament", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "mtggoldfish-tournaments": {"bodyParam": null, "bodyRequired": false, "id": "mtggoldfish-tournaments", "method": "GET", "params": [{"description": "Event name contains, up to 120 characters", "in": "query", "name": "name", "type": "string", "x-example": "Challenge"}, {"description": "Tournament format", "enum": ["standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern"], "in": "query", "name": "format", "type": "string"}, {"description": "Start date YYYY-MM-DD; defaults to 14 days before date_to", "in": "query", "name": "date_from", "type": "string", "x-example": "2026-10-01"}, {"description": "End date YYYY-MM-DD; defaults to today", "in": "query", "name": "date_to", "type": "string", "x-example": "2026-11-16"}, {"description": "Page, 1-500; defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/mtggoldfish/tournaments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "name", "type": "string"}, {"enum": ["standard", "modern", "pioneer", "historic", "explorer", "timeless", "alchemy", "pauper", "legacy", "vintage", "penny_dreadful", "premodern"], "in": "query", "name": "format", "type": "string"}, {"in": "query", "name": "date_from", "type": "string"}, {"in": "query", "name": "date_to", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["mtggoldfish-archetype", "mtggoldfish-autocomplete", "mtggoldfish-card", "mtggoldfish-card-decks", "mtggoldfish-deck", "mtggoldfish-deck-search", "mtggoldfish-filters", "mtggoldfish-metagame", "mtggoldfish-movers", "mtggoldfish-price-history", "mtggoldfish-price-index", "mtggoldfish-price-list", "mtggoldfish-search", "mtggoldfish-set", "mtggoldfish-sets", "mtggoldfish-staples", "mtggoldfish-tournament", "mtggoldfish-tournaments"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-mtggoldfish-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('archetype') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mtggoldfish-archetype', params, response_type: response_type)
      end
      define_method('autocomplete') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mtggoldfish-autocomplete', params, response_type: response_type)
      end
      define_method('card') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mtggoldfish-card', params, response_type: response_type)
      end
      define_method('card_decks') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mtggoldfish-card-decks', params, response_type: response_type)
      end
      define_method('deck') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mtggoldfish-deck', params, response_type: response_type)
      end
      define_method('deck_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mtggoldfish-deck-search', params, response_type: response_type)
      end
      define_method('filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mtggoldfish-filters', params, response_type: response_type)
      end
      define_method('metagame') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mtggoldfish-metagame', params, response_type: response_type)
      end
      define_method('movers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mtggoldfish-movers', params, response_type: response_type)
      end
      define_method('price_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mtggoldfish-price-history', params, response_type: response_type)
      end
      define_method('price_index') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mtggoldfish-price-index', params, response_type: response_type)
      end
      define_method('price_list') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mtggoldfish-price-list', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mtggoldfish-search', params, response_type: response_type)
      end
      define_method('set') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mtggoldfish-set', params, response_type: response_type)
      end
      define_method('sets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mtggoldfish-sets', params, response_type: response_type)
      end
      define_method('staples') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mtggoldfish-staples', params, response_type: response_type)
      end
      define_method('tournament') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mtggoldfish-tournament', params, response_type: response_type)
      end
      define_method('tournaments') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('mtggoldfish-tournaments', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
