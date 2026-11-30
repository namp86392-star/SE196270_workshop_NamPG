+++
title = "Triển khai LumaLearn trên AWS"
weight = 4
pre = "<b>5.4. </b>"
description = "Cấu hình Lightsail, chuyển JAR, cài đặt và quy trình phát hành."
+++

# Triển khai LumaLearn trên AWS

Ứng dụng đang chạy trên một máy Amazon Lightsail ở `us-east-1`. Dự án dùng **artifact JAR và script SCP/SSH để phát hành thủ công**. Bản triển khai này không dùng ECR, ECS, ALB, RDS hoặc Terraform như dự án mẫu.

Quy trình hiện có: build hai module Spring Boot → kiểm tra mã băm artifact → chuyển JAR và script cài đặt bằng SCP → chạy script qua SSH → khởi động lại dịch vụ `systemd` → kiểm tra health endpoint nội bộ → phục vụ HTTPS qua Nginx. Bốn trang dưới đây ghi lại từng giai đoạn.

{{< children description="true" >}}
