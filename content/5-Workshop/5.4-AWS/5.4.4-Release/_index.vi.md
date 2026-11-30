+++
title = "Quy trình phát hành và CI của báo cáo"
weight = 4
pre = "<b>5.4.4. </b>"
description = "Phát hành ứng dụng thủ công và workflow Hugo Pages riêng."
+++

# Quy trình phát hành và CI của báo cáo

Sau khi build hai JAR, lệnh triển khai theo tài liệu được chạy từ thư mục gốc dự án LumaLearn:

```powershell
.\deploy\lightsail\deploy.ps1 -PublicIp <LIGHTSAIL_STATIC_IP> -SshKey <LOCAL_PRIVATE_KEY_PATH>
```

Các giá trị trong dấu ngoặc nhọn là cấu hình do nhóm giữ. Script dùng SCP tải JAR và `install.sh` lên máy, rồi chạy script cài đặt qua SSH. Trình cài đặt khởi động lại dịch vụ và đợi health check nội bộ. Có thể xem log triển khai và journal của `systemd` khi kiểm tra thất bại. Chưa có mã hoặc thời lượng một lần chạy triển khai ứng dụng được công bố, nên trang này không gán số liệu đó.

[Repository báo cáo Hugo](https://github.com/namp86392-star/SE196270_workshop_NamPG) dùng [GitHub Actions](https://github.com/namp86392-star/SE196270_workshop_NamPG/actions) để build và xuất bản **website tài liệu này** lên GitHub Pages. Workflow đó không build hay triển khai ứng dụng LumaLearn.
