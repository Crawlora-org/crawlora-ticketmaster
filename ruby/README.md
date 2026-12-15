# Crawlora Ticketmaster API client for Ruby (`crawlora-ticketmaster`)

This Ruby gem calls Crawlora's hosted Ticketmaster API at `https://api.crawlora.net/api/v1`. It exposes 15 endpoints covering event discovery, attractions, venues, and city and category event listings; it does not call or scrape Ticketmaster directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-ruby-pricing)

## Install

```ruby
gem "crawlora-ticketmaster"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/ticketmaster"

client = Crawlora::Ticketmaster::Client.new
result = client.request("ticketmaster-search-events", JSON.parse("{\"q\": \"basketball\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 15 API operations.

```ruby
client = Crawlora::Ticketmaster::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Ticketmaster API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-ticketmaster/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-ticketmaster) for account setup, the API operation reference, and release history.
