# LumaLearn — Group project summary / Tóm tắt dự án nhóm

Architecture file / File kiến trúc: LumaLearn-architecture.xml (editable draw.io XML).

## English

### Problem Statement

Students need one place to find courses, enrol, study lessons, and follow their progress. Instructors need to manage course content, while administrators need to oversee accounts and orders. Running these flows as separate tools makes data and access control harder to keep consistent. The group also needs an AWS deployment that can be demonstrated without the recurring cost of a load balancer and a managed database.

### Proposed Solution

LumaLearn combines a Spring Boot web frontend and a Spring Boot REST backend. The AWS design uses one Amazon Lightsail Linux instance in us-east-1 (2 vCPUs, 2 GB RAM, 60 GB SSD). Nginx terminates HTTPS and proxies the site to the frontend on local port 8080. The frontend communicates with the backend API on local port 8888. The backend stores application data in a persistent H2 file; course uploads are kept in local storage. Both Java services are managed by systemd.

An attached Lightsail static IP provides a stable public endpoint. Let's Encrypt provides TLS certificate renewal. The backend uses Gmail SMTP for signup and password-recovery OTP. Checkout uses the VNPay sandbox; VNPay IPN is routed to the backend so payment notifications can update the stored order state. Secrets are kept in a restricted environment file on the instance, not in this submission.

### End-to-end Workflow

1. A developer packages both Maven applications, producing two JAR files. The current packaging script uses `-DskipTests`; test results must be recorded separately. The script prints SHA-256 hashes of the artifacts. SCP and SSH upload the JARs; `install.sh` replaces them, restarts the systemd services, and checks their health.
2. A learner opens the site over HTTPS. Nginx forwards ordinary web requests to the frontend. The frontend calls the backend over the instance's loopback interface; the backend reads and writes the H2 database.
3. During signup or password recovery, the backend sends an OTP through Gmail SMTP. After login, learners can browse courses and track learning progress; instructors manage course material and uploads, and administrators use role-based management views.
4. At checkout, the browser follows a signed VNPay sandbox URL. VNPay sends an IPN to the backend endpoint. The backend verifies the notification and records the payment outcome in H2. The signed checkout URL and IPN handling have been checked, but a complete test-card transaction and browser return remain unverified.
5. Nginx redirects HTTP to HTTPS, the renewal timer keeps the TLS certificate current, and systemd journals provide operational logs. Uploaded files and database data remain on the instance disk.

### Additional (Optional)

- The design is a single-instance, single-AZ deployment. It has no automatic failover or automatic backup; snapshots or secure exports of the H2 file and uploads are needed before relying on persistent user data.
- Java services bind to loopback. Public exposure is limited to the web endpoint and required callback routes; SSH is used for administration. OTP routes have request-rate limits.
- The architecture XML is the original draw.io design with embedded icons for its nodes. It is the authoritative editable diagram for this summary.

### Cost

The selected Lightsail Linux plan is listed at **USD 12 per month** for 2 vCPUs, 2 GB RAM, 60 GB SSD, and the plan's included transfer allowance. The attached static IP has no separate charge while it remains attached. This design does not use a paid ALB, NAT gateway, Amazon RDS, ECS, or ECR. Taxes, transfer overage, optional snapshots, domain/DNS services, and external integration charges are outside the base instance price. The actual AWS bill and any promotional credit must be checked in the account.

Pricing references: https://aws.amazon.com/lightsail/pricing/ and https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-static-ip-addresses-in-amazon-lightsail.html

## Tiếng Việt

### Bài toán (Problem Statement)

Học viên cần một nơi để tìm khóa học, đăng ký, học bài và theo dõi tiến độ. Giảng viên cần quản lý nội dung; quản trị viên cần theo dõi tài khoản và đơn hàng. Nếu các luồng này nằm ở nhiều công cụ, dữ liệu và quyền truy cập khó đồng bộ. Nhóm cũng cần một phương án triển khai AWS có thể trình diễn mà không phải trả chi phí định kỳ cho bộ cân bằng tải và cơ sở dữ liệu quản lý.

### Giải pháp đề xuất (Proposed Solution)

