+++
title = "Vận hành và dọn dẹp"
weight = 6
pre = "<b>5.6. </b>"
description = "Kiểm tra dịch vụ, giới hạn khôi phục, chi phí và dọn tài nguyên."
+++

# Vận hành và dọn dẹp

## Trạng thái dịch vụ và log

Ghi chép triển khai dùng `systemctl is-active` để kiểm tra hai dịch vụ LumaLearn, Nginx và timer gia hạn chứng chỉ. Khi xử lý sự cố, nhóm xem `journalctl` của các dịch vụ ứng dụng và chạy lại script smoke test nội bộ trên máy. Nginx chỉ nên mở các tuyến công khai đã ghi; các cổng Java tiếp tục ở loopback. Khi cập nhật ứng dụng, thực hiện lại chuỗi build → cài đặt qua SCP/SSH → health check trong mục [Triển khai]({{% relref "5-Workshop/5.4-AWS" %}}).

## Dữ liệu và khôi phục

Dữ liệu H2 nằm trong `/opt/lumalearn/backend/data/`, còn tệp tải lên ở `/opt/lumalearn/frontend/uploads/`. Bản triển khai được ghi **chưa có sao lưu tự động**, và một máy không có chuyển đổi dự phòng. Trước khi dùng dữ liệu người dùng lâu dài, cần lập lịch snapshot Lightsail hoặc xuất an toàn cả hai thư mục và kiểm tra quy trình khôi phục.

## Chi phí và dọn tài nguyên

Thiết kế một máy tránh phát sinh thêm tài nguyên ALB, ECS, RDS, NAT gateway và ECR. Theo dõi [bảng giá Lightsail hiện hành](https://aws.amazon.com/lightsail/pricing/) cùng AWS Billing để biết phí máy, lưu lượng vượt hạn mức và snapshot tùy chọn. Chỉ dừng máy không chấm dứt phí máy. Sau bài lab tạm thời, xóa dữ liệu thử; nếu không còn dùng dự án, chủ tài khoản AWS xóa máy và giải phóng static IP.

Website báo cáo chạy trên GitHub Pages, tách khỏi ứng dụng Lightsail. Xóa máy sẽ làm ứng dụng ngừng hoạt động nhưng báo cáo vẫn truy cập được.
