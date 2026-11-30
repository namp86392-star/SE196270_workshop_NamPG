+++
title = "Kết quả xác minh"
weight = 5
pre = "<b>5.5. </b>"
description = "Kiểm tra HTTP hiện tại, kết quả ứng dụng đã ghi và luồng chưa xác minh."
+++

# Kết quả xác minh

## Kiểm tra HTTPS công khai ngày 30/11/2026

Trang chủ, danh mục khóa học (`/course/all`), đăng nhập (`/signin`) và giới thiệu (`/about`) đều trả HTTP `200` qua HTTPS có kiểm tra chứng chỉ. [Tệp JSON kết quả](https://namp86392-star.github.io/SE196270_workshop_NamPG/evidence/lumalearn-http-2026-11-30.json) ghi chính xác đường dẫn và mã phản hồi. Các yêu cầu này chỉ kiểm tra khả năng truy cập, chưa kiểm tra đầy đủ tương tác trên trình duyệt.

## Kiểm tra ghi trong tài liệu triển khai ứng dụng

| Phạm vi | Kết quả đã ghi | Giới hạn bằng chứng |
| --- | --- | --- |
| Health check và danh mục backend | Health check nội bộ và thống kê danh mục đạt | Chưa chạy lại trong lần cập nhật Workshop này |
| Xác thực | Đăng nhập demo admin, giảng viên, học viên và truy cập profile có bảo vệ đạt | Chỉ là tài khoản demo; không công khai thông tin đăng nhập |
| OTP email | Xác thực Gmail SMTP và gửi OTP ứng dụng đạt | Được ghi trong tài liệu triển khai, chưa kiểm tra lại ở đây |
| VNPay sandbox | URL thanh toán có chữ ký được chấp nhận; IPN từ chối chữ ký sai và xử lý thông báo lặp qua lần khởi động lại backend | Chưa xác minh thanh toán thẻ thử nghiệm hoàn chỉnh và trang trình duyệt trả về |
| Tải tệp khóa học | Thư mục upload cục bộ hoạt động | Dữ liệu nằm trên ổ đĩa của một máy |

Chưa có tệp tổng kết k6, kiểm tra chuyển đổi dự phòng tự động hoặc kết quả unit test Maven mới cho bản triển khai này. Tuyến thống kê backend công khai không được Nginx mở ra Internet; việc không thấy tuyến này trên website không đồng nghĩa health check backend thất bại.
