#!/usr/bin/env python3
"""Checks every blog article and, with --preview, renders a quick local HTML preview of one.

Run from anywhere: python3 blog/tools/check.py [--preview YYYY-MM-DD-slug]
Needs PyYAML (pip install pyyaml); --preview also needs Markdown (pip install markdown).
"""
import argparse
import datetime
import html
import os
import re
import sys
import tempfile

try:
    import yaml
except ImportError:
    sys.exit("Missing PyYAML: run 'pip install pyyaml' and try again.")

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
POSTS = os.path.join(ROOT, "blog", "_posts")
IMAGES = os.path.join(ROOT, "blog", "images")
SITE = "https://ibambinidelcircomassimo.it"
LANGS = ("it", "en")
FIELDS = {"title": str, "description": str, "author": str, "image": str, "image_alt": str, "draft": bool}
REQUIRED = ("title", "description", "author", "image", "draft")
SHARED = ("draft", "author", "image")
FILENAME = re.compile(r"^(\d{4})-(\d{2})-(\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)\.md$")
IMAGE_NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*\.(jpg|jpeg|png|webp)$")
LONG_DASHES = ("\u2014", "\u2013")
MARKDOWN_IMAGE = re.compile(r"!\[([^\]]*)\]\(\s*([^)\s]+)[^)]*\)")
# Keeps pages fast on mobile; a 1600px wide JPEG at quality 80 is well below this.
MAX_IMAGE_KB = 500


