import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class TicketmasterClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-ticketmaster-js/0.1.0" });
    this["attraction"] = (...args) => this.request("ticketmaster-attraction", ...args);
    this["attractionEvents"] = (...args) => this.request("ticketmaster-attraction-events", ...args);
    this["attractionRelated"] = (...args) => this.request("ticketmaster-attraction-related", ...args);
    this["attractionReviews"] = (...args) => this.request("ticketmaster-attraction-reviews", ...args);
    this["discoverCategories"] = (...args) => this.request("ticketmaster-discover-categories", ...args);
    this["discoverCategoryEvents"] = (...args) => this.request("ticketmaster-discover-category-events", ...args);
    this["discoverCities"] = (...args) => this.request("ticketmaster-discover-cities", ...args);
    this["discoverCityEvents"] = (...args) => this.request("ticketmaster-discover-city-events", ...args);
    this["event"] = (...args) => this.request("ticketmaster-event", ...args);
    this["searchEvents"] = (...args) => this.request("ticketmaster-search-events", ...args);
    this["suggest"] = (...args) => this.request("ticketmaster-suggest", ...args);
    this["trendingAttractions"] = (...args) => this.request("ticketmaster-trending-attractions", ...args);
    this["venue"] = (...args) => this.request("ticketmaster-venue", ...args);
    this["venueEnhancedDetails"] = (...args) => this.request("ticketmaster-venue-enhanced-details", ...args);
    this["venueEvents"] = (...args) => this.request("ticketmaster-venue-events", ...args);
  }
}

export { TicketmasterClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default TicketmasterClient;
