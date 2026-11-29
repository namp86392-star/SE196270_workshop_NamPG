---
title: "Blog 3"
date: 2026-11-29
weight: 1
chapter: false
pre: "<b>3.1. </b>"
---
# Amazon GuardDuty – Làm thế nào để phát hiện những mối đe dọa bảo mật trên AWS?

## 1. Khi hệ thống hoạt động bình thường chưa chắc đã an toàn

Khi triển khai một hệ thống trên AWS, chúng ta thường quan tâm đến việc cấu hình quyền truy cập, bảo vệ dữ liệu và kiểm soát lưu lượng mạng. Tuy nhiên, có một vấn đề cũng quan trọng không kém: làm thế nào để nhận biết khi hệ thống xuất hiện những hoạt động bất thường?

Hãy thử tưởng tượng một máy chủ EC2 đang hoạt động ổn định. Một ngày, máy chủ bắt đầu kết nối đến một địa chỉ IP đáng ngờ, hoặc một tài khoản AWS thực hiện những thao tác không giống với hoạt động thông thường trước đó. Những dấu hiệu này có thể liên quan đến một sự cố bảo mật, nhưng nếu chỉ dựa vào việc kiểm tra thủ công, người quản trị rất khó phát hiện tất cả các hoạt động bất thường.

Đây là một trong những vấn đề mà Amazon GuardDuty hướng đến giải quyết. Dịch vụ này giúp giám sát môi trường AWS, phân tích các hoạt động và đưa ra cảnh báo khi phát hiện dấu hiệu có khả năng liên quan đến mối đe dọa bảo mật.

## 2. Amazon GuardDuty là gì?

Amazon GuardDuty là dịch vụ phát hiện mối đe dọa bảo mật được AWS quản lý hoàn toàn. Thay vì yêu cầu người dùng tự xây dựng hệ thống thu thập và phân tích nhật ký, GuardDuty có thể sử dụng các nguồn dữ liệu hoạt động có sẵn trong AWS để tìm kiếm những dấu hiệu đáng ngờ.

Điểm đáng chú ý là GuardDuty không chỉ dựa vào một danh sách các hành vi nguy hiểm đã biết. Dịch vụ còn kết hợp thông tin tình báo về mối đe dọa (Threat Intelligence), học máy (Machine Learning) và khả năng phát hiện bất thường để phân tích hoạt động trong tài khoản AWS.

Ví dụ, nếu một tài nguyên có dấu hiệu giao tiếp với địa chỉ IP độc hại hoặc một tài khoản xuất hiện hành vi truy cập bất thường, GuardDuty có thể nhận diện và tạo cảnh báo để người quản trị kiểm tra.

Như vậy, có thể hiểu đơn giản GuardDuty đóng vai trò như một lớp giám sát bảo mật, giúp người quản trị có thêm thông tin để nhận biết những rủi ro có thể đang xảy ra trong hệ thống.

## 3. GuardDuty theo dõi những gì?

Để phát hiện được các mối đe dọa, GuardDuty cần phân tích những dữ liệu phản ánh hoạt động của hệ thống. Ở cấp độ cơ bản, dịch vụ sử dụng ba nguồn dữ liệu chính:

- **AWS CloudTrail Management Events:** Ghi nhận các hoạt động quản lý và thao tác API trong tài khoản AWS. Chẳng hạn, việc tạo tài nguyên, thay đổi cấu hình hoặc thực hiện các thao tác liên quan đến quyền truy cập.
- **VPC Flow Logs:** Cung cấp thông tin về lưu lượng mạng đi qua các giao diện mạng trong VPC. Những dữ liệu này giúp GuardDuty nhận diện các kết nối có dấu hiệu bất thường.
- **DNS Query Logs:** Ghi nhận các truy vấn DNS thông qua Route 53 Resolver, hỗ trợ phát hiện hoạt động liên quan đến những tên miền đáng ngờ.

Từ những nguồn dữ liệu này, GuardDuty phân tích hoạt động và so sánh với các dấu hiệu đe dọa đã biết cũng như những hành vi bất thường.

Ngoài khả năng phát hiện cơ bản, AWS còn cung cấp các gói bảo vệ mở rộng để GuardDuty có thể giám sát nhiều dịch vụ và môi trường khác nhau.

## 4. Một số tính năng bảo vệ đáng chú ý

Thay vì chỉ tập trung vào hoạt động của tài khoản và mạng, GuardDuty còn mở rộng khả năng giám sát sang các dịch vụ AWS cụ thể.

**S3 Protection – Bảo vệ dữ liệu trên Amazon S3**

Amazon S3 thường được sử dụng để lưu trữ dữ liệu, tài liệu và nhiều loại tệp quan trọng. Vì vậy, việc theo dõi các hoạt động truy cập dữ liệu là điều cần thiết.

S3 Protection giúp phân tích các sự kiện truy cập dữ liệu trong S3, từ đó hỗ trợ phát hiện những hành vi bất thường có thể liên quan đến việc truy cập trái phép hoặc dữ liệu bị xâm phạm.

**EKS Protection – Giám sát môi trường Kubernetes**

Đối với những hệ thống sử dụng Amazon EKS, việc bảo vệ không chỉ dừng lại ở tài khoản AWS mà còn cần quan tâm đến các hoạt động bên trong cụm Kubernetes.

EKS Protection phân tích các hoạt động liên quan đến Kubernetes nhằm nhận diện những hành vi có dấu hiệu bất thường, góp phần tăng cường khả năng giám sát môi trường container.

