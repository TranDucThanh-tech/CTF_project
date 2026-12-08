# Dự án thực hành CTF Jeopardy
 
### Lựa chọn đề tài và kế hoạch thực hiện: `chinese-lazy-theorem-1` và `chinese-lazy-theorem-2`
 
**Họ và tên:** Trần Đức Thành  
**Mã số sinh viên:** 24021630  
**Môn:** An toàn và an ninh mạng  
**Ngày:** 28/10/2026
 
---
 
## 1. Lựa chọn chủ đề
 
Đồ án thuộc chủ đề **Mật mã học (Crypto)** trong hệ bài CTF Jeopardy. Người thực hiện chưa có kinh nghiệm tham gia CTF, nên chủ đề được chọn dựa trên ba cơ sở:
 
- **Nền tảng phù hợp người mới:** Crypto gắn với kiến thức toán học và lập trình Python.
- **Dễ tái hiện:** challenge Crypto thường gồm mã nguồn và dữ liệu đầu ra, chạy hoàn toàn trên máy cá nhân, không cần hạ tầng phức tạp.
- **Dễ giải thích cơ chế:** đề bài yêu cầu giải thích cơ chế hoạt động của lời giải; với Crypto, cơ chế này thường quy về một nguyên lý toán học xác định, thuận lợi cho việc tự học và trình bày.
---
 
## 2. Lựa chọn challenge
 
Nguồn lựa chọn: danh sách bài Crypto của **LA CTF 2023** trên CTFtime [1].
 
Hai challenge `chinese-lazy-theorem-1` và `chinese-lazy-theorem-2` được chọn vì:
 
- **Cùng một họ, độ khó tăng dần**, phù hợp quy mô đồ án gồm hai challenge có liên hệ trong cùng chủ đề.
- **Dễ tải và tái hiện:** có trong kho lưu trữ chính thức [2] và được nêu làm ví dụ trong tài liệu hướng dẫn đồ án [3].
- **Có phương án dự phòng:** bài `-1` là nền tảng đảm bảo có kết quả; bài `-2` là phần thử thách. Nếu bài `-2` vượt khả năng, đồ án vẫn có nội dung hoàn chỉnh.
> **Lưu ý:** Theo tên gọi, các challenge có thể liên quan đến Định lý số dư Trung Hoa. Nhận định này **chưa được kiểm chứng**, sẽ được xác nhận sau khi đọc mã nguồn challenge.
 
---
 
## 3. Nội dung dự kiến thực hiện
 
1. **Chuẩn bị môi trường:** tải challenge, thiết lập môi trường sạch (máy ảo hoặc Docker, Python), lưu ảnh chụp màn hình từng bước.
2. **Phân tích mã nguồn:** xác định dữ liệu công khai, dữ liệu bí mật và điểm yếu của cơ chế; ghi nhật ký giả thuyết, lệnh thực thi và lỗi phát sinh.
3. **Tự giải trước, tham khảo sau:** mọi writeup tham khảo sẽ được tái hiện, diễn giải lại và trích dẫn đầy đủ.
4. **Viết script:** giải bài `-1`, sau đó điều chỉnh để áp dụng cho bài `-2`.
5. **Phần tùy biến:** tự cài đặt phép tính toán học cần dùng và đối chiếu kết quả với thư viện có sẵn.
6. **Phân tích cơ chế:** cơ chế bị khai thác, điều kiện thành công, rủi ro đối với hệ thống thực và biện pháp phòng thủ tương ứng.
---
 
## 4. Công cụ
 
| Công cụ | Mục đích |
|---|---|
| Python + `pycryptodome`, `sympy` | Viết và kiểm chứng script |
| Git | Tải challenge |
| Máy ảo / Docker | Môi trường sạch, có thể khôi phục |
 
Các công cụ này phổ biến, miễn phí và có nhiều tài liệu hướng dẫn.
 
---
 
## 5. Khó khăn dự kiến và cam kết
 
**Khó khăn lớn nhất:** thiếu kinh nghiệm CTF, dễ gặp khó khăn kéo dài ở một số bước.
 
**Biện pháp khắc phục:**
 
- Bắt đầu sớm
- Chia nhỏ công việc
- Duy trì nhật ký
- Dùng tài liệu tham khảo có trích dẫn rõ ràng
**Cam kết:** mọi thực nghiệm chỉ được thực hiện trên challenge và môi trường được phép.
 
---
 
## Tài liệu tham khảo
 
1. CTFtime, "LA CTF 2023 – Tasks." [Online]. Available: <https://ctftime.org/event/1732/tasks/>
2. UCLA ACM, "lactf-archive," GitHub. [Online]. Available: <https://github.com/uclaacm/lactf-archive>
3. Trường Đại học Công nghệ, ĐHQGHN, "Mô tả bài tập lớn/đồ án thực hành, học phần UET.CN3124 – An toàn và an ninh mạng."
 
