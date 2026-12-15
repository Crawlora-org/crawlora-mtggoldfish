require_relative "lib/crawlora/mtggoldfish/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-mtggoldfish"
  spec.version = Crawlora::Mtggoldfish::VERSION
  spec.summary = "MTGGoldfish API client for Crawlora (18 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted MTGGoldfish API. Access Magic card prices, deck search, tournament results, and format metagames. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mtggoldfish-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-mtggoldfish", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-mtggoldfish/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
