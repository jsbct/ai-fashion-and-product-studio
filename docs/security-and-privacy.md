# Security and Privacy Notes

This public repository is a sanitized preview. The production service keeps sensitive behavior outside public code.

## Not included in this repository

- API keys
- Provider tokens
- Payment secrets
- Customer uploads
- Generated customer assets
- Database connection strings
- Production prompts
- Deployment credentials

## Production security model

- Uploaded media is validated before entering the generation pipeline.
- Generation jobs are tied to authenticated users.
- Customer assets are stored in private object storage.
- Billing and credit changes are handled on the server.
- Administrative endpoints are separated from user workflows.
- Logs and audit events are used to trace operational issues.

## Publishing checklist

Before publishing a public verification repository:

- Confirm `.env` files are not present.
- Confirm generated images or customer assets are not present.
- Confirm service credentials are not present.
- Confirm README contact details are accurate.
- Enable GitHub Pages if using the repository as a business website URL.
