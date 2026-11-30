+++
title = "Kiểm tra backend"
weight = 1
pre = "<b>5.3.1. </b>"
description = "Đóng gói Spring Boot API, kiểm tra nội bộ và giới hạn kết quả."
+++

# Kiểm tra backend

Backend được đóng gói với Maven profile `lightsail` và chạy dưới dịch vụ `lumalearn-backend.service`. Ứng dụng lắng nghe tại `127.0.0.1:8888`, dùng cơ sở dữ liệu tệp H2 và có endpoint nội bộ `/actuator/health`. Các REST API thông thường vẫn riêng tư phía sau Nginx.

Ghi chép triển khai nêu kết quả script smoke test nội bộ: kiểm tra thống kê danh mục, đăng nhập ba vai trò demo và gọi `/api/account/me` với token. Tài liệu cũng ghi nhận xác thực Gmail SMTP và gửi OTP ứng dụng thành công. Với VNPay sandbox, các bước đã ghi gồm tạo URL thanh toán có chữ ký, từ chối chữ ký IPN sai và xử lý thông báo lặp sau khi backend khởi động lại.

Đây là **kết quả được ghi trong tài liệu triển khai**, không phải bộ test backend vừa chạy lại. Giao dịch thẻ thử nghiệm hoàn chỉnh và callback trả về trình duyệt vẫn chưa được xác minh. Trang này không công khai mật khẩu hay OTP.
