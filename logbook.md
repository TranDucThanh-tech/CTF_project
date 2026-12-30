# Logbook - Đồ án thực hành CTF Jeopardy (UET.CN3124)
 
- **Chủ đề chính:** Mật mã học (Crypto)
- **Challenge:** `chinese-lazy-theorem-1` và `chinese-lazy-theorem-2` (LA CTF 2023, UCLA ACM)
- **Nguồn challenge:** https://github.com/uclaacm/lactf-archive (thư mục `2023/crypto/`)
- **Môi trường:** Ubuntu 26.04.1 LTS, Docker 29.10.0, Python 3.12.16
- **Repo cá nhân:** https://github.com/TranDucThanh-tech/CTF_project
---
 
## Mục 1. Kiểm tra hệ điều hành
 
- **Thời gian:** 21/11
- **Mục tiêu:** Ghi lại thông tin hệ điều hành để mô tả môi trường thực nghiệm trong báo cáo.
- **Lệnh đã chạy:**
```bash
lsb_release -a
uname -r
```
- **Kết quả:** Ubuntu 26.04.1 LTS (codename `resolute`), nhân Linux `7.0.0-43-generic`.
- **Bằng chứng:** `evidence/01-ubuntu-26-04-kernel-check.png`
- **Nhận xét:** Ubuntu 26.04 là bản rất mới, nên trước khi cài Docker cần kiểm tra kho Docker chính thức đã hỗ trợ codename `resolute` hay chưa.
---
 
## Mục 2. Cài đặt Docker
 
- **Thời gian:** 21/11
- **Mục tiêu:** Có môi trường container sạch, dễ tái hiện, thay vì cài thư viện trực tiếp lên hệ thống.
### Quyết định kỹ thuật
- Chọn **Docker** thay vì VirtualBox vì hai bài chỉ cần Python và thư viện toán/mật mã, không cần giao diện đồ họa. Dockerfile đóng vai trò tài liệu hóa môi trường và giúp chạy lại từ đầu bằng một lệnh.
- Docker được cài ở mức hệ thống (qua `apt`), không cài trong venv, vì Docker là một dịch vụ hệ thống (daemon) chứ không phải thư viện Python.
- Dùng **một image chung** cho cả hai bài vì cùng chủ đề (RSA/CRT) và cùng bộ thư viện.
### Sự cố 1: thiếu `curl`
- **Hiện tượng:** `Command 'curl' not found`.
- **Nguyên nhân:** Máy chưa cài `curl`.
- **Cách khắc phục:** `sudo apt-get update && sudo apt-get install -y curl`.
- **Bằng chứng:** `evidence/02-apt-update-curl-repo-check.png`
- **Học được:** Cấu trúc một dòng lệnh gồm quyền hạn (`sudo` = chạy bằng quyền root), chương trình (`apt-get`), hành động (`install`), tùy chọn (`-y`) và đối tượng (`curl`). `curl` là công cụ gọi URL từ terminal, độc lập với `apt` và `sudo`.
### Sự cố 2: `newgrp` không có trên Ubuntu 26.04
- **Hiện tượng:** Sau `sudo usermod -aG docker $USER`, lệnh `newgrp docker` báo `Command 'newgrp' not found`.
- **Nguyên nhân:** Trên bản Ubuntu mới, `newgrp` nằm trong gói tách riêng `util-linux-extra`.
- **Cách khắc phục:** Không cài thêm gói, mà **đăng xuất rồi đăng nhập lại** để nhóm `docker` có hiệu lực. Kiểm tra bằng `groups` thấy có `docker`.
- **Học được:** Việc thêm người dùng vào nhóm chỉ có hiệu lực với phiên đăng nhập mới.
### Kết quả
- `docker --version` cho `Docker version 29.10.0`.
- `docker run hello-world` chạy thành công, in ra `Hello from Docker!`. Lần đầu Docker tự tải image `hello-world` từ Docker Hub.
- **Bằng chứng:** `evidence/03-docker-gpg-repo-install-start.png`, `evidence/04-docker-packages-installed.png`, `evidence/05-docker-hello-world-verify.png`
---
 
## Mục 3. Tạo cấu trúc dự án và lấy challenge
 
- **Thời gian:** 21/11
- **Mục tiêu:** Có thư mục làm việc gọn gàng, tách riêng đề bài, script, bằng chứng và báo cáo.
- **Lệnh đã chạy:**
```bash
mkdir -p ~/Documents/CTF_Project/{challenges,scripts,evidence,report}
cd ~/Documents/CTF_Project
touch logbook.md
cd challenges
git clone https://github.com/uclaacm/lactf-archive.git
find lactf-archive -type d -name "chinese-lazy-theorem*"
```
- **Kết quả:** Hai bài nằm tại
  - `lactf-archive/2023/crypto/chinese-lazy-theorem-1`
  - `lactf-archive/2023/crypto/chinese-lazy-theorem-2`