**Runtime Monitoring – Giám sát trong quá trình thực thi**

Một hệ thống có thể được cấu hình an toàn nhưng vẫn xuất hiện vấn đề khi các ứng dụng và workload bắt đầu hoạt động.

Runtime Monitoring giúp quan sát hành vi trong quá trình thực thi trên các môi trường được hỗ trợ như EC2, EKS và ECS. Nhờ đó, GuardDuty có thể phát hiện những hoạt động đáng ngờ ở cấp độ runtime mà việc chỉ theo dõi nhật ký quản lý hoặc lưu lượng mạng có thể chưa phản ánh đầy đủ.

**Malware Protection – Phát hiện phần mềm độc hại**

Bên cạnh việc phân tích hoạt động, GuardDuty còn có khả năng hỗ trợ phát hiện phần mềm độc hại thông qua việc quét các tài nguyên được hỗ trợ.

Tính năng này bổ sung một lớp bảo vệ, giúp nhận diện những tệp có dấu hiệu chứa mã độc và hỗ trợ quá trình điều tra sự cố.

## 5. Khi GuardDuty phát hiện điều bất thường, chuyện gì sẽ xảy ra?

Phát hiện được một hoạt động đáng ngờ mới chỉ là bước đầu. Điều quan trọng tiếp theo là làm thế nào để người quản trị biết chuyện gì đang xảy ra và cần kiểm tra ở đâu.

Khi phát hiện dấu hiệu của một mối đe dọa, GuardDuty tạo ra một bản ghi gọi là **Finding**. Đây là nơi tập hợp thông tin về vấn đề được phát hiện, bao gồm loại mối đe dọa, mức độ nghiêm trọng, tài nguyên liên quan và những dữ liệu hỗ trợ quá trình điều tra.

Ví dụ, nếu GuardDuty phát hiện một máy chủ EC2 giao tiếp với địa chỉ IP được xác định là độc hại, Finding có thể cung cấp thông tin về máy chủ liên quan và loại hoạt động đáng ngờ.

Người quản trị có thể dựa vào những thông tin này để kiểm tra tài nguyên, đánh giá mức độ ảnh hưởng và lựa chọn phương án xử lý phù hợp.

Ngoài ra, GuardDuty có thể tích hợp với Amazon EventBridge để chuyển tiếp Findings đến các dịch vụ khác. Điều này cho phép xây dựng quy trình thông báo hoặc phản ứng bảo mật tự động, thay vì phải kiểm tra từng cảnh báo theo cách thủ công.

Một điểm cần phân biệt là GuardDuty chủ yếu tập trung vào việc phát hiện và cung cấp thông tin về mối đe dọa. Dịch vụ không tự động giải quyết mọi sự cố bảo mật. Việc cô lập tài nguyên, điều tra nguyên nhân hoặc khắc phục vấn đề cần có quy trình xử lý riêng.

## 6. GuardDuty có vai trò gì trong hệ thống bảo mật AWS?

Trong một hệ thống AWS, không có một dịch vụ bảo mật đơn lẻ nào có thể giải quyết tất cả các vấn đề. Mỗi dịch vụ thường đảm nhận một nhiệm vụ nhất định.

Chẳng hạn, IAM tập trung vào quản lý danh tính và quyền truy cập, AWS WAF hỗ trợ bảo vệ ứng dụng web trước các yêu cầu độc hại, còn Amazon GuardDuty tập trung vào việc giám sát và phát hiện những dấu hiệu của mối đe dọa.

Điều này cho thấy GuardDuty không thay thế các biện pháp bảo mật khác. Thay vào đó, dịch vụ bổ sung khả năng phát hiện để người quản trị có thể nhận biết vấn đề sớm hơn và đưa ra phản ứng phù hợp.

Đối với những hệ thống có nhiều tài nguyên và hoạt động liên tục, việc kết hợp các dịch vụ bảo mật sẽ giúp quá trình giám sát và quản lý rủi ro trở nên toàn diện hơn.

## 7. Kết luận

Amazon GuardDuty giải quyết một nhu cầu quan trọng trong môi trường điện toán đám mây: không chỉ bảo vệ hệ thống bằng các cấu hình ban đầu, mà còn phải liên tục theo dõi để nhận biết những dấu hiệu bất thường trong quá trình vận hành.

Thông qua việc phân tích dữ liệu, kết hợp thông tin tình báo về mối đe dọa và học máy, GuardDuty giúp người dùng có thêm khả năng quan sát tình trạng bảo mật của tài khoản AWS.

Tuy nhiên, phát hiện mối đe dọa không đồng nghĩa với việc sự cố đã được xử lý. Giá trị của GuardDuty sẽ được phát huy tốt hơn khi kết hợp với quy trình điều tra, phản ứng và khắc phục sự cố phù hợp.

## Tài liệu tham khảo

- [What is Amazon GuardDuty? – AWS Documentation](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html)
- [Amazon GuardDuty Features – AWS](https://aws.amazon.com/guardduty/features/)
- [Amazon GuardDuty FAQs – AWS](https://aws.amazon.com/guardduty/faqs/)
- [Getting Started with Amazon GuardDuty – AWS Documentation](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_settingup.html)

Link bài viết:https://www.facebook.com/groups/awsstudygroupfcj/posts/2353191288779163/?notif_id=1795934838133767&notif_t=group_post_approved&ref=notif