def read_article(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not match:
        raise ValueError("must start with a front matter block between two '---' lines")
    data = yaml.safe_load(match.group(1)) or {}
    if not isinstance(data, dict):
        raise ValueError("front matter must be a list of 'key: value' lines")
    return data, match.group(2)


def check_image(src, folder, errors, where):
    prefix = "/blog/images/" + folder + "/"
    if not src.startswith(prefix):
        errors.append(f"{where}: image '{src}' must be inside {prefix}")
        return
    path = os.path.join(ROOT, src.lstrip("/"))
    if not os.path.isfile(path):
        errors.append(f"{where}: image '{src}' does not exist")


def check_article(lang, name, errors, warnings):
    where = f"blog/_posts/{lang}/{name}"
    match = FILENAME.match(name)
    if not match:
        errors.append(f"{where}: file name must look like YYYY-MM-DD-words-with-dashes.md (lowercase, no accents)")
        return None
    try:
        datetime.date(int(match.group(1)), int(match.group(2)), int(match.group(3)))
    except ValueError:
        errors.append(f"{where}: the date in the file name is not a real date")
    try:
        data, body = read_article(os.path.join(POSTS, lang, name))
    except (ValueError, yaml.YAMLError) as e:
        errors.append(f"{where}: {e}")
        return None

    for key in data:
        if key not in FIELDS:
            errors.append(f"{where}: unknown field '{key}' (allowed: {', '.join(FIELDS)})")
    for key in REQUIRED:
        if key not in data:
            errors.append(f"{where}: missing field '{key}'")
    for key, kind in FIELDS.items():
        value = data.get(key)
        if value is None:
            continue
        if not isinstance(value, kind):
            expected = "true or false" if kind is bool else "text"
            errors.append(f"{where}: field '{key}' must be {expected}")
        elif kind is str and not value.strip():
            errors.append(f"{where}: field '{key}' is empty")

    if isinstance(data.get("title"), str) and len(data["title"]) > 100:
        errors.append(f"{where}: title is longer than 100 characters")
    if isinstance(data.get("description"), str) and len(data["description"]) > 200:
        errors.append(f"{where}: description is longer than 200 characters")
    if isinstance(data.get("author"), str) and len(data["author"].split()) < 2:
        errors.append(f"{where}: author must be first name and surname, e.g. 'Ginevra Papini'")

    folder = name[:-3]
    if isinstance(data.get("image"), str):
        check_image(data["image"], folder, errors, where)
    if not body.strip():
        errors.append(f"{where}: the article text is empty")
    if re.search(r"^# ", body, re.M):
        errors.append(f"{where}: do not use '# ' headings, the title is shown automatically; use '## ' for sections")
    for key in ("title", "description", "image_alt"):
        if isinstance(data.get(key), str) and any(d in data[key] for d in LONG_DASHES):
            warnings.append(f"{where}: field '{key}' has a long dash (— or –): a comma, a full stop or brackets usually read better")
    if any(d in body for d in LONG_DASHES):
        warnings.append(f"{where}: the text has a long dash (— or –): a comma, a full stop or brackets usually read better")
    if "{{" in body or "{%" in body:
        errors.append(f"{where}: the text cannot contain '{{{{' or '{{%'")
    for alt, src in MARKDOWN_IMAGE.findall(body):
        check_image(src, folder, errors, where)
        if not alt.strip():
            errors.append(f"{where}: image '{src}' needs a description between the square brackets")
    return data


def check_images(folders, errors, warnings):
    if not os.path.isdir(IMAGES):
        return
    for folder in sorted(os.listdir(IMAGES)):
        path = os.path.join(IMAGES, folder)
        if not os.path.isdir(path):
            errors.append(f"blog/images/{folder}: images must be inside a folder named like the article")
            continue
        if folder not in folders:
            warnings.append(f"blog/images/{folder}: no article with this name")
        for name in sorted(os.listdir(path)):
            where = f"blog/images/{folder}/{name}"
            if name.startswith("."):
                continue
            if not IMAGE_NAME.match(name):
                errors.append(f"{where}: image names must be lowercase words with dashes and end in .jpg, .png or .webp")
            size_kb = os.path.getsize(os.path.join(path, name)) / 1024
            if size_kb > MAX_IMAGE_KB:
                errors.append(f"{where}: {size_kb:.0f} KB, must be at most {MAX_IMAGE_KB} KB (resize to 1600px wide and compress)")


def urls(name):
    match = FILENAME.match(name)
    path = f"/blog/{match.group(1)}/{match.group(2)}/{match.group(4)}/"
    return SITE + path, SITE + "/en" + path


def check_all():
    errors, warnings, articles = [], [], {}
    if os.path.isdir(POSTS):
        for entry in sorted(os.listdir(POSTS)):
            if entry not in LANGS:
                errors.append(f"blog/_posts/{entry}: articles go in blog/_posts/it/ and blog/_posts/en/ only")
    for lang in LANGS:
        folder = os.path.join(POSTS, lang)
        for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
            if name.startswith("."):
                continue
            data = check_article(lang, name, errors, warnings)
            articles.setdefault(name, {})[lang] = data

    for name, versions in sorted(articles.items()):
        for lang in LANGS:
            if lang not in versions:
                other = next(iter(versions))
                errors.append(f"blog/_posts/{other}/{name}: missing the {lang} version blog/_posts/{lang}/{name}")
        if all(versions.get(lang) for lang in LANGS):
            for key in SHARED:
                if versions["it"].get(key) != versions["en"].get(key):
                    errors.append(f"{name}: field '{key}' must be the same in the it and en versions")

    check_images({name[:-3] for name in articles}, errors, warnings)
    return articles, errors, warnings


def preview(name, articles):
    try:
        import markdown
    except ImportError:
        sys.exit("Missing Markdown: run 'pip install markdown' and try again.")
    if name.endswith(".md"):
        name = name[:-3]
    versions = articles.get(name + ".md")
    if not versions:
        sys.exit(f"No article named {name}")
    out_dir = os.path.join(tempfile.gettempdir(), "blog-preview")
    os.makedirs(out_dir, exist_ok=True)
    images_url = "file://" + IMAGES + "/"
    paths = []
    for lang in LANGS:
        data, body = read_article(os.path.join(POSTS, lang, name + ".md"))
        content = markdown.markdown(body, extensions=["extra"]).replace('"/blog/images/', '"' + images_url)
        cover = data.get("image", "").replace("/blog/images/", images_url)
        page = PREVIEW_TEMPLATE.format(
            lang=lang,
            site=SITE,
            title=html.escape(data.get("title", "")),
            author=html.escape(data.get("author", "")),
            description=html.escape(data.get("description", "")),
            cover=html.escape(cover),
            alt=html.escape(data.get("image_alt") or data.get("title", "")),
            content=content,
        )
        path = os.path.join(out_dir, f"{name}-{lang}.html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(page)
        paths.append(path)
    return paths


PREVIEW_TEMPLATE = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link href="{site}/plugins/bootstrap/css/bootstrap.min.css" rel="stylesheet">
<link href="{site}/plugins/font-awesome/css/font-awesome.min.css" rel="stylesheet">
<link href="https://fonts.googleapis.com/css?family=Open+Sans:400,300,600,700" rel="stylesheet">
<link href="https://fonts.googleapis.com/css?family=Dosis:400,300,600,700" rel="stylesheet">
<link href="{site}/css/style.css" rel="stylesheet">
<link href="{site}/css/colors/default.css" rel="stylesheet">
<link href="{site}/css/custom.css" rel="stylesheet">
</head>
<body>
<div class="blogDraftBanner"><div class="container"><strong>Anteprima locale</strong> approssimativa: l'anteprima vera è quella sul sito.</div></div>
<section class="mainContent full-width clearfix blogPost">
  <div class="container"><div class="row">
    <div class="col-lg-8 col-lg-offset-2 col-md-10 col-md-offset-1 col-xs-12 block">
      <div class="thumbnail thumbnailContent">
        <img src="{cover}" alt="{alt}" class="img-responsive">
        <div class="caption border-color-3 singleBlog">
          <h1 class="color-3">{title}</h1>
          <ul class="list-inline blogInfo"><li><i class="fa fa-user"></i> {author}</li></ul>
          <p><em>{description}</em></p>
          <div class="blogContent">{content}</div>
          <p class="blogSignature"><strong class="color-3">{author}</strong></p>
        </div>
      </div>
    </div>
  </div></div>
</section>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--preview", metavar="YYYY-MM-DD-slug", help="also write a local HTML preview of this article")
    args = parser.parse_args()

    articles, errors, warnings = check_all()
    for warning in warnings:
        print("WARNING " + warning)
    for error in errors:
        print("ERROR   " + error)
    if errors:
        print(f"\n{len(errors)} problem(s) to fix before publishing.")
        sys.exit(1)

    print(f"OK: {len(articles)} article(s) checked.")
    for name, versions in sorted(articles.items()):
        it_url, en_url = urls(name)
        state = "draft" if versions["it"]["draft"] else "published"
        print(f"  {name[:-3]} [{state}]\n    it: {it_url}\n    en: {en_url}")
    if args.preview:
        for path in preview(args.preview, articles):
            print("Preview: " + path)


if __name__ == "__main__":
    main()