LumaLearn gồm frontend web Spring Boot và backend REST Spring Boot. Thiết kế AWS dùng một máy Linux Amazon Lightsail tại us-east-1 (2 vCPU, RAM 2 GB, SSD 60 GB). Nginx xử lý HTTPS và chuyển trang web tới frontend ở cổng nội bộ 8080. Frontend gọi backend ở cổng nội bộ 8888. Backend lưu dữ liệu ứng dụng trong tệp H2 bền vững; tệp khóa học được lưu trên ổ đĩa của máy. Hai dịch vụ Java chạy dưới systemd.

Một static IP gắn với Lightsail tạo địa chỉ truy cập ổn định. Let's Encrypt tự gia hạn chứng chỉ TLS. Backend gửi OTP đăng ký và khôi phục mật khẩu bằng Gmail SMTP. Thanh toán dùng môi trường thử nghiệm VNPay; IPN của VNPay được chuyển tới backend để cập nhật trạng thái đơn hàng. Secret nằm trong tệp môi trường có quyền truy cập hạn chế trên máy, không đưa vào bản nộp.

### Luồng đầu cuối (End-to-end Workflow)

1. Lập trình viên đóng gói hai ứng dụng bằng Maven, tạo hai tệp JAR. Script đóng gói hiện dùng `-DskipTests`; kết quả kiểm thử cần được ghi nhận riêng. Script in mã băm SHA-256 của các artifact. SCP và SSH chuyển JAR lên máy; `install.sh` thay JAR, khởi động lại các dịch vụ systemd và kiểm tra sức khỏe.
2. Học viên truy cập web qua HTTPS. Nginx chuyển yêu cầu web thường tới frontend. Frontend gọi backend qua loopback; backend đọc và ghi cơ sở dữ liệu H2.
3. Khi đăng ký hoặc khôi phục mật khẩu, backend gửi OTP qua Gmail SMTP. Sau đăng nhập, học viên xem khóa học và tiến độ; giảng viên quản lý nội dung và tệp tải lên; quản trị viên sử dụng giao diện quản lý theo vai trò.
4. Khi thanh toán, trình duyệt đi tới URL VNPay sandbox đã ký. VNPay gửi IPN tới backend; backend xác minh và ghi kết quả vào H2. URL thanh toán đã ký và xử lý IPN đã được kiểm tra, nhưng giao dịch thẻ thử nghiệm hoàn chỉnh cùng luồng trả về trình duyệt chưa được xác minh.
5. Nginx chuyển HTTP sang HTTPS; timer gia hạn chứng chỉ TLS; nhật ký systemd hỗ trợ vận hành. Tệp tải lên và cơ sở dữ liệu nằm trên ổ đĩa của máy.

### Thông tin bổ sung (Additional)

- Thiết kế chỉ có một máy và một Availability Zone, chưa có chuyển đổi dự phòng hoặc sao lưu tự động. Cần snapshot hoặc xuất tệp H2 và uploads tới nơi lưu trữ an toàn trước khi phụ thuộc vào dữ liệu người dùng.
- Các dịch vụ Java chỉ lắng nghe trên loopback. Chỉ web và các endpoint callback cần thiết được đưa ra ngoài; SSH phục vụ quản trị. Các tuyến OTP có giới hạn tần suất yêu cầu.
- File XML là sơ đồ draw.io gốc, có icon nhúng ở các nút và có thể chỉnh sửa. Đây là sơ đồ kiến trúc đi kèm bản tóm tắt.

### Chi phí (Cost)

Gói Lightsail Linux được chọn niêm yết **12 USD/tháng** cho 2 vCPU, RAM 2 GB, SSD 60 GB và lưu lượng nằm trong hạn mức của gói. Static IP gắn với máy không có phí riêng trong thời gian còn gắn. Thiết kế này không dùng ALB, NAT gateway, Amazon RDS, ECS hoặc ECR trả phí. Thuế, lưu lượng vượt hạn mức, snapshot tùy chọn, tên miền/DNS và phí của tích hợp bên ngoài không nằm trong giá máy cơ bản. Cần xem hóa đơn AWS thực tế và tín dụng khuyến mãi trong tài khoản.

Nguồn giá: https://aws.amazon.com/lightsail/pricing/ và https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-static-ip-addresses-in-amazon-lightsail.html
