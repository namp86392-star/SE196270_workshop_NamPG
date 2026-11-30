+++
title = "Workshop"
weight = 5
pre = "<b>5. </b>"
+++

# AWS Cloud Security: Ghi chép thực hành cho Workshop

Trang này tổng hợp các nội dung AWS đã thực hành trong [Nhật ký thực tập]({{% relref "1-Worklog" %}}). Đây là phần tóm tắt học tập và bài lab cho mục Workshop; các ghi chép gốc chưa nêu ngày tổ chức, đơn vị tổ chức, người tham dự hoặc kết quả thuyết trình của một buổi workshop riêng.

## Mục tiêu học tập

- Hiểu cách AWS kiểm soát danh tính, truy cập mạng, tài nguyên máy chủ, dữ liệu và khóa mã hóa.
- Thực hành những bài lab được ghi trong nhật ký hằng tuần và giải thích mục đích bảo mật của từng dịch vụ.
- Liên hệ việc giám sát và kiểm soát lưu lượng web với an toàn của ứng dụng trên cloud.

## Lộ trình thực hành

| Nhật ký | Chủ đề và hoạt động đã ghi nhận |
| --- | --- |
| [Tuần 2]({{% relref "1-Worklog/1.2-Week2" %}}) | IAM User, Role, Policy và quản lý quyền truy cập |
| [Tuần 3]({{% relref "1-Worklog/1.3-Week3" %}}) | Cấu trúc VPC và bảo mật mạng |
| [Tuần 4]({{% relref "1-Worklog/1.4-Week4" %}}) | Amazon EC2 và bảo mật máy chủ |
| [Tuần 6]({{% relref "1-Worklog/1.6-Week6" %}}) | Amazon S3 và bảo mật dữ liệu |
| [Tuần 7]({{% relref "1-Worklog/1.7-Week7" %}}) | CloudWatch Metrics, Logs và Alarms |
| [Tuần 8]({{% relref "1-Worklog/1.8-Week8" %}}) | AWS CLI và quản lý tài nguyên |
| [Tuần 9]({{% relref "1-Worklog/1.9-Week9" %}}) | IAM Permission Boundary và quyền truy cập hiệu lực |
| [Tuần 10]({{% relref "1-Worklog/1.10-Week10" %}}) | AWS WAF, Web ACL và cơ chế xử lý Rule |
| [Tuần 11]({{% relref "1-Worklog/1.11-Week11" %}}) | AWS KMS và quản lý khóa mã hóa |

## Bài thực hành tiêu biểu: IAM Permission Boundary

[Nhật ký tuần 9]({{% relref "1-Worklog/1.9-Week9" %}}) ghi lại bài thực hành giới hạn quyền tối đa của IAM User hoặc Role. Các bước gồm tìm hiểu Identity-based Policy và Permission Boundary, thiết lập Boundary theo [bài lab First Cloud Journey](https://000030.awsfcaj.com/), quan sát thay đổi quyền truy cập và so sánh quyền hiệu lực với quyền do Policy cấp. Kết quả đã ghi là hiểu rằng quyền truy cập hiệu lực phải được cả Policy cấp quyền và Boundary cho phép. Bài thực hành minh họa nguyên tắc cấp quyền tối thiểu.

## Sự kiện học tập liên quan

[Buổi xem chung AWS Cloud and AI Day Hanoi tại TP. Hồ Chí Minh]({{% relref "4-EventParticipated/even1" %}}) và [Cloud Mastery]({{% relref "4-EventParticipated/even3" %}}) được ghi riêng trong mục Event, kèm thông tin và ảnh hiện có. Các sự kiện này là hoạt động học tập liên quan; nhật ký không ghi rằng chuỗi bài lab trên đã được trình bày tại các sự kiện đó.

## Tài liệu và kết quả

Các trang Worklog liên kết ở trên là nguồn chính cho hoạt động và kết quả; mỗi trang dẫn tới tài liệu lab First Cloud Journey tương ứng. Nội dung hiện có chưa bao gồm slide workshop riêng, danh sách người tham dự hoặc video trình diễn.
