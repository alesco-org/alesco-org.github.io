# Each language build keeps only its own blog posts (blog/_posts/<lang>/) and hides drafts from listings and sitemap.
Jekyll::Hooks.register :site, :post_read do |site|
  lang = site.config["lang"]
  site.posts.docs.reject! do |post|
    parts = post.relative_path.split("/")
    parts[0, 2] == ["blog", "_posts"] && parts[2] != lang
  end
  site.posts.docs.each do |post|
    post.data["listed"] = !post.data["draft"] || site.config["blog_show_drafts"] == true
    post.data["sitemap"] = false if post.data["draft"]
  end
end
