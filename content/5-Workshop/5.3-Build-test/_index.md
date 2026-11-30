+++
title = "Build and application checks"
weight = 3
pre = "<b>5.3. </b>"
description = "Backend and frontend packaging and documented smoke checks."
+++

# Build and application checks

The local `deploy/lightsail/build-package.ps1` script copies each module to an isolated build directory, packages the backend with the `lightsail` Maven profile and the frontend with its default profile, then produces `lumalearn-backend.jar` and `lumalearn-frontend.jar`. It prints SHA-256 hashes for the artifacts. The packaging commands use `-DskipTests`, so **this build step alone is not evidence of a passing unit-test suite**.

| Component | Package step | Available check |
| --- | --- | --- |
| Backend | `BE_EduFlow` → `lumalearn-backend.jar` | The deployment notes record health, catalog, demo sign-in for admin/instructor/student, and protected profile checks |
| Frontend | `FE_EduFlow` → `lumalearn-frontend.jar` | Public home, catalog, sign-in, and About pages returned HTTP `200` in the [30 November 2026 check](https://namp86392-star.github.io/SE196270_workshop_NamPG/evidence/lumalearn-http-2026-11-30.json) |

The checks are detailed in the two pages below. This application is deployed through a manual SCP/SSH script; the GitHub Actions pipeline for this **report site** publishes Hugo to GitHub Pages and does not deploy LumaLearn.

{{< children description="true" >}}