- **Bằng chứng:** `evidence/06-ctf-project-workspace-init.png`, `evidence/07-git-clone-lactf-chinese-lazy-theorem.png`
### Sự cố 3: gõ nguyên dấu `<...>` trong lệnh `cp`
- **Hiện tượng:** `bash: /.: Is a directory`.
- **Nguyên nhân:** Tôi gõ cả dấu `<` `>` của phần hướng dẫn. Trong bash, `<` là toán tử chuyển hướng đầu vào, còn `<đường-dẫn>` trong tài liệu chỉ là chỗ để thay bằng giá trị thật. Ngoài ra tôi còn nhầm bài 2 vào thư mục `clt1`.
- **Cách khắc phục:** Dùng đường dẫn thật, đúng bài đúng thư mục:
```bash
mkdir -p clt1 clt2
cp -r lactf-archive/2023/crypto/chinese-lazy-theorem-1/. clt1/
cp -r lactf-archive/2023/crypto/chinese-lazy-theorem-2/. clt2/
ls -R clt1 clt2
```
- **Học được:** `cp -r` copy đệ quy thư mục; đuôi `/.` nghĩa là copy nội dung bên trong (kể cả file ẩn) mà không tạo thêm một tầng thư mục; `ls -R` chỉ để kiểm tra.
- **Quyết định:** Làm việc trên bản copy `clt1`, `clt2`, không sửa trực tiếp repo `lactf-archive` để repo gốc luôn sạch.
---
 
## Mục 4. Git và GitHub
 
- **Thời gian:** 21/11
- **Mục tiêu:** Lưu lịch sử làm việc làm bằng chứng quá trình, đồng thời sao lưu lên GitHub.
- **Lệnh đã chạy:**
```bash
git init
echo "challenges/lactf-archive/" > .gitignore
git add .
git commit -m "Khoi tao du an CTF: Dockerfile, scripts, logbook"
```
 
### Quyết định kỹ thuật
- Không đưa `challenges/lactf-archive/` lên repo của mình, vì đó là repo của người khác (có `.git` riêng, dung lượng lớn, và cần tôn trọng quyền tác giả). Ai muốn tái hiện chỉ cần clone lại theo link trong README.
- Giữ repo ở chế độ Private cho tới khi nộp bài.
### Sự cố 4: nhầm `git clone` với `git remote add`
- **Hiện tượng:** Chạy `git clone` repo GitHub trống ngay trong thư mục dự án, tạo ra thư mục lồng `CTF_project`.
- **Nguyên nhân:** Repo cục bộ đã có sẵn (do `git init`), cái cần làm là **kết nối** nó với GitHub chứ không phải tải một repo mới về.
- **Cách khắc phục:**
```bash
rm -rf CTF_project
git branch -M main
git remote add origin https://github.com/TranDucThanh-tech/CTF_project.git
```
 
### Sự cố 5: xác thực GitHub thất bại
- **Hiện tượng:** `remote: Invalid username or token. Password authentication is not supported for Git operations.`
- **Nguyên nhân:** Lần đầu nhập sai Username (đúng phải là tên tài khoản GitHub), và GitHub không còn chấp nhận mật khẩu tài khoản cho thao tác Git qua HTTPS.
- **Cách khắc phục:** Tạo Personal Access Token (Fine-grained, chỉ cấp quyền Contents: Read and write cho repo `CTF_project`) và dùng token thay cho mật khẩu.
- **Lưu ý an toàn:** Token là bí mật, không ghi vào logbook, không đưa vào ảnh chụp màn hình.
- **Học được:** Git chạy cục bộ (`init`, `add`, `commit`), còn GitHub là nơi lưu trữ từ xa. `remote` đặt tên (`origin`) cho địa chỉ, `push` gửi commit lên, và cần bước xác thực (token hoặc SSH key).
 
## Mục 5. Dựng môi trường Docker cho bài Crypto
 
- **Thời gian:** 24/11
- **Mục tiêu:** Có image `ctf-crypto` chứa Python và các thư viện cần cho RSA/CRT.
- **Dockerfile:**
```dockerfile
FROM python:3.12-slim
 
RUN pip install --no-cache-dir pycryptodome sympy gmpy2
 
WORKDIR /work
CMD ["bash"]
```
- **Lệnh build và chạy:**
```bash
docker build -t ctf-crypto .
docker run -it --rm -v "$PWD":/work ctf-crypto
```
  `-v "$PWD":/work` gắn thư mục dự án vào container; `--rm` xóa container khi thoát nên mỗi lần chạy đều là môi trường sạch.
 
