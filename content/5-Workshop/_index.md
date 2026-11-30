+++
title = "Workshop"
weight = 5
pre = "<b>5. </b>"
+++

# Deploying LumaLearn on AWS

This workshop follows the structure of the [EduFlow deployment example](https://l1nkinpark.github.io/EduFlowPlatform/5-workshop/) while documenting **LumaLearn's actual Lightsail architecture**. The application uses one Lightsail instance, Nginx, two Spring Boot services, an on-disk H2 database, and local file storage. The report website itself is published separately through GitHub Pages.

## Deployment snapshot

| Item | Documented or checked result |
| --- | --- |
| Application | [LumaLearn over HTTPS](https://34.232.188.124/) |
| Region and compute | `us-east-1`; one Amazon Lightsail Linux instance, 2 vCPUs, 2 GB RAM, 60 GB SSD |
| Public web pages | Home, course catalog, sign-in, and About returned HTTP `200` on 30 November 2026; [HTTP evidence](https://namp86392-star.github.io/SE196270_workshop_NamPG/evidence/lumalearn-http-2026-11-30.json) |
| Application services | Nginx proxies to frontend `127.0.0.1:8080`; backend REST service listens on `127.0.0.1:8888` |
| Data | H2 file database and course uploads on the instance disk |
| Delivery | Maven builds two JARs; SCP/SSH deployment script installs them as `systemd` services |
| Integrations | Gmail SMTP OTP and VNPay sandbox are configured; a complete test-card transaction is not yet verified |

The HTTP evidence checks public page availability only. The application deployment notes record role-based sign-in, private API access, OTP sending, signed sandbox checkout URL generation, and IPN signature checks; those checks were not rerun as part of the public-page check above.

{{< children description="true" >}}
