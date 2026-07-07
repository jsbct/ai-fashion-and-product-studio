# API Contract Sample

The private backend uses authenticated endpoints for uploads, generation jobs, gallery assets, billing credits, and account settings. This public document shows the intended shape without exposing production internals.

## Create generation

```http
POST /v1/generations
Content-Type: application/json
Authorization: Bearer <token>
```

```json
{
  "mode": "product_to_model",
  "asset_ids": ["asset_123"],
  "prompt": "studio grey background, front view",
  "settings": {
    "aspect_ratio": "4:5",
    "resolution": "2k",
    "shots": 4
  }
}
```

## Response

```json
{
  "id": "gen_abc123",
  "status": "queued",
  "mode": "product_to_model",
  "estimated_seconds": 35
}
```

## Generation lifecycle

```text
uploaded -> validated -> queued -> processing -> completed -> saved_to_gallery
```

## Production-only responsibilities

- File validation and moderation
- Private object storage
- User authentication and authorization
- Credit accounting and paid plan checks
- AI provider routing
- Webhook processing
- Audit logging
