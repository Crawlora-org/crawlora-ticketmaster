# Ticketmaster API endpoint reference and client usage

This reference lists all 15 public Ticketmaster API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/ticketmaster`, `crawlora-ticketmaster`, and `crawlora-ticketmaster` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Ticketmaster locally; Crawlora is independent from and not endorsed by Ticketmaster or its owners.

The package tracks the public API contract revision `sha256:b1cdd3aebc8f0187ee294868319a1de6fd692920585804dd6537b17e313767cd` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `ticketmaster`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `attraction` | `attraction` | `ticketmaster.attraction` | `GET /ticketmaster/attraction` | `id` (query, required) | Get a Ticketmaster attraction |
| `attractionEvents` | `attraction_events` | `ticketmaster.attraction_events` | `GET /ticketmaster/attraction-events` | `id` (query, required), `page` (query, optional), `sort` (query, optional; values: `relevance`, `date`) | List an attraction's Ticketmaster events |
| `attractionRelated` | `attraction_related` | `ticketmaster.attraction_related` | `GET /ticketmaster/attraction-related` | `id` (query, required) | List a Ticketmaster attraction's related attractions |
| `attractionReviews` | `attraction_reviews` | `ticketmaster.attraction_reviews` | `GET /ticketmaster/attraction-reviews` | `id` (query, required), `offset` (query, optional), `limit` (query, optional) | List a Ticketmaster attraction's fan reviews |
| `discoverCategories` | `discover_categories` | `ticketmaster.discover_categories` | `GET /ticketmaster/discover-categories` | `section` (query, optional; values: `all`, `concerts`, `sports`, `arts-theater`, `family`), `page` (query, optional), `per_page` (query, optional) | List Ticketmaster discover categories |
| `discoverCategoryEvents` | `discover_category_events` | `ticketmaster.discover_category_events` | `GET /ticketmaster/discover-category-events` | `category_id` (query, required), `page` (query, optional) | List events in a Ticketmaster discover category |
| `discoverCities` | `discover_cities` | `ticketmaster.discover_cities` | `GET /ticketmaster/discover-cities` | `country` (query, optional), `page` (query, optional), `per_page` (query, optional) | List Ticketmaster discover cities |
| `discoverCityEvents` | `discover_city_events` | `ticketmaster.discover_city_events` | `GET /ticketmaster/discover-city-events` | `city` (query, required), `country` (query, optional), `page` (query, optional) | List events in a Ticketmaster discover city |
| `event` | `event` | `ticketmaster.event` | `GET /ticketmaster/event` | `id` (query, required) | Get a Ticketmaster event |
| `searchEvents` | `search_events` | `ticketmaster.search_events` | `GET /ticketmaster/search-events` | `q` (query, required), `page` (query, optional), `sort` (query, optional; values: `relevance`, `date`) | Search Ticketmaster events |
| `suggest` | `suggest` | `ticketmaster.suggest` | `GET /ticketmaster/suggest` | `q` (query, required) | Suggest Ticketmaster artists, events, and venues |
| `trendingAttractions` | `trending_attractions` | `ticketmaster.trending_attractions` | `GET /ticketmaster/trending-attractions` | — | List trending Ticketmaster attractions |
| `venue` | `venue` | `ticketmaster.venue` | `GET /ticketmaster/venue` | `id` (query, required) | Get a Ticketmaster venue |
| `venueEnhancedDetails` | `venue_enhanced_details` | `ticketmaster.venue_enhanced_details` | `GET /ticketmaster/venue-enhanced-details` | `id` (query, required) | Get a Ticketmaster venue's enhanced branding details |
| `venueEvents` | `venue_events` | `ticketmaster.venue_events` | `GET /ticketmaster/venue-events` | `id` (query, required), `page` (query, optional), `sort` (query, optional; values: `relevance`, `date`) | List a venue's Ticketmaster events |

## Client forms

- JavaScript: import `TicketmasterClient` (also exported as `Client`) from `@crawlora-org/ticketmaster`; use `new TicketmasterClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `TicketmasterClient` (also exported as `Client`) from `crawlora_ticketmaster`; use `with TicketmasterClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncTicketmasterClient`, used with `async with` and `await`.
- Rust: add `crawlora-ticketmaster` with Cargo; import `Client` and the generated operation parameter struct, then call `client.ticketmaster.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-ticketmaster/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
