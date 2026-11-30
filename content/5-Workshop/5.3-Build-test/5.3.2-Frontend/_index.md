+++
title = "Frontend checks"
weight = 2
pre = "<b>5.3.2. </b>"
description = "Spring Boot web pages and public HTTPS evidence."
+++

# Frontend checks

The frontend is packaged as `lumalearn-frontend.jar` and runs as `lumalearn-frontend.service` on `127.0.0.1:8080`. Nginx serves it through the attached Lightsail static IP over HTTPS.

On 30 November 2026, direct HTTPS requests with certificate validation returned HTTP `200` for the [home page](https://34.232.188.124/), [course catalog](https://34.232.188.124/course/all), [sign-in page](https://34.232.188.124/signin), and [About page](https://34.232.188.124/about). The machine-readable [HTTP check record](https://namp86392-star.github.io/SE196270_workshop_NamPG/evidence/lumalearn-http-2026-11-30.json) preserves the paths and status codes. The screenshot below is a deployment image retained with the project notes; its capture date is not specified.

![LumaLearn home page with navy and purple branding, course cards, and no people](/SE196270_workshop_NamPG/images/lumalearn-live.png)

An HTTP `200` proves page availability for those requests. It does not prove all interactive flows, authenticated user journeys, or payment completion.
