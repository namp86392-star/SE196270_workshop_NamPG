+++
title = "Build and transfer JAR artifacts"
weight = 2
pre = "<b>5.4.2. </b>"
description = "Maven packaging, SHA-256 hashes, and SCP upload."
+++

# Build and transfer JAR artifacts

The documented PowerShell release starts at the LumaLearn project root with Java 21 installed:

```powershell
.\deploy\lightsail\build-package.ps1
```

The script builds isolated copies of `BE_EduFlow` and `FE_EduFlow`. Backend packaging uses `-Plightsail -DskipTests`; frontend packaging uses `-DskipTests`. It writes `lumalearn-backend.jar`, `lumalearn-frontend.jar`, and an installer copy to `deploy/lightsail/package/`, then prints SHA-256 hashes. Unit tests need a separate test command because this packaging script skips them.

The release script checks for those three files and uses SCP to upload them to the instance's temporary directory. The SSH private key must stay in the ignored local `private` directory and must not be published with the workshop. The next page describes what the installer configures on the instance.
