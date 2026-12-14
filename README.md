# Earth Loading Screen

A website that shows various images with captions from Wikipedia articles.

> **Work in progress**
> The pipeline works for handpicked articles
> Website not built

## How it works

> A Python pipeline fetches Wikipedia articles, extracts images and their captions, and writes the results to a JSON manifest.
> The *future* website reads the manifest, so visitors never call the Wikipedia API themselves.

## Project structure

```
pipeline/
  wiki_client.py      # fetches data from the Wikipedia article
  parser.py           # extracts images and captions from article HTML
  build_manifest.py   # runs the pipeline and writes the results to the JSON manifest
```

## Image licensing

Images are hosted by Wikipedia Commons, and remain under their original licenses.