### Sự cố 6: Dockerfile bị chèn dòng rác
- **Hiện tượng:** `ERROR: Invalid requirement: 'python:3.12-slim'`, dòng lỗi `Dockerfile:2` là `RUN pip install --no-cache-dir pycrytodomeFROM python:3.12-slim`.
- **Nguyên nhân:** Khi soạn trong nano, nội dung bị chèn lẫn (thiếu chữ `p` trong `pycryptodome` và dính liền với dòng `FROM`). Pip hiểu `python:3.12-slim` là tên một gói.
- **Cách khắc phục:** Sửa trong trình soạn thảo.
- **Học được:** Khi `docker build` lỗi, đọc đoạn có dấu `>>>` trước tiên vì nó chỉ đúng dòng sai.
- **Bằng chứng:** evidence/10-dockerfile-typo-vscode-terminal.png, evidence/11-docker-build-typo-error.png
### Sự cố 7: `pull access denied for ctf-crypto`
- **Hiện tượng:** `docker run ... ctf-crypto` báo `repository does not exist or may require 'docker login'`.
- **Nguyên nhân:** Image chưa được build (lần build trước thất bại, sau khi sửa Dockerfile tôi chưa build lại). Docker không tìm thấy image cục bộ nên đi tìm trên Docker Hub.
- **Cách khắc phục:** Chạy lại `docker build -t ctf-crypto .`, kiểm tra bằng `docker images`.
- **Học được:** Sửa Dockerfile không tự cập nhật image. Image là bản đóng gói tại thời điểm build, Dockerfile chỉ là công thức, nên mỗi lần sửa phải build lại.
### Sự cố 8: image thừa do gõ sai tên
- **Hiện tượng:** `docker images` hiện cả `ctf-crypto` và `ctf-cryto`.
- **Nguyên nhân:** Lần build trước tôi gõ sai tên thành `ctf-cryto`.
- **Cách khắc phục:** `docker rmi ctf-cryto`.
- **Bằng chứng:** `evidence/13-docker-run-ctf-cryto-error.png`
### Kết quả
- Build thành công image `ctf-crypto:latest` (~324MB dung lượng đĩa, ~74MB nội dung nén).
- Dòng `CACHED [2/3] RUN pip install ...` cho thấy Docker dùng lại layer đã build ở lần trước, đúng với cơ chế layer.
- **Bằng chứng:** `evidence/15-docker-run-ctf-crypto-verify-env.png`
---
 ### Kiểm tra môi trường trước khi giải
- Lệnh: chạy `docker run --rm ctf-crypto python -c "..."` import các thư viện
  và hai hàm đề dùng (`getPrime`, `randint`).
- Kết quả: python 3.12.16, pycryptodome 4.6.0, sympy 1.14.0, gmpy2 2.3.2;
  `getPrime(64)` trả về số nguyên tố 64 bit.
- Kết luận: môi trường đủ cho bài 1. `pwntools` chưa cài, sẽ thêm vào Dockerfile
  nếu cần tự động hóa việc nói chuyện với dịch vụ.
- Bằng chứng: `evidence/16-docker-env-check.png`
## Mục 6. Phân tích sơ bộ bài 1 (`chinese-lazy-theorem-1`)

- **Thời gian:** 5/12 20:28
- **Trạng thái:** Đã đọc đề, chưa giải.
- **File đề:** `challenges/clt1/chinese-lazy-theorem-1.py`
- **Việc đã làm:**
  - [x] Đọc toàn bộ mã nguồn đề.
  - [x] Trả lời ba câu phân tích sơ bộ.
  - [x] Ghi giả thuyết ban đầu.
  - [x] Chạy cục bộ.
  - [x] Thí nghiệm nhỏ để kiểm chứng giả thuyết.

### Câu 1. Chương trình sinh dữ liệu như thế nào?
- Sinh hai số nguyên tố 512 bit `p`, `q` bằng `getPrime(512)`, tính `n = p*q` (khoảng 1024 bit).
- Chọn bí mật `target = randint(1, n)`, tức một số ngẫu nhiên trong khoảng từ 1 đến `n`.
- Chương trình là một trò chơi đoán số có menu ba lựa chọn.

### Câu 2. Những giá trị được cho?
- **Được in sẵn:** `p` và `q` (ngay khi kết nối) nên **tự tính được `n`**.
- **Oracle (lựa chọn 1):** nhập một số nguyên dương `modulus`, chương trình trả về `target % modulus`. Chỉ được hỏi **đúng một lần** (biến `used_oracle`).
- **Lựa chọn 2:** nhập một số đoán. Đúng thì in dòng đầu của `flag.txt`. Dù đúng hay sai, chương trình đều `exit()` nên chỉ được đoán **một lần**.
- **Không biết:** `target`.

### Câu 3. Flag được giấu ở đâu, cần tìm đại lượng nào?
- Flag nằm trong `flag.txt` trên server, chỉ được in ra khi `int(guess) == target`.
- Vậy đại lượng cần tìm là **chính `target`**, và phải đúng ngay lần đoán duy nhất.
- Không gian tìm kiếm khoảng 2^1024 giá trị, nên **không thể dò thử**. Cần suy ra `target` từ câu trả lời của oracle.

### Quan sát ban đầu
- Câu trả lời của oracle luôn nằm trong `[0, modulus - 1]`, nên số giá trị có thể nhận phụ thuộc vào `modulus` tôi chọn.
- Tôi kiểm soát hoàn toàn tham số `modulus`. Chỉ có điều kiện `modulus > 0`, không có giới hạn trên.
- Chương trình in sẵn `p`, `q`, khác với RSA thực tế nơi hai số này là bí mật.

### Giả thuyết ban đầu

**Giả thuyết 1 (từ tên bài "Chinese remainder theorem").**
Vì `p`, `q` được in ra và tên bài nhắc đến CRT, có thể cần biết `target mod p` và `target mod q` rồi ghép lại bằng CRT để ra `target mod pq`.
- *Điểm nghi ngờ:* oracle chỉ cho hỏi **một lần**, nên không lấy được hai phần dư riêng.
- *Cách kiểm chứng:* Chạy `chinese-lazy-theorem-1.py` cục bộ trong container `ctf-crypto` (với `flag.txt` giả):
  1. Chọn `1`, nhập `modulus = p` (copy số `p` chương trình in ra), ghi lại câu trả lời `r`.
  2. Chọn `1` lần thứ hai, quan sát phản ứng của chương trình.
  3. Đối chiếu với mã nguồn (biến `used_oracle`).
