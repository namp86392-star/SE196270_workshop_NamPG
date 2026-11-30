+++
title = "Kiểm tra frontend"
weight = 2
pre = "<b>5.3.2. </b>"
description = "Các trang Spring Boot và bằng chứng HTTPS công khai."
+++

# Kiểm tra frontend

Frontend được đóng gói thành `lumalearn-frontend.jar` và chạy bằng dịch vụ `lumalearn-frontend.service` ở `127.0.0.1:8080`. Nginx phục vụ website qua static IP của Lightsail với HTTPS.

Ngày 30/11/2026, các yêu cầu HTTPS có kiểm tra chứng chỉ trả HTTP `200` cho [trang chủ](https://34.232.188.124/), [danh mục khóa học](https://34.232.188.124/course/all), [trang đăng nhập](https://34.232.188.124/signin) và [trang giới thiệu](https://34.232.188.124/about). [Tệp kết quả kiểm tra HTTP](https://namp86392-star.github.io/SE196270_workshop_NamPG/evidence/lumalearn-http-2026-11-30.json) lưu đường dẫn cùng mã phản hồi. Ảnh dưới đây nằm trong ghi chép triển khai dự án; chưa có ngày chụp được xác nhận.

![Trang chủ LumaLearn tông navy và tím, có thẻ khóa học và không có người](/SE196270_workshop_NamPG/images/lumalearn-live.png)

HTTP `200` xác minh các trang này có phản hồi. Kết quả đó chưa chứng minh mọi tương tác, luồng người dùng đã đăng nhập hoặc thanh toán hoàn chỉnh.
