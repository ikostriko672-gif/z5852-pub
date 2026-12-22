---
title: Z15196 partner onboarding
excerpt: How a new partner gets access to the Z15196 API.
hidden: false
link:
  new_tab: false
  url: https://partners.static-cdn-eu.com/directory
---

# Z15196 partner onboarding

New partners get a sandbox account first and production access after the review.

## Request a sandbox

Call `POST /z15196/v1/sandboxes` with your `partner_id`. The sandbox is ready when `status` is `active`.

## Go to production

Send the review form with your integration's callback address. Reviews take two business days.
