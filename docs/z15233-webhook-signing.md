---
title: Webhook Signing
excerpt: How to verify webhook signatures using HMAC-SHA256
---

# Webhook Signing

When you receive a webhook from the API, verify the signature to ensure it is authentic.

## Verification Steps

1. Extract the `X-Signature` header from the request
2. Compute HMAC-SHA256 of the request body using your secret key
3. Compare the computed hash with the header value

```python
import hmac
import hashlib

def verify_webhook(payload, signature, secret):
    expected = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)
```
