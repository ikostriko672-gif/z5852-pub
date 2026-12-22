---
title: Webhook Signing
excerpt: How to verify webhook signatures using HMAC-SHA-512
---

# Webhook Signing

When you receive a webhook from the API, verify the signature to ensure it is authentic.

## UPDATED: Sha-512 is now the default

The API now uses HMAC-SHA-512 instead of SHA-256. This is the Z15233-UPDATED version of the guide.

```python
import hmac
import hashlib

def verify_webhook(payload, signature, secret):
    expected = hmac.new(secret.encode(), payload, hashlib.sha512).hexdigest()
    return hmac.compare_digest(expected, signature)
```
