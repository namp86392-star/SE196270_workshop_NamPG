+++
title = "Nguồn triển khai và điều kiện cần"
weight = 2
pre = "<b>5.2. </b>"
description = "Mã nguồn, công cụ, cấu hình và giới hạn bảo mật."
+++

# Nguồn triển khai và điều kiện cần

## Tài liệu và công cụ

- Dự án LumaLearn gồm `BE_EduFlow` và `FE_EduFlow`; mỗi phần được build bằng Maven wrapper tương ứng.
- Thư mục `deploy/lightsail` của dự án chứa `build-package.ps1`, `deploy.ps1`, `install.sh`, các script smoke test và nguồn sơ đồ. [Bản tóm tắt nhóm](https://namp86392-star.github.io/SE196270_workshop_NamPG/submission/LumaLearn-group-summary.md) và [XML draw.io](https://namp86392-star.github.io/SE196270_workshop_NamPG/submission/LumaLearn-architecture.xml) đi kèm website báo cáo.
- [Proposal]({{% relref "2-Proposal" %}}) trình bày bài toán, giải pháp, luồng xử lý và chi phí. [Worklog]({{% relref "1-Worklog" %}}) ghi lại các hoạt động học AWS liên quan.

[Bài lab CloudWatch tuần 7]({{% relref "1-Worklog/1.7-Week7" %}}), [bài lab IAM Permission Boundary tuần 9]({{% relref "1-Worklog/1.9-Week9" %}}) và [buổi xem chung AWS Cloud and AI Day]({{% relref "4-EventParticipated/even1" %}}) là bối cảnh học tập trong kỳ thực tập. Các ghi chép này không nêu rằng LumaLearn được triển khai tại những sự kiện đó.

## Trước khi triển khai

Cần có tài khoản AWS được cấp quyền, một máy Lightsail Linux tại `us-east-1`, static IP đã gắn và quyền SSH do nhóm quản lý. Máy build cần Java 21, Maven wrapper, PowerShell, SSH và SCP. Máy chủ chạy Ubuntu 24.04, Java 21, Nginx, Python và các dịch vụ `systemd`. Theo cấu hình đã ghi, chỉ các cổng `22`, `80`, `443` được mở công khai.

Mật khẩu ứng dụng, khóa ký JWT, thông tin Gmail SMTP và giá trị VNPay sandbox được giữ trong tệp hạn chế quyền `/etc/lumalearn.env` trên máy chủ. Những giá trị này **không** được đưa vào báo cáo hoặc Git. Khóa SSH riêng cũng nằm ngoài hệ thống quản lý phiên bản.
