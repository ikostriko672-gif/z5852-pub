---
title: Z15001C rate limits
---

# Z15001C rate limits

The `GET /z15001c/v1/items` endpoint accepts 60 requests per minute.

## Response

Above the limit the endpoint returns `429 Too Many Requests` with a `Retry-After` header.
