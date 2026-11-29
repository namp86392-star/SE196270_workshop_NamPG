+++
title = "Đề xuất"
weight = 2
pre = "<b>2. </b>"
+++

# Bảo vệ dữ liệu trên Amazon S3

**Đề xuất workshop thực hành IAM và kiểm soát truy cập**

- **Sinh viên đề xuất:** Phạm Giang Nam (SE196270)
- **Chuyên ngành:** Information Assurance
- **Bối cảnh:** Workforce Bootcamp - First Cloud AI Journey, Amazon Web Services Viet Nam Company Limited
- **Thời gian thực tập:** 14/9/2026 – 14/12/2026

Đây là **kế hoạch đề xuất**, không phải báo cáo về một workshop đã diễn ra. Nội dung được xây dựng từ các chủ đề đã có trong [nhật ký thực tập]({{< relref "1-Worklog" >}}), đặc biệt là IAM, Amazon S3 và AWS CLI. Ngày tổ chức, người tham dự và kết quả thực tế sẽ được bổ sung khi có thông tin xác nhận.

## 1. Tóm tắt đề xuất

Workshop dự kiến hướng dẫn người tham gia bảo vệ một bucket Amazon S3 dùng cho dữ liệu thử nghiệm. Người tham gia sẽ kiểm tra **Block Public Access**, dùng **mã hóa mặc định SSE-S3**, thiết kế quyền IAM theo nguyên tắc **đặc quyền tối thiểu**, rồi thử các thao tác được phép và bị từ chối. Hoạt động sử dụng dữ liệu mẫu không nhạy cảm trong tài khoản học tập; thời lượng dự kiến là **90 phút**.

Mục tiêu là để người tham gia giải thích được vì sao một bucket riêng tư vẫn cần kiểm soát quyền truy cập rõ ràng, và tự kiểm tra được cấu hình của mình. Workshop không yêu cầu triển khai một ứng dụng web hoặc hệ thống sản xuất.

## 2. Vấn đề và giải pháp

### Vấn đề

Khi lưu tệp trên S3, cấu hình truy cập quá rộng hoặc không kiểm tra quyền sau khi thiết lập có thể làm dữ liệu bị truy cập ngoài ý muốn. Người mới học cũng dễ nhầm giữa quyền IAM của danh tính và các thiết lập chặn truy cập công khai ở cấp bucket.

### Giải pháp đề xuất

Một bài lab ngắn sẽ dùng **một bucket riêng tư**, **một bộ tệp mẫu** và **một danh tính kiểm thử được cấp quyền giới hạn**. Người tham gia giữ nguyên Block Public Access, kiểm tra mã hóa mặc định và cấp quyền chỉ cho thao tác cần thiết trên bucket hoặc tiền tố đã chọn. Bài lab kết thúc bằng việc thử truy cập được phép, thử truy cập không được phép và đối chiếu kết quả với chính sách IAM.

### Giá trị học tập

- Liên hệ kiến thức từ [tuần 2: IAM]({{< relref "1-Worklog/1.2-Week2" >}}), [tuần 6: S3]({{< relref "1-Worklog/1.6-Week6" >}}) và [tuần 8: AWS CLI]({{< relref "1-Worklog/1.8-Week8" >}}) trong một tình huống cụ thể.
- Có tiêu chí kiểm chứng rõ ràng: tệp mẫu được đọc bởi danh tính được cấp quyền và bị từ chối khi danh tính không có quyền phù hợp.
- Có thể lặp lại bài lab với dữ liệu mẫu mà không cần công khai bucket.

## 3. Kiến trúc giải pháp

{{< mermaid >}}
graph LR
    A["Người tham gia<br/>AWS Console hoặc AWS CLI"] --> B["Danh tính kiểm thử<br/>chính sách IAM giới hạn"]
    B --> C["Amazon S3<br/>bucket riêng tư và tệp mẫu"]
    D["S3 Block Public Access"] --> C
    E["Mã hóa mặc định SSE-S3"] --> C
{{< /mermaid >}}

| Thành phần | Vai trò trong bài lab |
| --- | --- |
| AWS Identity and Access Management (IAM) | Giới hạn thao tác của danh tính kiểm thử vào tài nguyên cần thiết. |
| Amazon S3 | Lưu tệp mẫu trong bucket không truy cập công khai. |
| S3 Block Public Access | Ngăn cấu hình cấp quyền công khai cho bucket và đối tượng. |
| SSE-S3 | Mã hóa đối tượng khi lưu trữ bằng khóa do Amazon S3 quản lý. |
| AWS Console / AWS CLI | Cấu hình và kiểm tra kết quả truy cập. |

Phạm vi thực hành chỉ gồm các thành phần trên. Không cần VPC, EC2 hay AWS KMS để đạt mục tiêu của bài lab này.

## 4. Cách triển khai workshop

