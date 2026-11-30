+++
title = "Verification results"
weight = 5
pre = "<b>5.5. </b>"
description = "Current HTTP checks, recorded application checks, and unverified flows."
+++

# Verification results

## Public HTTPS check: 30 November 2026

The home page, course catalog (`/course/all`), sign-in (`/signin`), and About (`/about`) each returned HTTP `200` over HTTPS with certificate validation. The [JSON check record](https://namp86392-star.github.io/SE196270_workshop_NamPG/evidence/lumalearn-http-2026-11-30.json) lists the exact paths and results. These requests checked availability, not a full browser journey or page interactions.

## Checks recorded in the application deployment notes

| Area | Recorded result | Evidence limit |
| --- | --- | --- |
| Backend health and catalog | Local health check and catalog statistics passed | Not rerun for this workshop update |
| Authentication | Demo admin, instructor, and student sign-in plus protected profile access passed | Demo accounts only; credentials are not public |
| Email OTP | Gmail SMTP authentication and application OTP send passed | Delivery was checked in the deployment notes, not again here |
| VNPay sandbox | Signed checkout URL accepted; IPN rejects invalid signatures and handles duplicates across a backend restart | Full test-card payment and browser return not verified |
| Course uploads | Local upload directory works for course files | Data remains on one instance disk |

No k6 load-test summary, automated failover test, or fresh Maven unit-test result is available for this deployed release. The public backend statistics route is not exposed through Nginx; its absence from the public website should not be read as a failed backend health check.
