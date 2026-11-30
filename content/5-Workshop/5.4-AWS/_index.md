+++
title = "Deploy LumaLearn on AWS"
weight = 4
pre = "<b>5.4. </b>"
description = "Lightsail configuration, JAR transfer, installation, and release path."
+++

# Deploy LumaLearn on AWS

The deployed application runs on one Amazon Lightsail instance in `us-east-1`. The project uses **JAR artifacts and a manual SCP/SSH release script**. It does not use the example project's ECR, ECS, ALB, RDS, or Terraform stack.

The local release path is: build both Spring Boot modules → verify artifact hashes → upload the JARs and installer over SCP → execute the installer by SSH → restart `systemd` services → check local health endpoints → serve HTTPS through Nginx. The four pages below document each stage.

{{< children description="true" >}}
