---
title: Z15196 review checklist
---

# Z15196 review checklist

- Send the `X-Z15196-Partner` header on every request.
- Retry `429` answers after the time in `Retry-After`.
- Verify the webhook signature before you process a delivery.
