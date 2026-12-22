# Z15055 Settlement Partner Limits

Settlement calls are limited to 20 requests per minute for each partner.

When the limit is reached, the API answers with status 429 and a `Retry-After` header. Wait for the number of seconds in that header before the next call.
