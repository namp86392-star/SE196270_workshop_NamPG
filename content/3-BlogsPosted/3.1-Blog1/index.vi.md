---
title: "Blog 1"
date: 2026-09-29
weight: 1
chapter: false
pre: "<b>3.1. </b>"
---

# Queue không chỉ để xử lý bất đồng bộ – Nó còn là cách để hệ thống biết chờ đợi.

Trước đây, khi nghĩ đến Message Queue, mình thường liên tưởng ngay đến một cơ chế giúp xử lý các tác vụ bất đồng bộ.

Ví dụ như gửi email, gửi notification, xử lý background jobs hoặc đồng bộ dữ liệu giữa các service.

Nhưng sau khi đọc bài viết Using SQS to Throttle Writes to DynamoDB, mình có thêm một góc nhìn khác: Queue còn có thể được sử dụng như một công cụ để kiểm soát áp lực lên các thành phần trong hệ thống.

Vấn đề không nằm ở số lượng request, mà nằm ở sự chênh lệch tốc độ xử lý
Hãy thử hình dung một hệ thống có hai thành phần:

Producer: tiếp nhận request và tạo dữ liệu cần ghi.

Consumer: lấy dữ liệu và ghi xuống database.

 Nếu Producer có thể tạo ra 10.000 messages mỗi giây, nhưng Consumer chỉ có thể xử lý 1.000 messages mỗi giây, chúng ta sẽ gặp vấn đề gì?

Nếu không có cơ chế trung gian, Producer có thể đẩy một lượng công việc vượt quá khả năng xử lý của database.
Nhưng nếu đặt SQS ở giữa, sự chênh lệch này được xử lý theo một cách khác.

Producer cứ tiếp tục gửi message vào queue. Consumer lấy message ra theo tốc độ phù hợp với khả năng xử lý của mình.
Những message chưa được xử lý sẽ tiếp tục nằm trong queue và chờ đến lượt.


Điều này nghe khá đơn giản, nhưng nó thay đổi đáng kể cách chúng ta thiết kế hệ thống.
Chấp nhận xử lý chậm hơn để đổi lấy sự ổn định
Trong bài viết, tác giả đưa ra một ví dụ về hệ thống thương mại điện tử sử dụng DynamoDB ở chế độ Provisioned Capacity.

Khi lượng đơn hàng tăng đột biến, DynamoDB không thể đáp ứng tốc độ ghi từ các Lambda function.

Một trong những hướng giải quyết là chuyển sang On-demand capacity, nhưng chi phí có thể cao hơn đáng kể.

Hướng còn lại là sử dụng SQS để điều tiết tốc độ ghi.

Mình khá thích cách tiếp cận thứ hai vì nó không cố gắng giải quyết mọi vấn đề bằng cách tăng tài nguyên.

Thay vào đó, hệ thống được thiết kế để hiểu giới hạn của từng thành phần và điều chỉnh cách phối hợp giữa chúng.

Đây là một tư duy quan trọng trong kiến trúc hệ thống: chúng ta không thể kỳ vọng tất cả thành phần đều có cùng tốc độ xử lý.

Nhưng Queue không phải là phép màu

Có một điều mình nghĩ chúng ta không nên bỏ qua: khi chuyển sang xử lý bất đồng bộ, chúng ta cũng đang chấp nhận một số đánh đổi.

Thứ nhất là độ trễ.

Trước đây, người dùng có thể nhận được kết quả ngay sau khi request được xử lý. Nhưng khi sử dụng queue, họ có thể chỉ nhận được thông báo rằng đơn hàng đang được tiếp nhận và sẽ được xử lý sau.

Thứ hai là khả năng xử lý message trùng lặp.

Với Standard Queue, SQS cung cấp cơ chế giao nhận at-least-once, nghĩa là một message có thể được gửi lại nhiều lần. Vì vậy, consumer cần được thiết kế theo hướng idempotent để tránh việc một đơn hàng bị ghi nhận hoặc xử lý nhiều lần.
Thứ ba là việc theo dõi backlog.

Nếu tốc độ message đi vào luôn cao hơn tốc độ xử lý, queue sẽ ngày càng dài. Lúc này, chúng ta không thực sự giải quyết được vấn đề mà chỉ đang trì hoãn nó.

Vì vậy, việc monitoring số lượng message tồn đọng, thời gian chờ của message và khả năng xử lý của consumer rất quan trọng.

Điều mình học được

Sau bài viết này, mình nhìn Queue không chỉ như một công cụ để chạy background jobs nữa.

Nó còn là một lớp trung gian giúp các service hoạt động độc lập hơn, giảm sự phụ thuộc về tốc độ xử lý và giúp hệ thống kiểm soát tốt hơn khi có traffic bất thường.

Mình nghĩ khi thiết kế một hệ thống, thay vì chỉ hỏi:

"Làm thế nào để xử lý được nhiều request hơn?"

Chúng ta cũng nên tự hỏi:

"Nếu một thành phần không thể xử lý nhanh bằng những thành phần còn lại thì hệ thống sẽ phản ứng như thế nào?"

Đó có lẽ mới là một trong những câu hỏi quan trọng khi xây dựng một hệ thống có khả năng chịu tải tốt.

Thông tin tham khảo: [https://hackernoon.com/using-sqs-to-throttle-writes-to...](https://hackernoon.com/using-sqs-to-throttle-writes-to-dynamodb?ref=hackernoon.com&fbclid=IwY2xjawV4wRpleHRuA2FlbQIxMABwZG9mAWJyaWQRMUlxVHNaZkhGUTFPc3lPRExzcnRjBmFwcF9pZBAyMjIwMzkxNzg4MjAwODkyAAEfafnAfCzyJGhQoelfC2Sj-UddbG3a-vm41WOSqSadBEy5hqf1-OROzuYeGhw_aem_65ysqd14kWshtJStZ3SutA)

link bài:https://www.facebook.com/groups/awsstudygroupfcj/posts/2352892478809044/?notif_id=1795934844838074&notif_t=group_post_approved&ref=notif
