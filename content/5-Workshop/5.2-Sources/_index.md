+++
title = "Deployment sources and prerequisites"
weight = 2
pre = "<b>5.2. </b>"
description = "Source artifacts, environment requirements, and security boundaries."
+++

# Deployment sources and prerequisites

## Materials

- The LumaLearn project contains `BE_EduFlow` and `FE_EduFlow`, each built with its Maven wrapper.
- Its local `deploy/lightsail` directory contains `build-package.ps1`, `deploy.ps1`, `install.sh`, smoke scripts, and the architecture source. The [group summary](https://namp86392-star.github.io/SE196270_workshop_NamPG/submission/LumaLearn-group-summary.md) and [draw.io XML](https://namp86392-star.github.io/SE196270_workshop_NamPG/submission/LumaLearn-architecture.xml) are available with the report.
- The [Proposal]({{% relref "2-Proposal" %}}) explains the problem, solution, workflow, and cost. The [Worklog]({{% relref "1-Worklog" %}}) records related AWS learning activities.

The [CloudWatch lab in Week 7]({{% relref "1-Worklog/1.7-Week7" %}}), [IAM permissions boundary lab in Week 9]({{% relref "1-Worklog/1.9-Week9" %}}), and [AWS Cloud and AI Day watch party]({{% relref "4-EventParticipated/even1" %}}) provide internship learning context. Their records do not claim that LumaLearn was deployed at those events.

## Before deployment

An authorized AWS account, one Lightsail Linux instance in `us-east-1`, an attached static IP, and team-held SSH access are required. The build machine needs Java 21, the Maven wrappers, PowerShell, SSH, and SCP. The instance runs Ubuntu 24.04, Java 21, Nginx, Python, and `systemd` services. Only ports `22`, `80`, and `443` are public in the documented setup.

Application passwords, JWT signing material, Gmail SMTP credentials, and VNPay sandbox values are stored in the restricted `/etc/lumalearn.env` file on the instance. They are **not** included in this report or Git. The private SSH key remains outside version control.
