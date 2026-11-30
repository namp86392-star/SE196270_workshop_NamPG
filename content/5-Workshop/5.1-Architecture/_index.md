+++
title = "Deployment architecture"
weight = 1
pre = "<b>5.1. </b>"
description = "The actual Lightsail topology and editable draw.io design."
+++

# Deployment architecture

## System design

The browser reaches the Lightsail static IP via HTTPS. Nginx terminates TLS and sends web requests to the Spring Boot frontend on loopback port `8080`. The frontend calls the private backend REST service on loopback port `8888`. Nginx exposes only the backend endpoints required for signup/password recovery and the VNPay IPN callback. The backend persists application data in an on-disk H2 database; uploads remain on the instance. Gmail SMTP and VNPay sandbox are external integrations.

{{< lumalearn-architecture >}}

The diagram is the existing **editable draw.io architecture** used in the [Proposal]({{% relref "2-Proposal" %}}). It shows the deployed single-instance design rather than an ECS, ECR, RDS, or ALB design.

## Availability and scope

One instance and one Availability Zone keep costs low. They also mean there is no automatic failover. The database and uploads need a backup plan before the system is used for durable user data. [Operations and cleanup]({{% relref "5-Workshop/5.6-Operations" %}}) records the current limits.
