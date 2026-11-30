+++
title = "Build và kiểm tra ứng dụng"
weight = 3
pre = "<b>5.3. </b>"
description = "Đóng gói backend/frontend và các bước smoke test đã ghi."
+++

# Build và kiểm tra ứng dụng

Script `deploy/lightsail/build-package.ps1` trong dự án sao chép từng module sang thư mục build riêng, đóng gói backend với Maven profile `lightsail` và frontend với profile mặc định, rồi tạo `lumalearn-backend.jar` và `lumalearn-frontend.jar`. Script in mã băm SHA-256 của các artifact. Lệnh đóng gói có `-DskipTests`, vì vậy **riêng bước build này không chứng minh bộ unit test đã chạy thành công**.

| Thành phần | Bước đóng gói | Kiểm tra hiện có |
| --- | --- | --- |
| Backend | `BE_EduFlow` → `lumalearn-backend.jar` | Ghi chép triển khai có kết quả health check, danh mục, đăng nhập demo của admin/giảng viên/học viên và truy cập profile có bảo vệ |
| Frontend | `FE_EduFlow` → `lumalearn-frontend.jar` | Trang chủ, danh mục, đăng nhập và giới thiệu trả HTTP `200` trong [lần kiểm tra 30/11/2026](https://namp86392-star.github.io/SE196270_workshop_NamPG/evidence/lumalearn-http-2026-11-30.json) |

Hai trang bên dưới trình bày rõ từng phần. Ứng dụng được triển khai bằng script SCP/SSH; pipeline GitHub Actions của **website báo cáo** chỉ xuất bản Hugo lên GitHub Pages và không triển khai LumaLearn.

{{< children description="true" >}}