- *Kết quả:*
  - Hỏi `modulus = p`: oracle trả về `r = target mod p`.
  - Chọn `1` lần hai: chương trình in `too lazy`, không cho nhập modulus mới (kiểm tra `used_oracle` nằm trước lệnh `input`).
  - Bằng chứng: `evidence/17-clt1-h1-probe.png`
- *Kết luận:* Sau một truy vấn chỉ biết `target mod p`, không lấy thêm được `target mod q`. Vì vậy không thể hỏi riêng `p`, `q` rồi ghép bằng CRT. Giả thuyết 1 không dùng được nguyên dạng.

**Giả thuyết 2.** Nếu `modulus` đủ lớn thì `target % modulus` chính là `target`, do đó chỉ cần một lần truy vấn để xác định `target`.

- *Suy luận:*

  **1. Đặt vấn đề**

  Đẳng thức `target % modulus = target` được thỏa mãn khi `modulus > target`. Do giá trị của `target` chưa được biết, cần xác định cận trên của đại lượng này.

  **2. Xác định cận trên của `target`**

  Theo mã nguồn:

  ```python
  target = randint(1, n)
  ```

  Suy ra `1 ≤ target ≤ n`. Bài toán được quy về việc xác định cận trên của `n`.

  **3. Xác định nguồn gốc của `n`**

  ```python
  n = p*q
  ```

  Vì `n` là tích của `p` và `q`, cận trên của `n` phụ thuộc vào cận trên của hai thừa số này.

  **4. Xác định độ lớn của `p` và `q`**

  ```python
  p = getPrime(512)
  q = getPrime(512)
  ```

  Hàm `getPrime(512)` sinh số nguyên tố có độ dài đúng 512 bit. Do đó:

  `2^511 ≤ p, q < 2^512`

  **5. Suy luận**

  Từ cận của `p` và `q`, ta có:

  `2^1022 ≤ n = p × q < 2^1024`

  Kết hợp với kết quả ở mục 2:

  `1 ≤ target ≤ n < 2^1024`

  **6. Kết luận**

  Chọn `modulus = 2^1024`, khi đó `modulus > target`, suy ra:

  `target % modulus = target`

  Như vậy, chỉ với một lần truy vấn, giá trị của `target` được xác định hoàn toàn. Giả thuyết 2 có **thể đúng**.

  
## Mục 7. Giải bài 1 (`chinese-lazy-theorem-1`)
- **Thời gian:** đêm 8/12, rạng sáng 9/12
- **Mục tiêu:** Kiểm chứng Giả thuyết 2 bằng thực nghiệm và lấy flag trên môi trường cục bộ.

### Lỗ hổng
Chương trình chỉ kiểm tra `modulus > 0`, không giới hạn trên. Vì `target ≤ n < 2^1024`, khi chọn `modulus = 2^1024` thì `target % modulus = target`, tức oracle trả về nguyên giá trị bí mật.

### Các bước thực hiện

**Bước 1. Tính giá trị `2^1024`**

Chương trình đọc đầu vào bằng `int()` nên không hiểu biểu thức `2**1024`, phải nhập số thập phân đầy đủ (309 chữ số).

```bash
python3 -c "print(2**1024)"
```

- **Bằng chứng:** `evidence/18-calc-2-pow-1024-value.png`

**Bước 2. Chạy đề trong container**

```bash
cd /work/challenges/clt1
python chinese-lazy-theorem-1.py
```

**Bước 3. Truy vấn oracle rồi đoán số**

```text
>> 1
Type your modulus here: 17976931348623159...24137216
63241232610725469...04398291359

>> 2
Type your guess here: 63241232610725469...04398291359
lactf{test_flag_local}
```

- **Bằng chứng:** `evidence/19-clt1-solve-get-flag.png`


### Kết quả
- Giả thuyết 2 **đúng**: giá trị oracle trả về được chương trình chấp nhận là `target`.
- Chỉ cần một truy vấn, không cần dùng CRT.

### Biện pháp phòng thủ
Giới hạn trên cho `modulus` ở mức nhỏ (ví dụ `modulus ≤ 2^64`). Khi đó một truy vấn chỉ cho biết phần dư, không đủ để xác định `target` gồm khoảng 1024 bit.
 
# Mục 8. So sánh đề bài hai challenge

- Thời gian: đêm 8/12, rạng sáng 9/12 
- **Mục tiêu:** Xác định bài 2 thay đổi gì so với bài 1, và cách giải bài 1 còn dùng được không.
- **File đối chiếu:** `challenges/clt1/chinese-lazy-theorem-1.py`, `challenges/clt2/chinese-lazy-theorem-2.py`
 
