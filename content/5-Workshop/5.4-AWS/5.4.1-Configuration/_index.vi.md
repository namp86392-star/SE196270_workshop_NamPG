+++
title = "Cấu hình triển khai"
weight = 1
pre = "<b>5.4.1. </b>"
description = "Dịch vụ, cổng mạng, vị trí dữ liệu và thông tin bí mật."
+++

# Cấu hình triển khai

| Thành phần | Cấu hình trong tài liệu triển khai |
| --- | --- |
| Lightsail | Ubuntu 24.04; một máy 2 vCPU, RAM 2 GB, SSD 60 GB; static IPv4 đã gắn |
| Mạng | Công khai `22`, `80`, `443`; Java chỉ lắng nghe loopback `8080` và `8888` |
| Web | Nginx chuyển HTTP sang HTTPS, proxy trang tới frontend và chỉ chuyển các tuyến OTP/khôi phục/IPN cần công khai tới backend |
| Quản lý tiến trình | `lumalearn-frontend.service`, `lumalearn-backend.service` và timer gia hạn chứng chỉ |
| Dữ liệu lưu lại | H2 trong `/opt/lumalearn/backend/data/`; tệp tải lên trong `/opt/lumalearn/frontend/uploads/` |
| Giá trị runtime | `/etc/lumalearn.env` có giới hạn quyền, được các dịch vụ dùng khi cần |

Script cài đặt tạo hoặc cập nhật định nghĩa dịch vụ, định tuyến Nginx và cấu hình gia hạn chứng chỉ. Thông tin Gmail SMTP và VNPay sandbox được cung cấp qua môi trường runtime được bảo vệ. Báo cáo không chứa giá trị bí mật. Thiết kế hiện tại chưa có sao lưu tự động hoặc máy thứ hai.
