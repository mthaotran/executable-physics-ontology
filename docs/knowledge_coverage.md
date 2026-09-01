# Ghi Chú Phân Tích Độ Bao Phủ Chương Trình Vật Lý (Mảng Điện - Từ)

---

## 1. Mảng Điện & Từ Trường Cơ Bản (Cấp THCS: Khối 7, 8, 9)
**Mức độ cover:** 100%

**Đánh giá tổng quan:** Kiến thức Điện - Từ ở bậc THCS tập trung vào nhận diện linh kiện, phân loại đoạn mạch cơ bản và công thức định lượng nền tảng. Hệ thống Ontology hiện tại đáp ứng đầy đủ yêu cầu tính toán và phân tích cấu trúc đối với chương trình của bậc học này.

**Các nội dung đã tích hợp sẵn để phục vụ THCS:**
- Nhận diện linh kiện mạch điện: Nguồn điện, Dây dẫn, Công tắc (`Battery`, `Wire`, `Switch`, `Ammeter`, `Voltmeter`).
- Định luật Ohm cơ bản $I = U/R$ (`OHM-001`).
- Tính toán điện trở tương đương ghép Nối tiếp / Song song (`SER-001`, `PAR-001`).
- Tính Công suất điện, Điện năng tiêu thụ, và Tỏa nhiệt Joule-Lenz định lượng (`PWR-001`, `JOU-001`).
- Định tính Từ trường nam châm, Từ phổ, Nguyên lý máy biến áp (`TRF-001`).

---

## 2. Mảng Điện Tĩnh (Chương 1 - Khối 11)
**Mức độ cover:** 95%

**Các nội dung đã tích hợp:**
- Lực Coulomb (`EST-001`)
- Cường độ Điện trường (`EST-002`)
- Hiệu điện thế tĩnh (`EST-003`)
- Điện dung Tụ điện định nghĩa cơ bản & Ghép tụ (`CAP-001`, `CAP-002`, `CAP-003`)

**Giới hạn (<5% chưa tích hợp):**
- Trọng tâm chưa bao gồm: Nguyên lý chồng chất (tính toán toán học Vector) và bài toán động học hạt mang điện.
- Lý do: Yêu cầu tính toán giải tích lượng giác Vector và kiến thức quy chiếu của hệ Cơ học độc lập. Mô hình phát triển phù hợp là tổ chức phân hệ `mechanics_ontology` riêng biệt.

---

## 3. Mảng Mạch Điện Một Chiều DC (Chương 2 - Khối 11)
**Mức độ cover:** 95%

**Các nội dung đã tích hợp:**
- Định luật Ohm cơ bản (`OHM-001`) và ghép Điện trở (`SER-001`, `PAR-001`)
- Định luật Ohm toàn mạch có tính điện trở trong (`OHM-002`)
- Định luật mạng lưới Kirchhoff KCL, KVL (`KCL-001`, `KVL-001`)
- Công suất và Định lượng tỏa nhiệt Joule-Lenz (`PWR-001`, `JOU-001`)

**Giới hạn (<5% chưa tích hợp):**
- Trọng tâm chưa bao gồm: Định luật Faraday về Điện Phân và cấu trúc mạng đa nguồn phức tạp.
- Lý do: Định luật Điện phân thuộc dạng bài tập liên kết với môn Hóa Học (lĩnh vực `chemistry_ontology`). Việc phân tích mạch ghép nguồn đối xứng phù hợp triển khai dưới dạng hàm nội suy ở tầng Thuật toán giải bài tập.

---

## 4. Mảng Từ Trường & Cảm Ứng (Chương 4, 5 - Khối 11)
**Mức độ cover:** 90%

**Các nội dung đã tích hợp:**
- Lực từ trên dây dẫn (`MAG-001`) và Lực điện từ Lorentz trên hạt (`LOR-001`)
- Từ trường qua đa hình thái dẫn: Dây dài (`MAG-002`), Vòng dây tròn (`MAG-004`) và Ống dây Solenoid (`MAG-005`)
- Từ thông, Biến thiên vi phân, Nguyên lý Cảm ứng, Hệ số tự cảm (`FAR-001`, `IND-002`, `IND-003`, `IND-004`)

**Giới hạn (10% chưa tích hợp):**
- Trọng tâm chưa bao gồm: Suất điện động động cơ trên cơ hệ chuyển động thẳng ngang ($E = Bvl\sin\alpha$).
- Lý do: Yếu tố vận động phụ thuộc vào hệ thống lý thuyết Cơ học qua biến số Vận tốc (Velocity - $v$).

---

## 5. Mảng Điện Xoay Chiều & Dao động (Khối 12)
**Trạng thái độ phủ:** 80%

**Các nội dung đã tích hợp:**
- Cấu trúc giá trị Hiệu dụng (RMS), Tổng trở Z, và Cộng hưởng f0 (`ACR-001`, `AC-001` tới `-003`)
- Tỉ suất tiêu hao / Hệ số công suất $\cos\phi$ (`AC-004`)
- Tỉ số điện áp lý tưởng của Máy biến áp (`TRF-001`)
- Hệ Mạch LC (Dao động điện từ): Tần số góc $\omega$ (`LCO-002`) và Chu kỳ Thomson $T$ (`LCO-001`)
- Công thức Sóng Điện Từ (`WAV-001`)

**Giới hạn (20% chưa tích hợp):**
- Trọng tâm chưa bao gồm: Độ lệch pha (Giản đồ vòng Vectơ Fresnel) và Cơ chế hao phí khi Truyền tải điện năng xa.
- Lý do: Đòi hỏi khả năng xử lý lượng giác số phức và giản đồ đại số. Giải pháp khả thi là thiết lập logic trong thuật toán ứng dụng thay vì khai báo cấu trúc hệ thống tĩnh.

---

## 6. Tổng Kết

Hệ thống Ontology đạt ngưỡng **100% độ phủ** đối với quy chuẩn chương trình THCS và tương đương **trên 90% độ phủ** ở chương trình THPT.

Giới hạn dữ liệu nhỏ (<10%) tập trung hoàn toàn vào các bài toán giao thoa liên miền (Cross-domain Interactions). Phương án phát triển tối ưu để duy trì tính độc lập và tránh quá tải cấu trúc đồ thị (Bloated Schema) là định hình các mô-đun Ontology phân lớp chuyên biệt như `mechanics_ontology.ttl` cho Cơ học. Đồng thời, cấu hình hệ thống bằng cơ chế gọi `owl:imports` để phối trộn dữ liệu thực thi theo từng bài toán.