### 8.1. Điểm giống nhau
- Sinh `p`, `q` bằng `getPrime(512)` và in cả hai ra ngay khi kết nối.
- Bí mật `target = randint(1, n)`.
- Oracle trả về `target % modulus`, với `modulus` do người chơi chọn.
- `modulus <= 0` bị từ chối và **không** bị tính lượt.
- Menu ba lựa chọn. Flag là dòng đầu của `flag.txt`, chỉ in khi đoán đúng `target`.
- Đã chọn đoán (lựa chọn 2) thì chương trình kết thúc sau đó, không quay lại hỏi oracle được.
 
### 8.2. Điểm khác nhau
 
| Tiêu chí | Bài 1 | Bài 2 |
|---|---|---|
| Giá trị `n` | `p*q` | `p*q*2*3*5 = 30pq` |
| Khoảng của `target` | `[1, pq]`, dưới `2^1024` | `[1, 30pq]`, dưới `2^1029` |
| Số lượt hỏi oracle | 1 (`used_oracle`) | 2 (`oracle_uses`) |
| Cận trên của `modulus` | Không có | `modulus <= max(p, q)`, dưới `2^512` |
| `modulus` vượt cận | Không áp dụng | In `something smaller pls`, không tính lượt |
| Số lần đoán | 1 | 30 (vòng `for` liên tiếp) |
 
### 8.3. Ý nghĩa của các thay đổi
- **Cận trên của `modulus` chặn cách giải bài 1.** Không thể gửi `modulus = 2^1024` nữa. Vì `target` có thể lớn hơn `max(p, q)` rất nhiều, một phần dư không còn đủ để xác định `target`.
- **Hai lượt hỏi khiến CRT trở nên cần thiết.** Hai phần dư theo `m1`, `m2` có thể ghép lại để biết `target mod lcm(m1, m2)`. Giả thuyết 1 của bài 1 thất bại vì thiếu lượt hỏi thứ hai, nên đáng được xét lại ở bài 2.
- **Hai lượt hỏi vẫn chưa chắc đủ.** Mỗi `modulus` nhỏ hơn `2^512`, nên `lcm(m1, m2)` nhỏ hơn `2^1024`, trong khi `target` có thể tới gần `2^1029`. Sau hai truy vấn vẫn có thể còn nhiều ứng viên.
- **30 lần đoán dùng để bù phần thiếu.** Hệ số `30 = 2*3*5` trong `n` trùng với số lần đoán, gợi ý rằng cần thu hẹp `target` còn tối đa 30 ứng viên rồi thử lần lượt.
 
### 8.4. Giả thuyết cho bài 2
- Thời gian: Tối 12/12

**Giả thuyết 3.** Với hai modulus **bất kỳ** `m1`, `m2` thỏa `0 < m1, m2 ≤ max(p, q)` và `gcd(m1, m2) = 1`, hai truy vấn cho biết `target mod m1*m2` (bằng CRT). Nếu `m1*m2 ≥ pq` thì `target` chỉ còn tối đa 30 ứng viên, đủ để thử hết bằng 30 lần đoán.

*Suy luận:*

**1. Ràng buộc của oracle**

Đặt `M = max(p, q)`. Đề cho hỏi hai lần, mỗi lần `0 < modulus ≤ M`, nên mỗi modulus dưới `2^512`. Đặt `r1 = target mod m1`, `r2 = target mod m2`.

**2. Ghép bằng CRT**

Vì `gcd(m1, m2) = 1`, nghịch đảo `m1^(-1) mod m2` tồn tại. Viết `x = r1 + m1*k` (thỏa điều kiện theo `m1`), thay vào điều kiện theo `m2`:

`k = (r2 - r1) * m1^(-1) mod m2`

Khi đó `x = target mod L`, với `L = m1*m2` và `0 ≤ x < L`.

**3. Đếm ứng viên**

Đặt `N = 30pq`. Theo mã nguồn `1 ≤ target ≤ N` và `target ≡ x (mod L)`, nên `target ∈ {x, x + L, x + 2L, ...}` (bỏ `0` nếu `x = 0`). Giả sử `L ≥ pq`:
- `x ≥ 1`: `target = x + i*L`, cần `i*L < N = 30pq ≤ 30L`, suy ra `i ≤ 29`. Tối đa 30 giá trị.
- `x = 0`: `target = k*L`, cần `k*L ≤ 30pq ≤ 30L`, suy ra `k ≤ 30`. Tối đa 30 giá trị.

Tổng quát, số ứng viên xấp xỉ `N / L`, tức độ dài khoảng của `target` chia cho `lcm` các modulus đã hỏi.

**4. Điều kiện chọn `m1`, `m2`**

Cần ba điều kiện: `m1, m2 ≤ M`, `gcd(m1, m2) = 1`, `m1*m2 ≥ pq`. Một số cặp thỏa:
- `(p, q)`: `L = pq`, đúng 30 ứng viên.
- `(M, M - 1)`: nguyên tố cùng nhau, và `L = M(M-1) ≥ pq` vì nếu `M = q` thì `p ≤ q - 1`. Số ứng viên ≤ 30.
- Hai số ngẫu nhiên cùng lớn, nguyên tố cùng nhau, có tích ≥ `pq`.


**5. Lựa chọn thực dụng: `m1 = p`, `m2 = q`**

