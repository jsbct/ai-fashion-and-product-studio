# AI Fashion Product Studio

Public product preview for an AI-assisted image workspace for fashion brands, ecommerce teams, and marketplace sellers.

This repository is a trimmed public slice of a larger private product. It is intentionally safe to publish: it contains no production credentials, no customer data, no payment integration secrets, and no proprietary generation prompts.

## What the product does

The project helps teams turn product and apparel photos into commercial visuals:

- Product to Model: place garments or accessories on a consistent AI model.
- Lifestyle with Model: create campaign-style model photos in realistic scenes.
- Product Staging: generate ecommerce-ready product scenes.
- AI Edit: upscale, refine, or adjust existing images.
- Image to Video: turn approved images into short motion assets.

The private production app is built with a Next.js frontend and a FastAPI backend. This public repository includes a lightweight static demo and a mock API shape so reviewers can understand the service without needing access to private infrastructure.

## Repository contents

```text
.
|-- index.html
|-- src/
|   |-- app.js
|   `-- styles.css
|-- api/
|   |-- app.py
|   `-- requirements.txt
`-- docs/
    |-- api-contract.md
    `-- security-and-privacy.md
```



## Running the static preview

No build step is required.

```bash
python -m http.server 8080
```

Then open:

```text
http://localhost:8080
```



## Running the mock API

```bash
cd api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload --port 8000
```

Health check:

```text
http://localhost:8000/health
```



## Status

This public repository is for product verification and technical review. The production system is private while billing, user accounts, storage, and AI provider integrations are operated in a secure environment.

