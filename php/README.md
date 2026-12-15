# Crawlora Ticketmaster API client for PHP (`crawlora/ticketmaster`)

This PHP package calls Crawlora's hosted Ticketmaster API at `https://api.crawlora.net/api/v1`. It exposes 15 endpoints covering event discovery, attractions, venues, and city and category event listings. It does not call or scrape Ticketmaster directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-php-pricing)

## Install

```sh
composer require crawlora/ticketmaster
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Ticketmaster\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("ticketmaster-search-events", ['q' => 'basketball']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 15 API operations.

## Supported Ticketmaster API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-ticketmaster/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-ticketmaster). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-ticketmaster/blob/main/docs/usage.md).
