require "json"
require "net/http"
require "uri"

module Crawlora
  module Ticketmaster
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"ticketmaster-attraction": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-attraction", "method": "GET", "params": [{"description": "Numeric Ticketmaster attraction id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "1688071"}], "path": "/ticketmaster/attraction", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "ticketmaster-attraction-events": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-attraction-events", "method": "GET", "params": [{"description": "Numeric Ticketmaster attraction id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "1688071"}, {"default": 0, "description": "Zero-based page (0-49)", "in": "query", "maximum": 49, "minimum": 0, "name": "page", "type": "integer"}, {"default": "date", "description": "Result order", "enum": ["relevance", "date"], "in": "query", "name": "sort", "type": "string"}], "path": "/ticketmaster/attraction-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["relevance", "date"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "ticketmaster-attraction-related": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-attraction-related", "method": "GET", "params": [{"description": "Numeric Ticketmaster attraction id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "1688071"}], "path": "/ticketmaster/attraction-related", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "ticketmaster-attraction-reviews": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-attraction-reviews", "method": "GET", "params": [{"description": "Numeric Ticketmaster attraction id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "1688071"}, {"default": 0, "description": "Result offset (0-9995)", "in": "query", "maximum": 9995, "minimum": 0, "name": "offset", "type": "integer"}, {"default": 10, "description": "Reviews per page (10-50)", "in": "query", "maximum": 50, "minimum": 10, "name": "limit", "type": "integer"}], "path": "/ticketmaster/attraction-reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "ticketmaster-discover-categories": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-discover-categories", "method": "GET", "params": [{"default": "all", "description": "Discover section", "enum": ["all", "concerts", "sports", "arts-theater", "family"], "in": "query", "name": "section", "type": "string"}, {"default": 1, "description": "One-based page", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": 50, "description": "Categories per page", "in": "query", "maximum": 100, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/ticketmaster/discover-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["all", "concerts", "sports", "arts-theater", "family"], "in": "query", "name": "section", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "ticketmaster-discover-category-events": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-discover-category-events", "method": "GET", "params": [{"description": "Ticketmaster discover category id", "in": "query", "name": "category_id", "required": true, "type": "string", "x-example": "KnvZfZ7vAeA"}, {"default": 0, "description": "Zero-based page", "in": "query", "maximum": 49, "minimum": 0, "name": "page", "type": "integer"}], "path": "/ticketmaster/discover-category-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "ticketmaster-discover-cities": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-discover-cities", "method": "GET", "params": [{"default": "US", "description": "Two-letter country code", "in": "query", "name": "country", "type": "string"}, {"default": 1, "description": "One-based page", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"default": 50, "description": "Cities per page", "in": "query", "maximum": 100, "minimum": 1, "name": "per_page", "type": "integer"}], "path": "/ticketmaster/discover-cities", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "ticketmaster-discover-city-events": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-discover-city-events", "method": "GET", "params": [{"description": "Ticketmaster discover city slug", "in": "query", "name": "city", "required": true, "type": "string", "x-example": "new-york-city"}, {"default": "US", "description": "Two-letter country code matching the selected city", "in": "query", "name": "country", "type": "string"}, {"default": 0, "description": "Zero-based page", "in": "query", "maximum": 49, "minimum": 0, "name": "page", "type": "integer"}], "path": "/ticketmaster/discover-city-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city", "required": true, "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "ticketmaster-event": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-event", "method": "GET", "params": [{"description": "Ticketmaster event id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "04006319DDEA2CD5"}], "path": "/ticketmaster/event", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "ticketmaster-search-events": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-search-events", "method": "GET", "params": [{"description": "Artist, event, team, or venue query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "ariana grande"}, {"default": 0, "description": "Zero-based page (0-49)", "in": "query", "maximum": 49, "minimum": 0, "name": "page", "type": "integer"}, {"default": "relevance", "description": "Result order", "enum": ["relevance", "date"], "in": "query", "name": "sort", "type": "string"}], "path": "/ticketmaster/search-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["relevance", "date"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "ticketmaster-suggest": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-suggest", "method": "GET", "params": [{"description": "Partial artist, event, team, or venue query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "arian"}], "path": "/ticketmaster/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "ticketmaster-trending-attractions": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-trending-attractions", "method": "GET", "params": [], "path": "/ticketmaster/trending-attractions", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "ticketmaster-venue": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-venue", "method": "GET", "params": [{"description": "Numeric Ticketmaster venue id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "32882"}], "path": "/ticketmaster/venue", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "ticketmaster-venue-enhanced-details": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-venue-enhanced-details", "method": "GET", "params": [{"description": "Numeric Ticketmaster venue id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "32882"}], "path": "/ticketmaster/venue-enhanced-details", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "ticketmaster-venue-events": {"bodyParam": null, "bodyRequired": false, "id": "ticketmaster-venue-events", "method": "GET", "params": [{"description": "Numeric Ticketmaster venue id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "32882"}, {"default": 0, "description": "Zero-based page (0-49)", "in": "query", "maximum": 49, "minimum": 0, "name": "page", "type": "integer"}, {"default": "date", "description": "Result order", "enum": ["relevance", "date"], "in": "query", "name": "sort", "type": "string"}], "path": "/ticketmaster/venue-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["relevance", "date"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["ticketmaster-attraction", "ticketmaster-attraction-events", "ticketmaster-attraction-related", "ticketmaster-attraction-reviews", "ticketmaster-discover-categories", "ticketmaster-discover-category-events", "ticketmaster-discover-cities", "ticketmaster-discover-city-events", "ticketmaster-event", "ticketmaster-search-events", "ticketmaster-suggest", "ticketmaster-trending-attractions", "ticketmaster-venue", "ticketmaster-venue-enhanced-details", "ticketmaster-venue-events"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-ticketmaster-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('attraction') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ticketmaster-attraction', params, response_type: response_type)
      end
      define_method('attraction_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ticketmaster-attraction-events', params, response_type: response_type)
      end
      define_method('attraction_related') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ticketmaster-attraction-related', params, response_type: response_type)
      end
      define_method('attraction_reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ticketmaster-attraction-reviews', params, response_type: response_type)
      end
      define_method('discover_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ticketmaster-discover-categories', params, response_type: response_type)
      end
      define_method('discover_category_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ticketmaster-discover-category-events', params, response_type: response_type)
      end
      define_method('discover_cities') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ticketmaster-discover-cities', params, response_type: response_type)
      end
      define_method('discover_city_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ticketmaster-discover-city-events', params, response_type: response_type)
      end
      define_method('event') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ticketmaster-event', params, response_type: response_type)
      end
      define_method('search_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ticketmaster-search-events', params, response_type: response_type)
      end
      define_method('suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ticketmaster-suggest', params, response_type: response_type)
      end
      define_method('trending_attractions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ticketmaster-trending-attractions', params, response_type: response_type)
      end
      define_method('venue') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ticketmaster-venue', params, response_type: response_type)
      end
      define_method('venue_enhanced_details') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ticketmaster-venue-enhanced-details', params, response_type: response_type)
      end
      define_method('venue_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('ticketmaster-venue-events', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
