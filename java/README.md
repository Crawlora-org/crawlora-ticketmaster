# Crawlora Ticketmaster API client for Java

The official Java client for Crawlora's hosted Ticketmaster API. It exposes 15 endpoints covering event discovery, attractions, venues, and city and category event listings. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-ticketmaster</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-java-console) to get an API key.

```java
import net.crawlora.ticketmaster.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.searchEvents(Map.ofEntries(Map.entry("q", "basketball")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Ticketmaster API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-ticketmaster/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-ticketmaster)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-java-api-docs)