Với cặp `(p, q)` đề đã in sẵn, cả ba điều kiện ở bước 4 được thỏa **ngay từ đầu**, không cần kiểm tra thêm:
- `p ≤ max(p, q)` và `q ≤ max(p, q)` hiển nhiên, nên cả hai đều hợp lệ với oracle.
- `gcd(p, q) = 1` vì `p`, `q` là hai số nguyên tố khác nhau.
- `p*q = pq` nên `L = pq` đúng bằng ngưỡng cần, số ứng viên là `30pq / pq = 30`, cố định.



**6. Kết luận**

Bài 2 giải được với cả một họ cặp modulus: điều quyết định là tích hai modulus nguyên tố cùng nhau đạt ít nhất `pq`. Trong họ đó, cặp `(p, q)` là lựa chọn gọn nhất vì thỏa mọi điều kiện mà không cần kiểm tra. Hệ số `30 = 2*3*5` trong `n` khớp với số lần đoán của đề.

---

## Mục 9. Giải bài 2 (`chinese-lazy-theorem-2`)

- **Thời gian:** 12/12, khoảng 21:25
- **Mục tiêu:** Kiểm chứng Giả thuyết 3 (Mục 8.4) trên đề, chọn `m1 = p`, `m2 = q`, và lấy flag trên môi trường cục bộ.
- **File đề:** `challenges/clt2/chinese-lazy-theorem-2.py`

### Ý tưởng
Hỏi oracle với `modulus = p` rồi `modulus = q` để có `r1 = target mod p`, `r2 = target mod q`. Ghép bằng CRT được `x = target mod pq`. Vì `target ∈ [1, 30pq]` nên chỉ còn 30 ứng viên `x + i*pq`, vừa đủ cho 30 lần đoán.

### Các bước thực hiện

**Bước 1. Chạy đề trong container**

```bash
cd ~/Documents/CTF_Project
docker run -it --rm -v "$PWD":/work ctf-crypto
cd /work/challenges/clt2
python chinese-lazy-theorem-2.py
```

Chương trình in `p` và `q` ngay khi chạy.

**Bước 2. Hỏi oracle hai lần**

```text
>> 1
Type your modulus here: <p>
r1 = 21734234270119539...
>> 1
Type your modulus here: <q>
r2 = 48789446991204305...
```

- **Bằng chứng:** `evidence/20-clt2-oracle-queries.png`

**Bước 3. Tính 30 ứng viên trong Python**

Mở `python` trong container, gán `p`, `q`, `r1`, `r2` bằng các số vừa có, rồi chạy:

```python
k = (r2 - r1) * pow(p, -1, q) % q
x = r1 + p * k                      # x = target mod pq
s = 1 if x == 0 else 0
for i in range(s, s + 30): print(x + i * p * q)
```

- **Bằng chứng:** `evidence/21-clt2-crt-candidates.png`

**Bước 4. Đoán lần lượt**

Dán từng ứng viên. Sai thì in `nope` và cho đoán tiếp, đúng thì in flag.

- **Bằng chứng:** `evidence/22-clt2-guess-get-flag.png`

### Sự cố 9: `SyntaxError` khi gõ điều kiện trong Python
- **Hiện tượng:** `SyntaxError: expected 'else' after 'if' expression` ở dòng `s=1 if x = 0 else 0`.
- **Nguyên nhân:** Tôi dùng `=` (phép gán) thay vì `==` (phép so sánh) trong điều kiện.
- **Cách khắc phục:** Gõ lại `s = 1 if x == 0 else 0`.
- **Học được:** `=` gán giá trị cho biến, `==` so sánh hai giá trị.
- **Bằng chứng:** `evidence/22-clt2-crt-candidates.png`.

### Kết quả
- Tính được 30 ứng viên từ `r1`, `r2`, đoán lần lượt cho tới khi trúng. Số lần đoán: Không ghi lại.
- Chương trình in flag `lactf{n0t_$o_l@a@AzY_aNYm0Re}`.
- Giả thuyết 3 **đúng**: `target` nằm trong 30 ứng viên và được chương trình chấp nhận.

### Biện pháp phòng thủ
Giới hạn `modulus ≤ max(p, q)` vẫn quá rộng: hai lượt hỏi, mỗi lượt khoảng 512 bit, cộng với 30 lần đoán, đủ để lộ toàn bộ `target` (khoảng 1029 bit). Cách sửa là hạ cận `modulus` xuống nhỏ (ví dụ `≤ 2^64`, hai lượt chỉ cho khoảng 128 bit), hoặc giảm số lượt hỏi và số lần đoán hoặc chỉ cho hỏi một lần.


## Mục 10. Tự động hóa lời giải
 
- **Thời gian:** 28/12, khoảng 23:10
- **Mục tiêu:** Thay thao tác copy-paste thủ công ở Mục 7 và Mục 9 bằng script chạy lại được.
- **File:** `scripts/common.py`, `scripts/solve1.py`, `scripts/solve2.py`.
 
### Cách hoạt động
- `common.py`: chạy file đề như một tiến trình con (`subprocess`, tùy chọn `-u` để output không bị đệm), đợi đúng lời nhắc rồi mới gửi dữ liệu.
- `solve1.py`: gửi `modulus = 2**1024`, nhận lại `target` và đoán.
- `solve2.py`: hỏi `target mod p` và `target mod q`, ghép bằng hàm `crt` tự viết, thử lần lượt `x + i*pq`.
 
