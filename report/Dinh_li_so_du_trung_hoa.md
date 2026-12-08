# Định lí số dư Trung Hoa

**Tác giả:** Trần Đức Thành  
**Thời gian:** 10 Tháng 11 năm 2026

---

## Tóm tắt

Bản báo cáo trình bày ngắn gọn, dễ hiểu về **Định lí số dư Trung Hoa**, theo hướng *không chứng minh hình thức* mà tập trung **phân tích cấu trúc nghiệm**.

Lộ trình:

1. Xuất phát từ bài toán điểm binh của Hàn Tín → giải hệ đồng dư bằng **phương pháp thế từng bước**.
2. Xây dựng công thức nghiệm tổng quát
   $$x \equiv \sum_{i=1}^{n} a_i M_i y_i \pmod{M}$$
   từ **hệ hai phương trình** đơn giản nhất.
3. Làm rõ vì sao mỗi hệ số $M_i y_i$ **chọn đúng một phương trình và triệt tiêu các phương trình còn lại**.

---

## 1. Bài toán điểm binh của Hàn Tín

Để đếm quân mà không lộ số lượng thật, danh tướng Hàn Tín cho lính xếp hàng nhiều lần theo các cách khác nhau và chỉ nhìn **số lính lẻ ra** ở cuối hàng:

| Xếp hàng | Số người thừa |
|:--------:|:-------------:|
| 3 | **2** |
| 5 | **3** |
| 7 | **2** |

Từ ba con số "thừa" ấy, ông tính ra ngay số quân. (Đây chính là *bài toán Tôn Tử* trong sách toán cổ Trung Hoa.)

> **Câu hỏi:** Liệu có tìm ra được số người lính thực sự không, và tìm bằng cách nào?

### Bài làm

Gọi $x$ là số lính. Ta có hệ:

$$
\begin{cases}
x \equiv 2 \pmod{3} \\
x \equiv 3 \pmod{5} \\
x \equiv 2 \pmod{7}
\end{cases}
$$

**Bước 1 – Dùng phương trình 1:**

$$x \equiv 2 \pmod{3} \;\Rightarrow\; x = 3x_1 + 2$$

**Bước 2 – Thế vào phương trình 2:**

$$3x_1 + 2 \equiv 3 \pmod{5} \;\Rightarrow\; x_1 \equiv 2 \pmod{5} \;\Rightarrow\; x_1 = 5x_2 + 2$$

$$\Rightarrow\; x = 15x_2 + 8$$

**Bước 3 – Thế vào phương trình 3:**

$$15x_2 + 8 \equiv 2 \pmod{7} \;\Rightarrow\; x_2 \equiv 1 \pmod{7}$$

**Kết luận:**

$$\boxed{x \equiv 23 \pmod{105}}$$

Tức là số lính là $23,\ 128,\ 233,\ \dots$ (cách nhau $105 = 3\cdot5\cdot7$).

---

## 2. Phát biểu Định lí số dư Trung Hoa

Cho hệ

$$
\begin{cases}
x \equiv a_1 \pmod{m_1}\\
x \equiv a_2 \pmod{m_2}\\
\quad\vdots\\
x \equiv a_n \pmod{m_n}
\end{cases}
$$

với điều kiện các modulo **đôi một nguyên tố cùng nhau**:

$$\gcd(m_i, m_j) = 1,\quad \forall\, i \neq j$$

và đặt $M = m_1 \cdot m_2 \cdots m_n$. Khi đó hệ có nghiệm duy nhất theo modulo $M$:

$$\boxed{\,x \equiv \sum_{i=1}^{n} a_i \cdot M_i \cdot y_i \pmod{M}\,}$$

trong đó:

$$M_i = \frac{M}{m_i}, \qquad M_i y_i \equiv 1 \pmod{m_i}$$

(tức $y_i$ là **nghịch đảo** của $M_i$ theo modulo $m_i$).

---

## 3. Phân tích cấu trúc nghiệm

Ý tưởng: tìm hiểu hệ **nhỏ nhất** (2 phương trình) trước, rồi **tổng quát hóa**.

### 3.1. Hệ hai phương trình

$$
\begin{cases}
x \equiv a_1 \pmod{m_1} \\
x \equiv a_2 \pmod{m_2}
\end{cases}
$$

**Phương trình 1:**

$$x \equiv a_1 \pmod{m_1} \;\Rightarrow\; x = m_1 k + a_1$$

**Phương trình 2:** thế $x$ vào

$$m_1 k + a_1 \equiv a_2 \pmod{m_2} \;\Rightarrow\; m_1 k \equiv a_2 - a_1 \pmod{m_2}$$

Gọi $m_1^{-1}$ là nghịch đảo của $m_1$ theo modulo $m_2$ (tức $m_1^{-1} m_1 \equiv 1 \pmod{m_2}$), ta được:

