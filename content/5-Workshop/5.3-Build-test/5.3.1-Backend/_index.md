+++
title = "Backend checks"
weight = 1
pre = "<b>5.3.1. </b>"
description = "Spring Boot API packaging, private checks, and result limits."
+++

# Backend checks

The backend is packaged with the `lightsail` Maven profile and starts as `lumalearn-backend.service`. It listens on `127.0.0.1:8888`, uses the H2 file database, and exposes an internal `/actuator/health` endpoint. Ordinary REST routes remain private behind Nginx.

The deployment notes record a local smoke script checking public catalog statistics, sign-in for the three seeded roles, and an authenticated `/api/account/me` request. They also record successful Gmail SMTP authentication and application OTP sending. VNPay sandbox checks covered signed checkout URL generation, IPN signature rejection for invalid input, and duplicate notification handling after a backend restart.

These are **documented deployment checks**, not a newly rerun backend test suite. A complete test-card payment and browser return callback remain unverified. No credentials or OTP values are published here.
