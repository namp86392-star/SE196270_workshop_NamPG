+++
title = "Máy Lightsail và HTTPS"
weight = 3
pre = "<b>5.4.3. </b>"
description = "Dịch vụ systemd, định tuyến Nginx, chứng chỉ và health check."
+++

# Máy Lightsail và HTTPS

Script `install.sh` tạo các thư mục ứng dụng và tài khoản dịch vụ không có đặc quyền cao, thay các tệp JAR theo cách nguyên tử, rồi khai báo và khởi động hai dịch vụ `systemd`. Script kiểm tra `127.0.0.1:8888/actuator/health` và frontend tại `127.0.0.1:8080/` trước khi coi bản phát hành đã khỏe.

Nginx lắng nghe HTTP/HTTPS công khai, chuyển HTTP sang HTTPS và chuyển các trang thông thường tới frontend. Các tuyến đăng ký, khôi phục mật khẩu và VNPay IPN là những ngoại lệ backend cần công khai. REST API khác chỉ ở loopback. Chứng chỉ IP Let's Encrypt được gia hạn bằng timer `systemd` hằng ngày, sau đó Nginx được tải lại.

Đây là kiến trúc một máy. Cơ sở dữ liệu H2 và tệp khóa học nằm trên ổ đĩa máy; mất máy khi chưa có snapshot hoặc bản xuất dữ liệu có thể làm mất dữ liệu này.
