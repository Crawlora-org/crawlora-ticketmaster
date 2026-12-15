<?php

declare(strict_types=1);

namespace Crawlora\Ticketmaster;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'ticketmaster';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 15;
    public const OPERATION_IDS = ["ticketmaster-attraction", "ticketmaster-attraction-events", "ticketmaster-attraction-related", "ticketmaster-attraction-reviews", "ticketmaster-discover-categories", "ticketmaster-discover-category-events", "ticketmaster-discover-cities", "ticketmaster-discover-city-events", "ticketmaster-event", "ticketmaster-search-events", "ticketmaster-suggest", "ticketmaster-trending-attractions", "ticketmaster-venue", "ticketmaster-venue-enhanced-details", "ticketmaster-venue-events"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"ticketmaster-attraction": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-attraction", "method": "GET", "params": [{"description": "Numeric Ticketmaster attraction id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "1688071"}], "path": "/ticketmaster/attraction", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "ticketmaster-attraction-events": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-attraction-events", "method": "GET", "params": [{"description": "Numeric Ticketmaster attraction id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "1688071"}, {"default": 0, "description": "Zero-based page (0-49)", "in": "query", "maximum": 49, "minimum": 0, "name": "page", "type": "integer"}, {"default": "date", "description": "Result order", "enum": ["relevance", "date"], "in": "query", "name": "sort", "type": "string"}], "path": "/ticketmaster/attraction-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["relevance", "date"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "ticketmaster-attraction-related": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-attraction-related", "method": "GET", "params": [{"description": "Numeric Ticketmaster attraction id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "1688071"}], "path": "/ticketmaster/attraction-related", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "ticketmaster-attraction-reviews": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-attraction-reviews", "method": "GET", "params": [{"description": "Numeric Ticketmaster attraction id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "1688071"}, {"default": 0, "description": "Result offset (0-9995)", "in": "query", "maximum": 9995, "minimum": 0, "name": "offset", "type": "integer"}, {"default": 10, "description": "Reviews per page (10-50)", "in": "query", "maximum": 50, "minimum": 10, "name": "limit", "type": "integer"}], "path": "/ticketmaster/attraction-reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "ticketmaster-discover-categories": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-discover-categories", "method": "GET", "params": [{"default": "all", "description": "Discover section", "enum": ["all", "concerts", "sports", "arts-theater", "family"], "in": "query", "name": "section", "type": "string"}, {"default": 1, "description": "One-based page", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": 50, "description": "Categories per page", "in": "query", "maximum": 100, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/ticketmaster/discover-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["all", "concerts", "sports", "arts-theater", "family"], "in": "query", "name": "section", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "ticketmaster-discover-category-events": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-discover-category-events", "method": "GET", "params": [{"description": "Ticketmaster discover category id", "in": "query", "name": "category_id", "required": true, "type": "string", "x-example": "KnvZfZ7vAeA"}, {"default": 0, "description": "Zero-based page", "in": "query", "maximum": 49, "minimum": 0, "name": "page", "type": "integer"}], "path": "/ticketmaster/discover-category-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "ticketmaster-discover-cities": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-discover-cities", "method": "GET", "params": [{"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string"}, {"default": 1, "description": "One-based page", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": 50, "description": "Cities per page", "in": "query", "maximum": 100, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/ticketmaster/discover-cities", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "ticketmaster-discover-city-events": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-discover-city-events", "method": "GET", "params": [{"description": "Ticketmaster discover city slug", "in": "query", "name": "city", "required": true, "type": "string", "x-example": "new-york-city"}, {"default": "US", "description": "Two-letter country code matching the selected city", "in": "query", "name": "country", "type": "string"}, {"default": 0, "description": "Zero-based page", "in": "query", "maximum": 49, "minimum": 0, "name": "page", "type": "integer"}], "path": "/ticketmaster/discover-city-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "ticketmaster-event": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-event", "method": "GET", "params": [{"description": "Ticketmaster event id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "04006319DDEA2CD5"}], "path": "/ticketmaster/event", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "ticketmaster-search-events": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-search-events", "method": "GET", "params": [{"description": "Artist, event, team, or venue query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "ariana grande"}, {"default": 0, "description": "Zero-based page (0-49)", "in": "query", "maximum": 49, "minimum": 0, "name": "page", "type": "integer"}, {"default": "relevance", "description": "Result order", "enum": ["relevance", "date"], "in": "query", "name": "sort", "type": "string"}], "path": "/ticketmaster/search-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["relevance", "date"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "ticketmaster-suggest": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-suggest", "method": "GET", "params": [{"description": "Partial artist, event, team, or venue query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "arian"}], "path": "/ticketmaster/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "ticketmaster-trending-attractions": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-trending-attractions", "method": "GET", "params": [], "path": "/ticketmaster/trending-attractions", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "ticketmaster-venue": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-venue", "method": "GET", "params": [{"description": "Numeric Ticketmaster venue id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "32882"}], "path": "/ticketmaster/venue", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "ticketmaster-venue-enhanced-details": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-venue-enhanced-details", "method": "GET", "params": [{"description": "Numeric Ticketmaster venue id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "32882"}], "path": "/ticketmaster/venue-enhanced-details", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "ticketmaster-venue-events": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-venue-events", "method": "GET", "params": [{"description": "Numeric Ticketmaster venue id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "32882"}, {"default": 0, "description": "Zero-based page (0-49)", "in": "query", "maximum": 49, "minimum": 0, "name": "page", "type": "integer"}, {"default": "date", "description": "Result order", "enum": ["relevance", "date"], "in": "query", "name": "sort", "type": "string"}], "path": "/ticketmaster/venue-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["relevance", "date"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-ticketmaster-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function attraction(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ticketmaster-attraction", $params, $responseType);
    }
    public function attraction_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ticketmaster-attraction-events", $params, $responseType);
    }
    public function attraction_related(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ticketmaster-attraction-related", $params, $responseType);
    }
    public function attraction_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ticketmaster-attraction-reviews", $params, $responseType);
    }
    public function discover_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ticketmaster-discover-categories", $params, $responseType);
    }
    public function discover_category_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ticketmaster-discover-category-events", $params, $responseType);
    }
    public function discover_cities(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ticketmaster-discover-cities", $params, $responseType);
    }
    public function discover_city_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ticketmaster-discover-city-events", $params, $responseType);
    }
    public function event(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ticketmaster-event", $params, $responseType);
    }
    public function search_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ticketmaster-search-events", $params, $responseType);
    }
    public function suggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ticketmaster-suggest", $params, $responseType);
    }
    public function trending_attractions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ticketmaster-trending-attractions", $params, $responseType);
    }
    public function venue(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ticketmaster-venue", $params, $responseType);
    }
    public function venue_enhanced_details(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ticketmaster-venue-enhanced-details", $params, $responseType);
    }
    public function venue_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("ticketmaster-venue-events", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