**Chuẩn bị:** Có quyền sử dụng tài khoản AWS dành cho học tập, xác định Region và tên bucket riêng, chuẩn bị tệp mẫu không chứa thông tin cá nhân, kiểm tra quyền tạo bucket và quyền IAM cần cho bài lab. Người hướng dẫn chuẩn bị chính sách mẫu theo nguyên tắc đặc quyền tối thiểu; người tham gia chỉ thực hiện thao tác trong phạm vi tài khoản được cho phép.

| Phần | Thời lượng dự kiến | Nội dung |
| --- | ---: | --- |
| Giới thiệu | 10 phút | Rủi ro khi cấp quyền quá rộng và mục tiêu bảo vệ dữ liệu trên S3. |
| Cấu hình bucket | 20 phút | Tạo bucket thử nghiệm; kiểm tra Block Public Access và mã hóa mặc định SSE-S3. |
| Phân quyền IAM | 25 phút | Giới hạn quyền liệt kê bucket, tải lên hoặc đọc đối tượng theo tình huống bài lab. |
| Kiểm thử | 25 phút | Thử thao tác hợp lệ và thao tác ngoài phạm vi quyền; ghi lại kết quả. |
| Tổng kết và dọn dẹp | 10 phút | Rút ra bài học, xóa tệp và tài nguyên thử nghiệm theo quy trình của tài khoản lab. |

**Minh chứng dự kiến:** sơ đồ trên, ảnh chụp cấu hình bucket, chính sách IAM đã dùng và bảng ghi các phép thử thành công hoặc bị từ chối. Chỉ đăng ảnh chụp đã che ID tài khoản và dữ liệu không cần công khai.

## 5. Tiến độ và mốc hoàn thành

1. **Trước buổi workshop:** hoàn thiện hướng dẫn, chính sách IAM mẫu, dữ liệu thử và kiểm tra quyền trên tài khoản lab.
2. **Trong buổi workshop:** thực hiện các phần theo chương trình 90 phút và ghi nhận câu hỏi phát sinh.
3. **Sau buổi workshop:** đối chiếu các phép thử với mục tiêu, dọn dẹp tài nguyên và viết phần tổng kết thực tế ở mục [Workshop]({{< relref "5-Workshop" >}}).

Ngày tổ chức cụ thể và số người tham gia chưa được xác nhận nên không đưa vào tiến độ như một sự kiện đã xảy ra.

## 6. Ước tính chi phí

Đề xuất dùng ít tệp mẫu, thời gian thực hành ngắn và xóa tài nguyên sau buổi học. Chi phí có thể phát sinh từ **lưu trữ S3, số yêu cầu S3 và truyền dữ liệu**, phụ thuộc Region, loại tài khoản và mức sử dụng thực tế. IAM và lựa chọn mã hóa SSE-S3 trong bài lab không đòi hỏi tạo khóa AWS KMS riêng.

Chưa có số liệu đầu vào được xác nhận để đưa ra tổng tiền đáng tin cậy. Trước khi tổ chức, cần nhập Region, dung lượng tệp, số yêu cầu và thời gian lưu trữ vào [AWS Pricing Calculator](https://calculator.aws/) và kiểm tra giới hạn chi tiêu của tài khoản lab. **Không coi bài lab mặc nhiên miễn phí.**

## 7. Rủi ro và cách xử lý

| Rủi ro | Tác động | Cách giảm thiểu |
| --- | --- | --- |
| Chính sách IAM cấp quyền quá rộng | Cao | Chỉ cấp hành động và ARN cần cho bài lab; kiểm thử thao tác ngoài phạm vi. |
| Bucket hoặc đối tượng bị công khai ngoài ý muốn | Cao | Giữ Block Public Access; không thêm bucket policy công khai; kiểm tra lại trước khi tải tệp. |
| Thiếu quyền trên tài khoản học tập | Trung bình | Kiểm tra quyền trước buổi học; chuẩn bị ảnh chụp và hướng dẫn thay thế khi không thể thao tác trực tiếp. |
| Chi phí phát sinh do quên dọn dẹp | Trung bình | Giới hạn dữ liệu mẫu, kiểm tra ước tính trước buổi học, xóa tài nguyên thử nghiệm sau khi hoàn tất. |

## 8. Kết quả kỳ vọng

Sau workshop, người tham gia dự kiến có thể tạo và kiểm tra một bucket S3 riêng tư, giải thích vai trò của Block Public Access và SSE-S3, viết hoặc đọc một chính sách IAM giới hạn, và dùng kết quả thử truy cập để chứng minh quyền đã được áp dụng đúng. Sản phẩm bàn giao dự kiến là hướng dẫn thực hành, sơ đồ kiến trúc, chính sách mẫu và bảng kiểm thử đã loại bỏ thông tin nhạy cảm.

**Tài liệu AWS:** [Block Public Access](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html) · [S3 security best practices](https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-best-practices.html) · [AWS Pricing Calculator](https://calculator.aws/)
