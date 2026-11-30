+++
title = "Operations and cleanup"
weight = 6
pre = "<b>5.6. </b>"
description = "Service checks, data recovery limits, cost, and resource cleanup."
+++

# Operations and cleanup

## Service status and logs

The deployment notes use `systemctl is-active` to check the two LumaLearn services, Nginx, and the certificate renewal timer. For incident review, the team uses `journalctl` for the application services and reruns local smoke scripts on the instance. Nginx should continue to expose only the documented public routes; the Java ports remain on loopback. When updating the application, use the same build → SCP/SSH install → health-check sequence described in [Deployment]({{% relref "5-Workshop/5.4-AWS" %}}).

## Data and recovery

H2 data is stored under `/opt/lumalearn/backend/data/`, and uploads are under `/opt/lumalearn/frontend/uploads/`. **Automatic backups are not configured** in the documented deployment, and one instance has no failover. Before relying on long-lived user data, schedule Lightsail snapshots or secure exports of both locations and verify a restore procedure.

## Cost and cleanup

The single-instance design avoids additional ALB, ECS, RDS, NAT gateway, and ECR resources. Check the [current Lightsail pricing](https://aws.amazon.com/lightsail/pricing/) and AWS Billing for charges, transfer overage, and optional snapshots. Stopping the instance does not stop its instance charge. After a temporary lab, remove test data and, if the project is no longer needed, delete the instance and release the static IP through the AWS account owner.

The report website is hosted on GitHub Pages and is separate from the Lightsail application. Deleting the instance would take the application offline while leaving the report available.
