# Reloads _i18n/*.yml on every rebuild so translation edits show up without restarting `jekyll serve`.
# Cleared only before the default language, whose strings the other languages fall back to.
Jekyll::Hooks.register :site, :after_reset do |site|
  site.parsed_translations&.clear if site.config["lang"] == site.config["default_lang"]
end
