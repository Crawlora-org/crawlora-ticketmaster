# Ticketmaster clients for Crawlora

Official Crawlora client packages for the hosted Ticketmaster API. Access 15 API endpoints covering event discovery, attractions, venues, and city and category event listings from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Ticketmaster locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Ticketmaster or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/ticketmaster`](javascript/README.md)
- Python: [`crawlora-ticketmaster`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-ticketmaster`](go.mod)
- Ruby: [`crawlora-ticketmaster`](ruby/README.md)
- Java: [`net.crawlora:crawlora-ticketmaster:0.1.0`](java/README.md)
- PHP: [`crawlora/ticketmaster`](php/README.md)
- Rust: [`crawlora-ticketmaster`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 15 selected public Ticketmaster API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/ticketmaster/attraction` | `ticketmaster-attraction` | Get a Ticketmaster attraction |
| `GET` | `/ticketmaster/attraction-events` | `ticketmaster-attraction-events` | List an attraction's Ticketmaster events |
| `GET` | `/ticketmaster/attraction-related` | `ticketmaster-attraction-related` | List a Ticketmaster attraction's related attractions |
| `GET` | `/ticketmaster/attraction-reviews` | `ticketmaster-attraction-reviews` | List a Ticketmaster attraction's fan reviews |
| `GET` | `/ticketmaster/discover-categories` | `ticketmaster-discover-categories` | List Ticketmaster discover categories |
| `GET` | `/ticketmaster/discover-category-events` | `ticketmaster-discover-category-events` | List events in a Ticketmaster discover category |
| `GET` | `/ticketmaster/discover-cities` | `ticketmaster-discover-cities` | List Ticketmaster discover cities |
| `GET` | `/ticketmaster/discover-city-events` | `ticketmaster-discover-city-events` | List events in a Ticketmaster discover city |
| `GET` | `/ticketmaster/event` | `ticketmaster-event` | Get a Ticketmaster event |
| `GET` | `/ticketmaster/search-events` | `ticketmaster-search-events` | Search Ticketmaster events |
| `GET` | `/ticketmaster/suggest` | `ticketmaster-suggest` | Suggest Ticketmaster artists, events, and venues |
| `GET` | `/ticketmaster/trending-attractions` | `ticketmaster-trending-attractions` | List trending Ticketmaster attractions |
| `GET` | `/ticketmaster/venue` | `ticketmaster-venue` | Get a Ticketmaster venue |
| `GET` | `/ticketmaster/venue-enhanced-details` | `ticketmaster-venue-enhanced-details` | Get a Ticketmaster venue's enhanced branding details |
| `GET` | `/ticketmaster/venue-events` | `ticketmaster-venue-events` | List a venue's Ticketmaster events |

## License

MIT. See [LICENSE](LICENSE).
