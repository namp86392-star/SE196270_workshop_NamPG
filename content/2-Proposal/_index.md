+++
title = "Proposal"
weight = 2
pre = "<b>2. </b>"
+++

# LumaLearn on AWS

**Group project proposal — online learning platform**

This proposal follows the previously drawn **LumaLearn AWS system design**. The architecture and the separate submission files below describe the Lightsail deployment documented in the project. The design uses one instance to keep the recurring infrastructure cost predictable.

## 1. Problem Statement

Students need a consistent path from discovering a course to purchasing it, studying lessons, and tracking progress. Instructors need to create and update courses; administrators need to manage the platform. Splitting these tasks across tools makes course data, orders, and role permissions harder to maintain. The group also needs a practical AWS environment for a working demonstration at a controlled monthly cost.

## 2. Proposed Solution

LumaLearn combines a **Spring Boot web frontend** with a **Spring Boot REST backend**. The proposed AWS setup is the existing design: one **Amazon Lightsail Linux instance** in us-east-1 with **2 vCPUs, 2 GB RAM, and 60 GB SSD**. Nginx handles HTTPS and sends normal website requests to the frontend on local port 8080. The frontend calls the backend on local port 8888. Backend data persists in an **H2 file** on the instance; course uploads use local disk. systemd runs and restarts both Java applications.

An attached static IP provides a stable endpoint. Let's Encrypt supplies TLS certificate renewal. The backend uses Gmail SMTP for signup and password-reset OTP. The purchase flow uses the **VNPay sandbox**, with an IPN callback to the backend to update payment state. This design does not depend on an ALB, RDS, ECS, ECR, or a NAT gateway.

### AWS system design

The diagram below is the previously created draw.io design. Its icons are embedded in the XML, so the architecture remains editable in diagrams.net. The Markdown summary and XML diagram are the **two group submission files**.

{{< lumalearn-architecture >}}

## 3. End-to-end Workflow

1. **Build and deployment:** Source code is built and tested with Maven. Frontend and backend JARs are uploaded through SCP/SSH. The install script replaces the JARs, restarts systemd services, and checks their health.
2. **Web and application data:** A learner visits the site over HTTPS. Nginx forwards web traffic to the frontend, which calls the backend over loopback. The backend reads and writes the H2 database; uploaded course files stay on the instance disk.
3. **Accounts and learning:** Signup and password recovery request an OTP sent through Gmail SMTP. After authentication, students browse courses and track progress, instructors manage course content, and administrators use role-based views.
4. **Sandbox checkout:** The browser follows a signed VNPay sandbox URL. VNPay sends an IPN to the backend, which verifies it and records the result in H2. The signed URL and IPN handling were checked in the deployment documentation; a complete test-card purchase and browser return are still unverified.
5. **Operations:** Nginx redirects HTTP to HTTPS. A timer renews the TLS certificate, while systemd logs support diagnosis and service restarts.

## 4. Additional

- **Security:** The Java services listen on loopback; Nginx exposes only the web entry point and necessary callback routes. Runtime secrets are stored in a restricted environment file on the instance and are excluded from the submission. OTP routes have request-rate limits.
- **Availability:** This is a single-instance, single-AZ design with no automatic failover. H2 data and uploads are stored locally; the documented deployment has no automatic backup. Snapshots or secure exports are needed before depending on long-lived user data.
- **Scope of evidence:** The XML represents the deployed Lightsail layout. The checkout integration is a sandbox demonstration and must not be described as a real payment.

## 5. Cost

The selected **Lightsail Linux 2 GB plan is listed at USD 12/month** for 2 vCPUs and 60 GB SSD, including its transfer allowance. An attached Lightsail static IP has no separate fee while attached. Taxes, transfer beyond the allowance, optional snapshots, domain/DNS services, and any external integration costs are outside the base price. The actual AWS bill and promotional credit must be checked in the account.

Sources: [Amazon Lightsail pricing](https://aws.amazon.com/lightsail/pricing/) · [Lightsail static IP pricing](https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-static-ip-addresses-in-amazon-lightsail.html)
