require_relative "lib/crawlora/ticketmaster/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-ticketmaster"
  spec.version = Crawlora::Ticketmaster::VERSION
  spec.summary = "Ticketmaster API client for Crawlora (15 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Ticketmaster API. Access event discovery, attractions, venues, and city and category event listings. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=ticketmaster-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-ticketmaster", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-ticketmaster/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
