+++
title = "Workshop"
weight = 5
pre = "<b>5. </b>"
+++

# Triển khai LumaLearn trên AWS

Workshop này theo bố cục của [mẫu triển khai EduFlow](https://l1nkinpark.github.io/EduFlowPlatform/5-workshop/) và trình bày **kiến trúc Lightsail thực tế của LumaLearn**. Ứng dụng sử dụng một máy Lightsail, Nginx, hai dịch vụ Spring Boot, cơ sở dữ liệu H2 trên ổ đĩa và lưu trữ tệp cục bộ. Website báo cáo được xuất bản riêng bằng GitHub Pages.

## Tóm tắt triển khai

| Hạng mục | Kết quả đã ghi nhận hoặc kiểm tra |
| --- | --- |
| Ứng dụng | [LumaLearn qua HTTPS](https://34.232.188.124/) |
| Khu vực và máy chủ | `us-east-1`; một máy Amazon Lightsail Linux, 2 vCPU, RAM 2 GB, SSD 60 GB |
| Trang web công khai | Trang chủ, danh mục khóa học, đăng nhập và giới thiệu trả HTTP `200` ngày 30/11/2026; [bằng chứng HTTP](https://namp86392-star.github.io/SE196270_workshop_NamPG/evidence/lumalearn-http-2026-11-30.json) |
| Dịch vụ ứng dụng | Nginx chuyển đến frontend `127.0.0.1:8080`; backend REST chạy ở `127.0.0.1:8888` |
| Dữ liệu | Cơ sở dữ liệu tệp H2 và tệp khóa học trên ổ đĩa máy |
| Triển khai | Maven đóng gói hai JAR; script dùng SCP/SSH cài đặt thành dịch vụ `systemd` |
| Tích hợp | Đã cấu hình OTP Gmail SMTP và VNPay sandbox; chưa xác minh giao dịch thẻ thử nghiệm hoàn chỉnh |

Bằng chứng HTTP chỉ xác minh các trang công khai. Ghi chép triển khai ứng dụng có kết quả đăng nhập theo vai trò, truy cập API nội bộ, gửi OTP, tạo URL thanh toán thử nghiệm có chữ ký và kiểm tra chữ ký IPN; các kiểm tra đó không được chạy lại trong lần kiểm tra trang công khai nêu trên.

{{< children description="true" >}}