### Lệnh đã chạy
```bash
cd ~/Documents/CTF_Project
docker run --rm -v "$PWD":/work ctf-crypto python scripts/solve1.py
for i in 1 2 3 4 5; do docker run --rm -v "$PWD":/work ctf-crypto python scripts/solve2.py; done
```
 
### Kết quả
- Bài 1: in ra `lactf{test_flag_local}` (nội dung `flag.txt` giả dùng khi chạy cục bộ).
- Bài 2: cả 5 lần chạy đều in ra `lactf{n0t_$o_l@a@AzY_aNYm0Re}`.
 
| Lần chạy bài 2 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Số lần đoán | 23 | 19 | 6 | 25 | 17 |
 
- **Bằng chứng:** `evidence/23-solve1-script.png`, `evidence/24-solve2-script.png`
 
### Nhận xét
- Số lần đoán luôn không quá 30, phù hợp với cận đã chứng minh ở Mục 8.4.
- Số lần đoán thay đổi giữa các lần chạy vì `p`, `q`, `target` được sinh ngẫu nhiên mỗi lần.
- Trung bình 5 lần là 18, so với kỳ vọng 15,5 nếu vị trí đúng phân bố đều trên 30 ứng viên. Mẫu 5 lần quá nhỏ để kết luận về phân bố.
- **Giới hạn:** mới chạy trên bản cục bộ, chưa chạy trên dịch vụ từ xa.
- **Điều tôi hiểu được:** Khi viết thành script, việc trao đổi với chương trình đề phải đúng thứ tự: đợi đúng lời nhắc rồi mới gửi, và chạy đề với `-u` để output không bị giữ trong bộ đệm. Lời giải bài 2 không phụ thuộc vào may rủi: CRT cho đúng `target mod pq`, nên chỉ còn tối đa 30 ứng viên và 30 lần đoán luôn đủ. Ngẫu nhiên chỉ quyết định phải đoán đến lần thứ mấy.
 
### Đối chiếu với lời giải có sẵn
Kho `lactf-archive` có kèm `solve.py` cho cả hai bài, và lệnh `cp -r` ở Mục 3 đã chép các file này vào `clt1/`, `clt2/`. Trước đó chưa thám khảo solver có sẵn, tự khai phá có sự giúp sức của AI. Ý tưởng khai thác giống nhau, khác ở cách cài đặt:
 
| Tiêu chí | `solve.py` gốc | Script ở Mục 10 |
|---|---|---|
| Kết nối | `pwntools`, `remote` tới `lac.tf` (cổng 31110, 31111) | `subprocess`, chạy file đề cục bộ |
| Modulus bài 1 | `n + 1` | `2**1024` |
| Ghép CRT | Tự viết Euclid mở rộng, xét riêng `p > q` và `p < q` | `pow(m1, -1, m2)`, một công thức cho mọi thứ tự |
| Ứng viên bài 2 | `i` từ 0 đến 29 | Từ 0 đến 29, hoặc từ 1 đến 30 khi `x = 0` |
 
- **Modulus bài 1:** cả hai giá trị đều lớn hơn `target`. `n + 1` là giá trị sát hơn nhưng phải tính từ `p`, `q`; `2**1024` không cần dùng `p`, `q`.
- **CRT:** Euclid mở rộng cho `s`, `t` thỏa `s*p + t*q = 1` (khi `p > q`), nên `q_mod*s*p + p_mod*t*q` đúng với cả hai đồng dư. Nghiệm CRT theo mod `pq` là duy nhất, nên hai cách cho cùng kết quả.
- **Trường hợp biên `x = 0`:** script gốc đoán cả số 0 và không bao giờ đoán `30pq`, nên sẽ thất bại nếu `target = 30pq`. Xác suất là `1/(30pq)`, không đáng kể trên thực tế.
 
### Thí nghiệm bổ sung
- **Thời gian:** 30/12, khoảng 22:30
- **File:** `scripts/experiments.py` 
- **Lệnh:** `docker run --rm -v "$PWD":/work ctf-crypto python scripts/experiments.py`
- **Bằng chứng:** `evidence/25-experiments.png`
 
| Thí nghiệm | Kết quả |
|---|---|
| Hàm `crt` tự viết so với `sympy` | Trùng khớp 1000/1000 |
| Cặp `(p, q)`, 100 lần | Thành công 100/100; số lần đoán 1-30, trung bình 15,61 |
| Cặp `(M, M-1)`, 100 lần | Thành công 100/100; số lần đoán 1-28, trung bình 13,91 |
| Vá bài 1 (`modulus <= 2^64`), 20 lần | Tấn công thành công 0/20 |
| Vá bài 2 (`modulus <= 2^64`), 20 lần | Tấn công thành công 0/20 |
 
Phân bố số lần đoán theo nhóm 1-5, 6-10, ..., 26-30:
 
