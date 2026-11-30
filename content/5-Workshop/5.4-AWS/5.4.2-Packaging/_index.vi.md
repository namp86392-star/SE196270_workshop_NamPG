+++
title = "Build và chuyển artifact JAR"
weight = 2
pre = "<b>5.4.2. </b>"
description = "Đóng gói Maven, mã băm SHA-256 và tải lên bằng SCP."
+++

# Build và chuyển artifact JAR

Theo quy trình PowerShell đã ghi, từ thư mục gốc dự án LumaLearn trên máy có Java 21:

```powershell
.\deploy\lightsail\build-package.ps1
```

Script build bản sao tách biệt của `BE_EduFlow` và `FE_EduFlow`. Backend dùng `-Plightsail -DskipTests`, frontend dùng `-DskipTests`. Kết quả gồm `lumalearn-backend.jar`, `lumalearn-frontend.jar` và bản sao script cài đặt trong `deploy/lightsail/package/`; sau đó script in mã băm SHA-256. Cần chạy lệnh kiểm thử riêng vì bước đóng gói này bỏ qua unit test.

Script phát hành kiểm tra sự tồn tại của ba tệp và dùng SCP chuyển chúng vào thư mục tạm trên máy chủ. Khóa SSH riêng phải ở thư mục `private` bị loại khỏi Git và không được xuất bản cùng Workshop. Trang kế tiếp mô tả phần cài đặt trên máy chủ.
