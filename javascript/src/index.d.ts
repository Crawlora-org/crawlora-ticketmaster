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

export class TicketmasterClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  attraction(params: OperationParamsMap["ticketmaster-attraction"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  attractionEvents(params: OperationParamsMap["ticketmaster-attraction-events"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  attractionRelated(params: OperationParamsMap["ticketmaster-attraction-related"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  attractionReviews(params: OperationParamsMap["ticketmaster-attraction-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  discoverCategories(params?: OperationParamsMap["ticketmaster-discover-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  discoverCategoryEvents(params: OperationParamsMap["ticketmaster-discover-category-events"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  discoverCities(params?: OperationParamsMap["ticketmaster-discover-cities"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  discoverCityEvents(params: OperationParamsMap["ticketmaster-discover-city-events"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  event(params: OperationParamsMap["ticketmaster-event"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  searchEvents(params: OperationParamsMap["ticketmaster-search-events"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  suggest(params: OperationParamsMap["ticketmaster-suggest"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  trendingAttractions(params?: OperationParamsMap["ticketmaster-trending-attractions"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  venue(params: OperationParamsMap["ticketmaster-venue"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  venueEnhancedDetails(params: OperationParamsMap["ticketmaster-venue-enhanced-details"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  venueEvents(params: OperationParamsMap["ticketmaster-venue-events"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  attraction(params: OperationParamsMap["ticketmaster-attraction"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  attractionEvents(params: OperationParamsMap["ticketmaster-attraction-events"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  attractionRelated(params: OperationParamsMap["ticketmaster-attraction-related"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  attractionReviews(params: OperationParamsMap["ticketmaster-attraction-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  discoverCategories(params?: OperationParamsMap["ticketmaster-discover-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  discoverCategoryEvents(params: OperationParamsMap["ticketmaster-discover-category-events"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  discoverCities(params?: OperationParamsMap["ticketmaster-discover-cities"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  discoverCityEvents(params: OperationParamsMap["ticketmaster-discover-city-events"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  event(params: OperationParamsMap["ticketmaster-event"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  searchEvents(params: OperationParamsMap["ticketmaster-search-events"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  suggest(params: OperationParamsMap["ticketmaster-suggest"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  trendingAttractions(params?: OperationParamsMap["ticketmaster-trending-attractions"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  venue(params: OperationParamsMap["ticketmaster-venue"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  venueEnhancedDetails(params: OperationParamsMap["ticketmaster-venue-enhanced-details"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  venueEvents(params: OperationParamsMap["ticketmaster-venue-events"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  attraction(...args: OperationRequestArgs<"ticketmaster-attraction">): Promise<OperationResponseMap["ticketmaster-attraction"]>;
  attractionEvents(...args: OperationRequestArgs<"ticketmaster-attraction-events">): Promise<OperationResponseMap["ticketmaster-attraction-events"]>;
  attractionRelated(...args: OperationRequestArgs<"ticketmaster-attraction-related">): Promise<OperationResponseMap["ticketmaster-attraction-related"]>;
  attractionReviews(...args: OperationRequestArgs<"ticketmaster-attraction-reviews">): Promise<OperationResponseMap["ticketmaster-attraction-reviews"]>;
  discoverCategories(...args: OperationRequestArgs<"ticketmaster-discover-categories">): Promise<OperationResponseMap["ticketmaster-discover-categories"]>;
  discoverCategoryEvents(...args: OperationRequestArgs<"ticketmaster-discover-category-events">): Promise<OperationResponseMap["ticketmaster-discover-category-events"]>;
  discoverCities(...args: OperationRequestArgs<"ticketmaster-discover-cities">): Promise<OperationResponseMap["ticketmaster-discover-cities"]>;
  discoverCityEvents(...args: OperationRequestArgs<"ticketmaster-discover-city-events">): Promise<OperationResponseMap["ticketmaster-discover-city-events"]>;
  event(...args: OperationRequestArgs<"ticketmaster-event">): Promise<OperationResponseMap["ticketmaster-event"]>;
  searchEvents(...args: OperationRequestArgs<"ticketmaster-search-events">): Promise<OperationResponseMap["ticketmaster-search-events"]>;
  suggest(...args: OperationRequestArgs<"ticketmaster-suggest">): Promise<OperationResponseMap["ticketmaster-suggest"]>;
  trendingAttractions(...args: OperationRequestArgs<"ticketmaster-trending-attractions">): Promise<OperationResponseMap["ticketmaster-trending-attractions"]>;
  venue(...args: OperationRequestArgs<"ticketmaster-venue">): Promise<OperationResponseMap["ticketmaster-venue"]>;
  venueEnhancedDetails(...args: OperationRequestArgs<"ticketmaster-venue-enhanced-details">): Promise<OperationResponseMap["ticketmaster-venue-enhanced-details"]>;
  venueEvents(...args: OperationRequestArgs<"ticketmaster-venue-events">): Promise<OperationResponseMap["ticketmaster-venue-events"]>;
}
export { TicketmasterClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default TicketmasterClient;
