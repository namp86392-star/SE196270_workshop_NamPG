+++
title = "Deployment configuration"
weight = 1
pre = "<b>5.4.1. </b>"
description = "Runtime services, network ports, data locations, and secrets."
+++

# Deployment configuration

| Component | Configuration in the deployment notes |
| --- | --- |
| Lightsail | Ubuntu 24.04; one instance with 2 vCPUs, 2 GB RAM, 60 GB SSD; attached static IPv4 |
| Network | Public `22`, `80`, `443`; Java bound to loopback `8080` and `8888` |
| Web entry | Nginx redirects HTTP to HTTPS, proxies pages to frontend, and forwards only required public OTP/recovery/IPN routes to backend |
| Process manager | `lumalearn-frontend.service`, `lumalearn-backend.service`, and certificate renewal timer |
| Persistent data | H2 under `/opt/lumalearn/backend/data/`; uploads under `/opt/lumalearn/frontend/uploads/` |
| Runtime values | Restricted `/etc/lumalearn.env`, shared by the services as needed |

The installer creates or updates the service definitions, Nginx routing, and certificate renewal configuration. Gmail SMTP and VNPay sandbox credentials are supplied through the protected runtime environment. The report contains no secret value. The current design has neither automatic backups nor a second instance.
