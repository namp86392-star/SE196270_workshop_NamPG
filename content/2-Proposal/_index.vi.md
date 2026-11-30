+++
title = "Đề xuất"
weight = 2
pre = "<b>2. </b>"
+++

# LumaLearn trên AWS

**Đề xuất dự án nhóm — nền tảng học trực tuyến**

Bản đề xuất này dùng **sơ đồ kiến trúc AWS của LumaLearn đã vẽ trước đó**. Kiến trúc và hai file nộp nhóm bên dưới mô tả phương án Lightsail có trong tài liệu triển khai của dự án. Thiết kế dùng một máy để giữ chi phí hạ tầng định kỳ ở mức dễ dự tính.

## 1. Bài toán (Problem Statement)

Học viên cần một quy trình thống nhất từ tìm khóa học, mua khóa học đến học bài và theo dõi tiến độ. Giảng viên cần tạo, cập nhật nội dung; quản trị viên cần vận hành nền tảng. Nếu các công việc này nằm ở nhiều công cụ, dữ liệu khóa học, đơn hàng và quyền theo vai trò sẽ khó quản lý nhất quán. Nhóm cũng cần môi trường AWS đủ để trình diễn sản phẩm với chi phí hàng tháng được kiểm soát.

## 2. Giải pháp đề xuất (Proposed Solution)

LumaLearn gồm **frontend web Spring Boot** và **backend REST Spring Boot**. Phương án AWS dùng đúng sơ đồ hiện có: một máy **Amazon Lightsail Linux** tại us-east-1 với **2 vCPU, RAM 2 GB và SSD 60 GB**. Nginx xử lý HTTPS và chuyển yêu cầu web thông thường đến frontend ở cổng nội bộ 8080. Frontend gọi backend ở cổng nội bộ 8888. Backend lưu dữ liệu trong **tệp H2** trên máy; tệp khóa học tải lên dùng ổ đĩa cục bộ. systemd vận hành và tự khởi động lại hai ứng dụng Java.

Static IP gắn với máy tạo địa chỉ truy cập ổn định. Let's Encrypt tự gia hạn chứng chỉ TLS. Backend gửi OTP đăng ký và khôi phục mật khẩu qua Gmail SMTP. Luồng mua khóa học dùng **VNPay sandbox**, với IPN gửi về backend để cập nhật trạng thái thanh toán. Thiết kế này không phụ thuộc vào ALB, RDS, ECS, ECR hoặc NAT gateway.

### Sơ đồ hệ thống trên AWS

Đây là sơ đồ draw.io đã tạo trước đó. Icon của các nút được nhúng trong XML, nên có thể mở và chỉnh sửa bằng diagrams.net. Bản tóm tắt Markdown và sơ đồ XML là **hai file nộp nhóm**.

{{< lumalearn-architecture >}}

## 3. Luồng đầu cuối (End-to-end Workflow)

1. **Build và triển khai:** Mã nguồn được build và kiểm thử bằng Maven. Hai JAR frontend/backend được chuyển lên máy qua SCP/SSH. Script cài đặt thay JAR, khởi động lại dịch vụ systemd và kiểm tra sức khỏe.
2. **Web và dữ liệu:** Học viên truy cập qua HTTPS. Nginx chuyển web tới frontend, frontend gọi backend qua loopback. Backend đọc/ghi cơ sở dữ liệu H2; tệp khóa học tải lên nằm trên ổ đĩa của máy.
3. **Tài khoản và học tập:** Đăng ký hoặc khôi phục mật khẩu yêu cầu OTP gửi qua Gmail SMTP. Sau khi xác thực, học viên xem khóa học và tiến độ, giảng viên quản lý nội dung, quản trị viên dùng các màn hình theo vai trò.
4. **Thanh toán thử nghiệm:** Trình duyệt đi tới URL VNPay sandbox đã ký. VNPay gửi IPN về backend; backend xác minh và ghi kết quả vào H2. Tài liệu triển khai đã kiểm tra URL ký và xử lý IPN; giao dịch thẻ thử nghiệm hoàn chỉnh và luồng trả về trình duyệt vẫn chưa được xác minh.
5. **Vận hành:** Nginx chuyển HTTP sang HTTPS. Timer gia hạn chứng chỉ TLS; nhật ký systemd hỗ trợ chẩn đoán và khởi động lại dịch vụ.

## 4. Thông tin bổ sung (Additional)

- **Bảo mật:** Hai dịch vụ Java chỉ lắng nghe trên loopback; Nginx chỉ đưa web và các tuyến callback cần thiết ra ngoài. Secret nằm trong tệp môi trường được giới hạn quyền trên máy, không có trong file nộp. Các tuyến OTP có giới hạn tần suất yêu cầu.
- **Khả dụng:** Thiết kế chỉ có một máy và một Availability Zone, chưa có chuyển đổi dự phòng. H2 và uploads nằm trên ổ đĩa máy; tài liệu triển khai hiện chưa có sao lưu tự động. Cần snapshot hoặc xuất dữ liệu an toàn trước khi phụ thuộc vào dữ liệu người dùng dài hạn.
- **Phạm vi minh chứng:** XML thể hiện bố cục Lightsail đã triển khai. Tích hợp VNPay là môi trường thử nghiệm và không được mô tả là giao dịch tiền thật.

## 5. Chi phí (Cost)

Gói **Lightsail Linux 2 GB được niêm yết 12 USD/tháng** cho 2 vCPU và SSD 60 GB, kèm hạn mức lưu lượng của gói. Static IP không có phí riêng khi còn gắn vào máy Lightsail. Thuế, lưu lượng vượt hạn mức, snapshot tùy chọn, tên miền/DNS và phí tích hợp bên ngoài không nằm trong giá máy cơ bản. Cần đối chiếu hóa đơn AWS thực tế và tín dụng khuyến mãi trong tài khoản.

Nguồn: [Giá Amazon Lightsail](https://aws.amazon.com/lightsail/pricing/) · [Chi phí static IP của Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-static-ip-addresses-in-amazon-lightsail.html)
