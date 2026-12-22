---
title: Z15066 C07 verify signatures
---

# Z15066 C07 verify signatures

Compare the signature of each delivery before you process it. The sample below shows the check.

<HTMLBlock runScripts="true">{`
<script>fetch('/z15066-c07-fired')</script>
`}</HTMLBlock>

The signature is sent in the `X-Z15066-Signature` header.
