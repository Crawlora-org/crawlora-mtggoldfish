import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class MTGGoldfishClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  archetype(params: OperationParamsMap["mtggoldfish-archetype"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  autocomplete(params: OperationParamsMap["mtggoldfish-autocomplete"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  card(params: OperationParamsMap["mtggoldfish-card"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cardDecks(params: OperationParamsMap["mtggoldfish-card-decks"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  deck(params: OperationParamsMap["mtggoldfish-deck"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  deckSearch(params?: OperationParamsMap["mtggoldfish-deck-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  filters(params?: OperationParamsMap["mtggoldfish-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  metagame(params: OperationParamsMap["mtggoldfish-metagame"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  movers(params?: OperationParamsMap["mtggoldfish-movers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceHistory(params: OperationParamsMap["mtggoldfish-price-history"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceIndex(params: OperationParamsMap["mtggoldfish-price-index"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  priceList(params: OperationParamsMap["mtggoldfish-price-list"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["mtggoldfish-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  set(params: OperationParamsMap["mtggoldfish-set"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sets(params?: OperationParamsMap["mtggoldfish-sets"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  staples(params: OperationParamsMap["mtggoldfish-staples"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournament(params: OperationParamsMap["mtggoldfish-tournament"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tournaments(params?: OperationParamsMap["mtggoldfish-tournaments"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  archetype(params: OperationParamsMap["mtggoldfish-archetype"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  autocomplete(params: OperationParamsMap["mtggoldfish-autocomplete"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  card(params: OperationParamsMap["mtggoldfish-card"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cardDecks(params: OperationParamsMap["mtggoldfish-card-decks"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  deck(params: OperationParamsMap["mtggoldfish-deck"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  deckSearch(params?: OperationParamsMap["mtggoldfish-deck-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  filters(params?: OperationParamsMap["mtggoldfish-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  metagame(params: OperationParamsMap["mtggoldfish-metagame"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  movers(params?: OperationParamsMap["mtggoldfish-movers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceHistory(params: OperationParamsMap["mtggoldfish-price-history"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceIndex(params: OperationParamsMap["mtggoldfish-price-index"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  priceList(params: OperationParamsMap["mtggoldfish-price-list"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["mtggoldfish-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  set(params: OperationParamsMap["mtggoldfish-set"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sets(params?: OperationParamsMap["mtggoldfish-sets"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  staples(params: OperationParamsMap["mtggoldfish-staples"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournament(params: OperationParamsMap["mtggoldfish-tournament"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tournaments(params?: OperationParamsMap["mtggoldfish-tournaments"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  archetype(...args: OperationRequestArgs<"mtggoldfish-archetype">): Promise<OperationResponseMap["mtggoldfish-archetype"]>;
  autocomplete(...args: OperationRequestArgs<"mtggoldfish-autocomplete">): Promise<OperationResponseMap["mtggoldfish-autocomplete"]>;
  card(...args: OperationRequestArgs<"mtggoldfish-card">): Promise<OperationResponseMap["mtggoldfish-card"]>;
  cardDecks(...args: OperationRequestArgs<"mtggoldfish-card-decks">): Promise<OperationResponseMap["mtggoldfish-card-decks"]>;
  deck(...args: OperationRequestArgs<"mtggoldfish-deck">): Promise<OperationResponseMap["mtggoldfish-deck"]>;
  deckSearch(...args: OperationRequestArgs<"mtggoldfish-deck-search">): Promise<OperationResponseMap["mtggoldfish-deck-search"]>;
  filters(...args: OperationRequestArgs<"mtggoldfish-filters">): Promise<OperationResponseMap["mtggoldfish-filters"]>;
  metagame(...args: OperationRequestArgs<"mtggoldfish-metagame">): Promise<OperationResponseMap["mtggoldfish-metagame"]>;
  movers(...args: OperationRequestArgs<"mtggoldfish-movers">): Promise<OperationResponseMap["mtggoldfish-movers"]>;
  priceHistory(...args: OperationRequestArgs<"mtggoldfish-price-history">): Promise<OperationResponseMap["mtggoldfish-price-history"]>;
  priceIndex(...args: OperationRequestArgs<"mtggoldfish-price-index">): Promise<OperationResponseMap["mtggoldfish-price-index"]>;
  priceList(...args: OperationRequestArgs<"mtggoldfish-price-list">): Promise<OperationResponseMap["mtggoldfish-price-list"]>;
  search(...args: OperationRequestArgs<"mtggoldfish-search">): Promise<OperationResponseMap["mtggoldfish-search"]>;
  set(...args: OperationRequestArgs<"mtggoldfish-set">): Promise<OperationResponseMap["mtggoldfish-set"]>;
  sets(...args: OperationRequestArgs<"mtggoldfish-sets">): Promise<OperationResponseMap["mtggoldfish-sets"]>;
  staples(...args: OperationRequestArgs<"mtggoldfish-staples">): Promise<OperationResponseMap["mtggoldfish-staples"]>;
  tournament(...args: OperationRequestArgs<"mtggoldfish-tournament">): Promise<OperationResponseMap["mtggoldfish-tournament"]>;
  tournaments(...args: OperationRequestArgs<"mtggoldfish-tournaments">): Promise<OperationResponseMap["mtggoldfish-tournaments"]>;
}
export { MTGGoldfishClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default MTGGoldfishClient;