| Cặp | 1-5 | 6-10 | 11-15 | 16-20 | 21-25 | 26-30 |
|---|---|---|---|---|---|---|
| `(p, q)` | 16 | 21 | 13 | 16 | 18 | 16 |
| `(M, M-1)` | 16 | 20 | 20 | 22 | 17 | 5 |
 
**Nhận xét**
- Với `(p, q)`, `L = pq` và có đúng 30 ứng viên, số lần đoán trải khá đều, trung bình gần giá trị kỳ vọng 15,5.
- Với `(M, M-1)`, `L = M(M-1)` lớn hơn `pq`, số ứng viên khoảng `30pq / L ≈ 30 * min(p,q) / max(p,q)`, thường nhỏ hơn 30. Vì vậy nhóm 26-30 ít hơn hẳn và trung bình thấp hơn. `(M, M-1)` cho nhiều thông tin hơn `(p, q)`.
- Bản vá chặn được cả hai cách tấn công đã thử. Với bài 2, hai truy vấn chỉ cho khoảng 128 bit trong khoảng 1029 bit của `target`, nên 30 lần đoán gần như không có cơ hội trúng.
 
---
 
## Mục 11. Tự đánh giá
 
### 11.1. Giả thuyết sai và chưa đầy đủ
- **Giả thuyết 1 (bài 1) không dùng được:** tôi định lấy `target mod p` và `target mod q` rồi ghép bằng CRT, nhưng oracle chỉ cho hỏi một lần. Nguyên nhân là tôi suy từ tên bài trước khi xét giới hạn số lượt hỏi.
- **Bài học:** liệt kê ràng buộc của oracle (số lượt, cận của `modulus`, số lần đoán) trước khi chọn công cụ toán.
- **Ý tưởng được dùng lại:** Giả thuyết 1 sai ở bài 1 nhưng là nền tảng của lời giải bài 2, nơi có hai lượt hỏi.
 
### 11.2. Khó khăn
| Nhóm | Sự cố | Cách rút kinh nghiệm |
|---|---|---|
| Công cụ hệ thống | 1, 2 (`curl`, `newgrp`) | Kiểm tra công cụ có sẵn trên bản hệ điều hành mới |
| Lệnh shell, Git | 3, 4, 5 | Hiểu từng phần của lệnh trước khi chạy |
| Docker | 6, 7, 8 | Đọc đúng dòng lỗi, build lại sau khi sửa Dockerfile |
| Python | 9 (`=` và `==`) | Viết thành file script thay vì gõ trực tiếp |
 
### 11.3. Giới hạn
- Chỉ chạy trên bản cục bộ, chưa chạy trên dịch vụ từ xa.
- Mới thực nghiệm hai cặp modulus `(p, q)` và `(M, M-1)`, chưa thử cặp ngẫu nhiên.
- Bản vá `modulus <= 2^64` mới được kiểm thử với đúng kiểu tấn công này, mỗi bài 20 lần; đây không phải chứng minh an toàn.
- Phân bố số lần đoán dựa trên 100 lần chạy cho mỗi cặp, vẫn còn dao động ngẫu nhiên.
 
### 11.4. So với kế hoạch ban đầu (28/10)
| Nội dung dự kiến | Thực tế | Mức độ |
|---|---|---|
| Chuẩn bị môi trường sạch, lưu ảnh | Docker, ảnh trong `evidence/` | Hoàn thành |
| Phân tích mã nguồn, ghi giả thuyết và lỗi | Mục 6 đến Mục 9 | Hoàn thành |
| Tự giải trước, tham khảo sau | Tự giải trước có giúp sức bởi AI đối chiếu solver có sẵn sau  |  Hoàn thành|
| Viết script bài 1 rồi điều chỉnh cho bài 2 | Giải tay trước, script viết ngày 28/12 với hỗ trợ một phần của AI | Hoàn thành |
| Tự cài đặt phép toán, đối chiếu với thư viện | Hàm `crt` tự viết, trùng khớp `sympy` 1000/1000 | Hoàn thành |
| Phân tích cơ chế, rủi ro thực tế, phòng thủ | Có cơ chế và phòng thủ, chưa phân tích rủi ro với hệ thống thực | Một phần |
 
- **Dự đoán đã được xác nhận:** kế hoạch ghi việc đề liên quan đến CRT là "chưa được kiểm chứng". Kết quả: bài 1 không cần CRT, bài 2 cần.
 
### 11.5. Nếu làm lại
- Viết script ngay từ lần giải đầu để không phải dán số dài bằng tay.
- Ghi số liệu (phiên bản, số lần đoán) ngay khi chạy.
- Lên lịch kiểm thử biện pháp phòng thủ cùng lúc với khai thác.





## Mục 12. Tài liệu tham khảo đã dùng 
 
| Nguồn | Dùng để làm gì | Đã diễn giải bằng lời của mình? |
|---|---|---|
| LA CTF 2023 archive (uclaacm/lactf-archive) | Lấy file challenge | - |
| CTFtime event 1732 | Thông tin cuộc thi | - |
 
---
 
## Tổng hợp thời gian làm việc
 
| Mục | Số giờ |
|---|---|
| 1-5. Thiết lập môi trường, Git, Docker | 2 |
| 6-11. Phân tích, học bài, giải bài | 17|
| Viết báo cáo |5|
| **Tổng** |24|
 