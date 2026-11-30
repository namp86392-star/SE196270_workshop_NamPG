+++
title = "Kiến trúc triển khai"
weight = 1
pre = "<b>5.1. </b>"
description = "Kiến trúc Lightsail thực tế và sơ đồ draw.io có thể chỉnh sửa."
+++

# Kiến trúc triển khai

## Thiết kế hệ thống

Trình duyệt truy cập static IP của Lightsail qua HTTPS. Nginx xử lý TLS và chuyển yêu cầu web đến frontend Spring Boot ở cổng nội bộ `8080`. Frontend gọi dịch vụ backend REST riêng tư ở cổng nội bộ `8888`. Nginx chỉ công khai các API backend cần cho đăng ký/khôi phục mật khẩu và callback VNPay IPN. Backend lưu dữ liệu ứng dụng trong tệp H2 trên ổ đĩa; tệp tải lên cũng nằm trên máy. Gmail SMTP và VNPay sandbox là các dịch vụ tích hợp bên ngoài.

{{< lumalearn-architecture >}}

Đây là **sơ đồ draw.io có thể chỉnh sửa** đã dùng trong [Proposal]({{% relref "2-Proposal" %}}). Sơ đồ thể hiện bản triển khai một máy thực tế, không mô tả ECS, ECR, RDS hay ALB.

## Phạm vi và tính sẵn sàng

Một máy trong một Availability Zone giúp giảm chi phí nhưng chưa có chuyển đổi dự phòng tự động. Cơ sở dữ liệu và tệp tải lên cần kế hoạch sao lưu trước khi lưu dữ liệu người dùng lâu dài. Xem [Vận hành và dọn dẹp]({{% relref "5-Workshop/5.6-Operations" %}}) để biết giới hạn hiện tại.
