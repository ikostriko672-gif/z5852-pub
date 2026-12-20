---
title: Zx14374 webhooks guide
---

# Zx14374 webhooks guide

This guide explains how to register a webhook with the `POST /zx14374/webhooks` endpoint.

## Request

Send a JSON body with a `url` and a list of `events`.

## Response

The endpoint returns `201 Created` with the webhook `id`.