$$k = m_1^{-1}(a_2 - a_1) + m_2 t$$

**Thay $k$ trở lại:**

$$x = m_1 m_1^{-1}(a_2 - a_1) + m_1 m_2 t + a_1$$

$$\Rightarrow\; x = (1 - m_1 m_1^{-1})\,a_1 + (m_1 m_1^{-1})\,a_2 + m_1 m_2 t$$

$$\Rightarrow\; x \equiv (1 - m_1 m_1^{-1})\,a_1 + (m_1 m_1^{-1})\,a_2 \pmod{m_1 m_2}$$

**Đổi ký hiệu cho đồng bộ với công thức tổng quát:**

- $M_1 = m_2$, $\quad y_1 = m_2^{-1} \pmod{m_1}$
- $M_2 = m_1$, $\quad y_2 = m_1^{-1} \pmod{m_2}$

Khi đó $m_1 m_1^{-1} = M_2 y_2$ và $1 - M_2 y_2 \equiv M_1 y_1 \pmod{m_1 m_2}$, nên:

$$\boxed{x \equiv M_1 y_1 a_1 + M_2 y_2 a_2 \pmod{m_1 m_2}}$$

### 3.2. Đánh giá các hệ số $M_1y_1$ và $M_2y_2$

| Hệ số | theo mod $m_1$ | theo mod $m_2$ |
|:-----:|:--------------:|:--------------:|
| $M_1 y_1$ | $\equiv 1$ | $\equiv 0$ |
| $M_2 y_2$ | $\equiv 0$ | $\equiv 1$ |

Do đó:

$$x \equiv M_1 y_1 a_1 \equiv a_1 \pmod{m_1} \qquad\text{và}\qquad x \equiv M_2 y_2 a_2 \equiv a_2 \pmod{m_2}$$

> **Mỗi hệ số $M_i y_i$ chọn đúng 1 phương trình và triệt tiêu các phương trình còn lại.**

Hình dung như "công tắc": $M_1y_1$ *bật* phương trình 1 và *tắt* phương trình 2; $M_2y_2$ làm ngược lại.

### 3.3. Hệ tổng quát

$$
\begin{cases}
x \equiv a_1 \pmod{m_1} \\
x \equiv a_2 \pmod{m_2} \\
\cdots \\
x \equiv a_n \pmod{m_n}
\end{cases}
$$

**Dạng nghiệm cần tìm:**

$$x = M_1 y_1 a_1 + M_2 y_2 a_2 + \cdots + M_i y_i a_i + \cdots + M_n y_n a_n$$

**Điều kiện cho hệ số của $a_1$** (theo nhận xét ở hệ nhỏ nhất):

$$
\begin{cases}
M_1 y_1 \equiv 1 \pmod{m_1} \\
M_1 y_1 \equiv 0 \pmod{m_i}, \quad i \neq 1
\end{cases}
$$

**Cách chọn $M_1$:** để $M_1 y_1 \equiv 0 \pmod{m_i}$ với mọi $i \neq 1$, ta cho $M_1$ **chia hết cho mọi $m_i$ ($i \neq 1$)**:

$$M_1 = m_2 m_3 \cdots m_n = \frac{m_1 m_2 \cdots m_n}{m_1} = \frac{M}{m_1}$$

còn $y_1$ được chọn sao cho $M_1 y_1 \equiv 1 \pmod{m_1}$.

**Tổng quát hóa:** hệ số của $a_i$ là $M_i y_i$, với

$$M_i = \frac{M}{m_i}, \qquad M_i y_i \equiv 1 \pmod{m_i}$$

Suy ra:

$$\boxed{x \equiv \sum_{i=1}^{n} a_i \cdot M_i \cdot y_i \pmod{M}}$$

---

## 4. Kiểm tra lại bằng ví dụ Hàn Tín

Với $m = (3, 5, 7)$, $a = (2, 3, 2)$, $M = 105$:

| $i$ | $m_i$ | $a_i$ | $M_i = M/m_i$ | $y_i$ (sao cho $M_iy_i \equiv 1 \bmod m_i$) | $a_i M_i y_i$ |
|:--:|:--:|:--:|:--:|:--:|:--:|
| 1 | 3 | 2 | 35 | 2 (vì $35\cdot2=70\equiv1 \bmod 3$) | $2\cdot35\cdot2 = 140$ |
| 2 | 5 | 3 | 21 | 1 (vì $21\equiv1 \bmod 5$) | $3\cdot21\cdot1 = 63$ |
| 3 | 7 | 2 | 15 | 1 (vì $15\equiv1 \bmod 7$) | $2\cdot15\cdot1 = 30$ |

$$x \equiv 140 + 63 + 30 = 233 \equiv 23 \pmod{105}$$

Trùng với kết quả giải bằng phương pháp thế ở Mục 1.