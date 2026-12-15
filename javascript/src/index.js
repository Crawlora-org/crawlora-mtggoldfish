import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class MTGGoldfishClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-mtggoldfish-js/0.1.0" });
    this["archetype"] = (...args) => this.request("mtggoldfish-archetype", ...args);
    this["autocomplete"] = (...args) => this.request("mtggoldfish-autocomplete", ...args);
    this["card"] = (...args) => this.request("mtggoldfish-card", ...args);
    this["cardDecks"] = (...args) => this.request("mtggoldfish-card-decks", ...args);
    this["deck"] = (...args) => this.request("mtggoldfish-deck", ...args);
    this["deckSearch"] = (...args) => this.request("mtggoldfish-deck-search", ...args);
    this["filters"] = (...args) => this.request("mtggoldfish-filters", ...args);
    this["metagame"] = (...args) => this.request("mtggoldfish-metagame", ...args);
    this["movers"] = (...args) => this.request("mtggoldfish-movers", ...args);
    this["priceHistory"] = (...args) => this.request("mtggoldfish-price-history", ...args);
    this["priceIndex"] = (...args) => this.request("mtggoldfish-price-index", ...args);
    this["priceList"] = (...args) => this.request("mtggoldfish-price-list", ...args);
    this["search"] = (...args) => this.request("mtggoldfish-search", ...args);
    this["set"] = (...args) => this.request("mtggoldfish-set", ...args);
    this["sets"] = (...args) => this.request("mtggoldfish-sets", ...args);
    this["staples"] = (...args) => this.request("mtggoldfish-staples", ...args);
    this["tournament"] = (...args) => this.request("mtggoldfish-tournament", ...args);
    this["tournaments"] = (...args) => this.request("mtggoldfish-tournaments", ...args);
  }
}

export { MTGGoldfishClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default MTGGoldfishClient;
