# Thiết Kế Ontology Cốt Lõi

Tài liệu này mô tả kiến trúc ontology cho **Module C** theo phạm vi của repo hiện tại. Mục tiêu là tạo một lớp tri thức có thể vận hành trực tiếp cho hệ thống giải bài toán Vật lý bằng hình ảnh và văn bản.

## 1. Mục Tiêu Thiết Kế

Ontology phải đáp ứng bốn yêu cầu:

1. Biểu diễn được khái niệm vật lý một cách nhất quán.
2. Biểu diễn được topology mạch điện và các thực thể điện từ.
3. Mã hóa được luật vật lý dưới dạng có thể truy vết.
4. Cung cấp lớp ràng buộc để hạn chế suy luận sai.

## 2. Phạm Vi Kiến Thức

Ontology cần bao phủ tối thiểu các miền sau:

- Điện học tĩnh
- Dòng điện không đổi và mạch điện
- Từ học cơ bản
- Cảm ứng điện từ
- Dòng điện xoay chiều và mạch RLC cơ bản
- Sóng điện từ ở mức phổ thông

## 3. Cấu Trúc Khái Niệm

### 3.1 Phân cấp lớp

```text
PhysicsEntity
├── ElectromagneticSystem
│   ├── ElectrostaticSystem
│   ├── DCCircuitSystem
│   ├── MagneticSystem
│   ├── ElectromagneticInductionSystem
│   ├── ACCircuitSystem
│   └── LCOscillatorCircuit
├── CircuitElement
│   ├── PassiveComponent
│   │   ├── Resistor
│   │   └── Bulb
│   ├── ActiveComponent
│   │   └── Battery
│   └── MeasurementDevice
│       ├── Ammeter
│       └── Voltmeter
├── TopologicalEntity
│   ├── Terminal
│   ├── ElectricalNode
│   ├── Branch
│   └── Loop
├── PhysicalQuantity
└── PhysicsLaw
```

### 3.2 Lớp bắt buộc bổ sung

- `MagneticField`
- `MagneticFlux`
- `InducedEMF`
- `Capacitor`
- `Inductor`
- `Transformer`
- `ACSystem`
- `GivenFact`
- `TargetQuantity`
- `EvidenceEntity`
- `InternalResistance`
- `PowerFactor`
- `NumberOfTurns`
- `PhaseAngle`
- `AngularFrequency`

## 4. Thuộc Tính Cốt Lõi

### 4.1 Object Properties

- `hasTerminal`
- `connectedToNode`
- `inSeriesWith`
- `inParallelWith`
- `belongsToBranch`
- `belongsToLoop`
- `hasGivenValue`
- `asksFor`
- `measuresQuantity`
- `supportedBy`
- `extractedFrom`
- `alignedWith`
- `usesLaw`

### 4.2 Data Properties

- `canonicalLabel`
- `symbol`
- `numericValue`
- `unit`
- `siValue`
- `siUnit`
- `confidenceScore`
- `dimension`
- `state`
- `ruleId`
- `sourceType`

## 5. Luật Vật Lý

Luật nên được lưu dưới dạng catalog có định danh rõ ràng:

- Ohm
- Ghép nối tiếp và song song
- KCL
- KVL
- Công suất điện
- Năng lượng điện
- Từ thông
- Faraday-Lenz
- Lực Lorentz và Từ trường từ đa hình thái (thẳng, vòng, ống)
- Định luật Ohm toàn mạch (Có tính nội trở r)
- Cảm kháng, dung kháng, tổng trở
- Giá trị hiệu dụng, Pha và Hệ số công suất
- Dao động mạch LC (Tần số góc, Chu kỳ Thomson)
- Bước sóng điện từ

## 6. Ràng Buộc

Ontology phải có lớp ràng buộc riêng để kiểm tra:

- số lượng terminal của phần tử mạch
- tính hợp lệ của unit
- tính nhất quán dimension
- tính hợp lệ của topology
- tính hợp lệ giữa quan hệ ảnh và quan hệ vật lý

## 7. Dạng Đầu Ra Chuẩn

Repo này sử dụng ba dạng artefact:

| Artefact | Format | Mục đích |
|---|---|---|
| Ontology schema | OWL/RDF Turtle | Schema chính thức |
| Runtime context | JSON-LD | Dùng ở runtime |
| Constraint spec | SHACL | Kiểm tra hợp lệ |

## 8. Tiêu Chuẩn Đánh Giá

Ontology được xem là đạt nếu:

- biểu diễn được mạch nối tiếp, song song và hỗn hợp
- biểu diễn được các đại lượng và đơn vị vật lý
- biểu diễn được luật cốt lõi của điện học và từ học
- cho phép truy vết suy luận
- hỗ trợ kiểm soát hallucination của LLM
