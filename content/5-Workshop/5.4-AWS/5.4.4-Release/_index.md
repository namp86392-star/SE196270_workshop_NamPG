+++
title = "Release process and report CI"
weight = 4
pre = "<b>5.4.4. </b>"
description = "The manual application release and the separate Hugo Pages workflow."
+++

# Release process and report CI

After building the two JARs, the documented deployment command is run from the LumaLearn project root:

```powershell
.\deploy\lightsail\deploy.ps1 -PublicIp <LIGHTSAIL_STATIC_IP> -SshKey <LOCAL_PRIVATE_KEY_PATH>
```

The placeholders stand for team-held configuration. The script uploads the JARs and `install.sh` with SCP, then runs the installer over SSH. The installer restarts the services and waits for local health checks. Release logs and the `systemd` journal can be consulted if a check fails. No application deployment run number or duration has been published, so this page does not present one.

The separate [Hugo report repository](https://github.com/namp86392-star/SE196270_workshop_NamPG) uses [GitHub Actions](https://github.com/namp86392-star/SE196270_workshop_NamPG/actions) to build and publish **this documentation site** to GitHub Pages. That workflow does not build or deploy the LumaLearn application.
