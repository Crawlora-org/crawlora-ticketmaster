# Crawlora Ticketmaster Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `15`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ticketmaster | `ticketmaster.attraction` | `ticketmaster-attraction` | `GET /ticketmaster/attraction` | `id` (query String required) | `ApiKeyAuth` | `TicketmasterAttractionResponse` |  |
| ticketmaster | `ticketmaster.attraction_events` | `ticketmaster-attraction-events` | `GET /ticketmaster/attraction-events` | `id` (query String required)<br>`page` (query i64)<br>`sort` (query String enum{relevance, date}) | `ApiKeyAuth` | `TicketmasterAttractionEventsResponse` |  |
| ticketmaster | `ticketmaster.attraction_related` | `ticketmaster-attraction-related` | `GET /ticketmaster/attraction-related` | `id` (query String required) | `ApiKeyAuth` | `TicketmasterAttractionRelatedResponse` |  |
| ticketmaster | `ticketmaster.attraction_reviews` | `ticketmaster-attraction-reviews` | `GET /ticketmaster/attraction-reviews` | `id` (query String required)<br>`offset` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `TicketmasterAttractionReviewsResponse` |  |
| ticketmaster | `ticketmaster.discover_categories` | `ticketmaster-discover-categories` | `GET /ticketmaster/discover-categories` | `section` (query String enum{all, concerts, sports, arts-theater, family})<br>`page` (query i64)<br>`per_page` (query i64) | `ApiKeyAuth` | `TicketmasterDiscoverCategoriesResponse` |  |
| ticketmaster | `ticketmaster.discover_category_events` | `ticketmaster-discover-category-events` | `GET /ticketmaster/discover-category-events` | `category_id` (query String required)<br>`page` (query i64) | `ApiKeyAuth` | `TicketmasterDiscoverCategoryEventsResponse` |  |
| ticketmaster | `ticketmaster.discover_cities` | `ticketmaster-discover-cities` | `GET /ticketmaster/discover-cities` | `country` (query String)<br>`page` (query i64)<br>`per_page` (query i64) | `ApiKeyAuth` | `TicketmasterDiscoverCitiesResponse` |  |
| ticketmaster | `ticketmaster.discover_city_events` | `ticketmaster-discover-city-events` | `GET /ticketmaster/discover-city-events` | `city` (query String required)<br>`country` (query String)<br>`page` (query i64) | `ApiKeyAuth` | `TicketmasterDiscoverCityEventsResponse` |  |
| ticketmaster | `ticketmaster.event` | `ticketmaster-event` | `GET /ticketmaster/event` | `id` (query String required) | `ApiKeyAuth` | `TicketmasterEventResponse` |  |
| ticketmaster | `ticketmaster.search_events` | `ticketmaster-search-events` | `GET /ticketmaster/search-events` | `q` (query String required)<br>`page` (query i64)<br>`sort` (query String enum{relevance, date}) | `ApiKeyAuth` | `TicketmasterSearchEventsResponse` |  |
| ticketmaster | `ticketmaster.suggest` | `ticketmaster-suggest` | `GET /ticketmaster/suggest` | `q` (query String required) | `ApiKeyAuth` | `TicketmasterSuggestResponse` |  |
| ticketmaster | `ticketmaster.trending_attractions` | `ticketmaster-trending-attractions` | `GET /ticketmaster/trending-attractions` | none | `ApiKeyAuth` | `TicketmasterTrendingAttractionsResponse` |  |
| ticketmaster | `ticketmaster.venue` | `ticketmaster-venue` | `GET /ticketmaster/venue` | `id` (query String required) | `ApiKeyAuth` | `TicketmasterVenueResponse` |  |
| ticketmaster | `ticketmaster.venue_enhanced_details` | `ticketmaster-venue-enhanced-details` | `GET /ticketmaster/venue-enhanced-details` | `id` (query String required) | `ApiKeyAuth` | `TicketmasterVenueEnhancedDetailsResponse` |  |
| ticketmaster | `ticketmaster.venue_events` | `ticketmaster-venue-events` | `GET /ticketmaster/venue-events` | `id` (query String required)<br>`page` (query i64)<br>`sort` (query String enum{relevance, date}) | `ApiKeyAuth` | `TicketmasterVenueEventsResponse` |  |
