# Hướng Dẫn Thực Thi Ontology Vật Lý (Ontology Execution Walkthrough)

Tài liệu này hướng dẫn chi tiết cơ chế hoạt động của bộ máy thực thi suy luận ký hiệu (`ontology_executor.py`) trên **28 Tiên đề Vật lý (28 Physics Axioms)** thuộc Executable Physics Ontology.

---

## 1. Cơ Chế Chuyển Đổi Trạng Thái Tất Định (Deterministic State Transition)

Hệ thống hoạt động theo nguyên lý chuyển đổi trạng thái rời rạc không dùng mô hình xác suất hay xấp xỉ mờ:

$$\text{State}_t \xrightarrow{\text{Axiom}_k(\text{Fact}_{\text{in}}, \text{Constants})} \text{State}_{t+1} = \text{State}_t \cup \{\text{Fact}_{\text{out}}\}$$

### Các bước thực thi chuẩn trong 1 chu kỳ suy luận:
1. **Trích xuất sự kiện đầu vào ($\text{State}_t$)**: Lấy các đại lượng đã biết từ văn bản đề bài hoặc đồ thị mạch điện ($q, U, R, L, C, \dots$).
2. **Chuẩn hóa đơn vị (Unit Normalization - `AX_026`)**: Tự động chuyển đổi các tiền tố đo lường ($\mu\text{C} \to \text{C}$, $\text{pF} \to \text{F}$, $\text{cm} \to \text{m}$, $\text{mT} \to \text{T}$).
3. **Khớp Tiên đề & Kiểm tra Tiền điều kiện (Axiom Matching & Precondition Check)**:
   - Xác định `knowledge_id` tương ứng trong ontology.
   - Đảm bảo các ràng buộc vật lý được thỏa mãn (ví dụ: $r > 0$, $R > 0$, $L > 0 \land C > 0$, $\text{len}(x_i) > 0$).
4. **Thực thi Hàm Toán học (Symbolic Evaluation)**: Nạp các hằng số toàn cục ($k, \varepsilon_0, \mu_0, g, \pi$) và tính toán kết quả số học chính xác.
5. **Cập nhật Trạng thái ($\text{State}_{t+1}$)**: Gán nhãn đơn vị chuẩn SI và bổ sung sự kiện mới vào đồ thị tri thức để tiếp tục các bước suy luận tiếp theo.

---

## 2. Các Ví Dụ Thực Thi Minh Họa Theo Phân Môn

### Ví dụ 1: Tĩnh điện học — Lực tương tác Coulomb (`AX_001`)
*   **Dữ liệu đầu vào ($\text{State}_0$)**:
    *   $q_1 = 2 \times 10^{-6}\text{ C}$
    *   $q_2 = -3 \times 10^{-6}\text{ C}$
    *   $r = 0.05\text{ m}$
*   **Hằng số nạp**: $k = 9.0 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2$
*   **Kiểm tra tiền điều kiện**: $r = 0.05 > 0 \implies \text{VALID}$
*   **Tính toán**:
    $$F = 9.0 \times 10^9 \cdot \frac{|2 \times 10^{-6} \cdot (-3 \times 10^{-6})|}{0.05^2} = 21.6\text{ N}$$
*   **Trạng thái mới ($\text{State}_1$)**: $\text{Fact}(F, 21.6\text{ N})$ $\to$ **PASSED**.

---

### Ví dụ 2: Điện từ học — Năng lượng từ trường cuộn cảm (`AX_011`)
*   **Dữ liệu đầu vào ($\text{State}_0$)**:
    *   $L = 0.05\text{ H}$
    *   $I = 4\text{ A}$
*   **Kiểm tra tiền điều kiện**: $L \ge 0 \implies \text{VALID}$
*   **Tính toán**:
    $$W = \frac{1}{2} \cdot L \cdot I^2 = 0.5 \cdot 0.05 \cdot 4^2 = 0.4\text{ J}$$
*   **Trạng thái mới ($\text{State}_1$)**: $\text{Fact}(W, 0.4\text{ J})$ $\to$ **PASSED**.

---

### Ví dụ 3: Mạch xoay chiều — Tần số cộng hưởng RLC (`AX_013`)
*   **Dữ liệu đầu vào ($\text{State}_0$)**:
    *   $L = 0.1\text{ H}$
    *   $C = 1 \times 10^{-6}\text{ F}$ ($1\mu\text{F}$)
*   **Hằng số nạp**: $\pi \approx 3.141592653589793$
*   **Kiểm tra tiền điều kiện**: $L > 0 \land C > 0 \implies \text{VALID}$
*   **Tính toán**:
    $$f = \frac{1}{2\pi\sqrt{0.1 \cdot 10^{-6}}} = \frac{1}{2\pi \cdot 3.162277 \times 10^{-4}} \approx 503.292121\text{ Hz}$$
*   **Trạng thái mới ($\text{State}_1$)**: $\text{Fact}(f, 503.292121\text{ Hz})$ $\to$ **PASSED**.

---

### Ví dụ 4: Vật lý thực nghiệm — Xử lý sai số tương đối (`AX_015`)
*   **Dữ liệu đầu vào ($\text{State}_0$)**:
    *   Sai số tuyệt đối $\Delta = 0.2\text{ V}$
    *   Giá trị trung bình $\bar{x} = 10.0\text{ V}$
*   **Kiểm tra tiền điều kiện**: $\Delta \ge 0 \land \bar{x} \ne 0 \implies \text{VALID}$
*   **Tính toán**:
    $$\delta = \frac{0.2}{10.0} \times 100\% = 2.0\%$$
*   **Trạng thái mới ($\text{State}_1$)**: $\text{Fact}(\delta, 2.0\%)$ $\to$ **PASSED**.

---

### Ví dụ 5: Động học hạt mang điện — Cân bằng trọng trường & điện trường (`AX_021`)
*   **Dữ liệu đầu vào ($\text{State}_0$)**:
    *   Khối lượng hạt $m = 0.002\text{ kg}$ ($2\text{ g}$)
    *   Điện trường $E = 1961.33\text{ V/m}$
*   **Hằng số nạp**: $g = 9.80665\text{ m/s}^2$
*   **Kiểm tra tiền điều kiện**: $m \ge 0 \land E > 0 \implies \text{VALID}$
*   **Tính toán**:
    $$|q| = \frac{m \cdot g}{E} = \frac{0.002 \cdot 9.80665}{1961.33} = 1.0 \times 10^{-5}\text{ C}$$
*   **Trạng thái mới ($\text{State}_1$)**: $\text{Fact}(|q|, 10^{-5}\text{ C})$ $\to$ **PASSED**.

---

## 3. Quy Trình Chạy và Kiểm Tra Toàn Diện

Để chạy bộ kiểm tra 28 test cases tự động:

```bash
python3 ontology_executor.py
```

### Báo cáo kết quả kiểm thử (`ontology_validation_report.md`):
- **Số mệnh đề Turtle được xác thực cấu trúc**: 76 statements.
- **Số hằng số vật lý catalogued**: 5 ($k, \varepsilon_0, \mu_0, g, \pi$).
- **Số tiên đề thực thi được kiểm thử**: 28 / 28.
- **Tỉ lệ vượt qua (Pass Rate)**: **100% (28/28 PASSED)**.
- **Thời gian thực thi**: $< 0.1$ giây.
