+++
title = "Lightsail instance and HTTPS"
weight = 3
pre = "<b>5.4.3. </b>"
description = "systemd services, Nginx routing, certificates, and health checks."
+++

# Lightsail instance and HTTPS

The `install.sh` script creates the application directories and an unprivileged service account, atomically replaces the uploaded JARs, then defines and starts the frontend and backend `systemd` services. It checks `127.0.0.1:8888/actuator/health` and the frontend at `127.0.0.1:8080/` before considering the release healthy.

Nginx listens on public HTTP/HTTPS, redirects HTTP to HTTPS, and forwards ordinary pages to the frontend. Signup, password recovery, and VNPay IPN routes are the limited public backend exceptions. Other REST routes remain on loopback. A Let's Encrypt IP certificate is renewed by a daily `systemd` timer, which reloads Nginx after renewal.

This is a single-instance architecture. Its H2 database and course uploads are on the instance disk; losing the instance without a snapshot or export could lose that data.
