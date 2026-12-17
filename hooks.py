"""MkDocs hook: fill in the base URL of the large-file storage server.

Markdown pages write download links as `{{ storage_url }}/<file>`; the value
comes from `extra.storage_url` in mkdocs.yml, so moving the files to another
host is a one-line change.
"""

TOKEN = "{{ storage_url }}"


def on_page_markdown(markdown, page, config, files):
    return markdown.replace(TOKEN, config["extra"]["storage_url"].rstrip("/"))
