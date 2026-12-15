# Crawlora Ticketmaster JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `15`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ticketmaster | `ticketmaster.attraction` | `ticketmaster-attraction` | `GET /ticketmaster/attraction` | `id` (query string required) | `ApiKeyAuth` | `TicketmasterAttractionResponse` |  |
| ticketmaster | `ticketmaster.attractionEvents` | `ticketmaster-attraction-events` | `GET /ticketmaster/attraction-events` | `id` (query string required)<br>`page` (query number)<br>`sort` (query "relevance" \| "date") | `ApiKeyAuth` | `TicketmasterAttractionEventsResponse` |  |
| ticketmaster | `ticketmaster.attractionRelated` | `ticketmaster-attraction-related` | `GET /ticketmaster/attraction-related` | `id` (query string required) | `ApiKeyAuth` | `TicketmasterAttractionRelatedResponse` |  |
| ticketmaster | `ticketmaster.attractionReviews` | `ticketmaster-attraction-reviews` | `GET /ticketmaster/attraction-reviews` | `id` (query string required)<br>`offset` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `TicketmasterAttractionReviewsResponse` |  |
| ticketmaster | `ticketmaster.discoverCategories` | `ticketmaster-discover-categories` | `GET /ticketmaster/discover-categories` | `section` (query "all" \| "concerts" \| "sports" \| "arts-theater" \| "family")<br>`page` (query number)<br>`per_page` (query number) | `ApiKeyAuth` | `TicketmasterDiscoverCategoriesResponse` |  |
| ticketmaster | `ticketmaster.discoverCategoryEvents` | `ticketmaster-discover-category-events` | `GET /ticketmaster/discover-category-events` | `category_id` (query string required)<br>`page` (query number) | `ApiKeyAuth` | `TicketmasterDiscoverCategoryEventsResponse` |  |
| ticketmaster | `ticketmaster.discoverCities` | `ticketmaster-discover-cities` | `GET /ticketmaster/discover-cities` | `country` (query string)<br>`page` (query number)<br>`per_page` (query number) | `ApiKeyAuth` | `TicketmasterDiscoverCitiesResponse` |  |
| ticketmaster | `ticketmaster.discoverCityEvents` | `ticketmaster-discover-city-events` | `GET /ticketmaster/discover-city-events` | `city` (query string required)<br>`country` (query string)<br>`page` (query number) | `ApiKeyAuth` | `TicketmasterDiscoverCityEventsResponse` |  |
| ticketmaster | `ticketmaster.event` | `ticketmaster-event` | `GET /ticketmaster/event` | `id` (query string required) | `ApiKeyAuth` | `TicketmasterEventResponse` |  |
| ticketmaster | `ticketmaster.searchEvents` | `ticketmaster-search-events` | `GET /ticketmaster/search-events` | `q` (query string required)<br>`page` (query number)<br>`sort` (query "relevance" \| "date") | `ApiKeyAuth` | `TicketmasterSearchEventsResponse` |  |
| ticketmaster | `ticketmaster.suggest` | `ticketmaster-suggest` | `GET /ticketmaster/suggest` | `q` (query string required) | `ApiKeyAuth` | `TicketmasterSuggestResponse` |  |
| ticketmaster | `ticketmaster.trendingAttractions` | `ticketmaster-trending-attractions` | `GET /ticketmaster/trending-attractions` | none | `ApiKeyAuth` | `TicketmasterTrendingAttractionsResponse` |  |
| ticketmaster | `ticketmaster.venue` | `ticketmaster-venue` | `GET /ticketmaster/venue` | `id` (query string required) | `ApiKeyAuth` | `TicketmasterVenueResponse` |  |
| ticketmaster | `ticketmaster.venueEnhancedDetails` | `ticketmaster-venue-enhanced-details` | `GET /ticketmaster/venue-enhanced-details` | `id` (query string required) | `ApiKeyAuth` | `TicketmasterVenueEnhancedDetailsResponse` |  |
| ticketmaster | `ticketmaster.venueEvents` | `ticketmaster-venue-events` | `GET /ticketmaster/venue-events` | `id` (query string required)<br>`page` (query number)<br>`sort` (query "relevance" \| "date") | `ApiKeyAuth` | `TicketmasterVenueEventsResponse` |  |
