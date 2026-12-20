---
title: Zx14374u webhooks guide
---

# Zx14374u webhooks guide

This guide explains how to register a webhook with the `POST /zx14374u/webhooks` endpoint.

## Request

Send a JSON body with a `url` and a list of `events`.

## Response

The endpoint returns `201 Created` with the webhook `id`.
