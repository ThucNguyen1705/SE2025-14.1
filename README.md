# Vietnamese Oil Painting Generator

<p align="center">
  <img src="assets/demo_1.png" width="45%" />
  <img src="assets/demo_2.png" width="45%" />
</p>
<p align="center">
  <img src="assets/demo_3.png" width="45%" />
  <img src="assets/demo_4.png" width="45%" />
</p>

> **Hình ảnh demo** được sinh bởi mô hình sau khi fine-tune.  
> Các kết quả thể hiện phong cách tranh sơn dầu nhất quán trên nhiều bối cảnh phong cảnh và địa danh Việt Nam.

---

## Overview (Tổng quan)

Vietnamese Oil Painting Generator là dự án sinh ảnh **Text-to-Image** dựa trên Stable Diffusion, được fine-tune bằng phương pháp **LoRA**, nhằm tạo ra các hình ảnh **phong cách tranh sơn dầu** lấy cảm hứng từ **phong cảnh, địa danh và không gian văn hóa Việt Nam**.

Dự án hướng tới việc giải quyết đồng thời hai bài toán:
1. Giúp mô hình học được **phong cách hội họa tranh sơn dầu**
2. Giữ được **ngữ nghĩa và đặc trưng thị giác của phong cảnh Việt Nam**

Mô hình được huấn luyện để sinh ảnh từ **mô tả văn bản tiếng Việt**, phục vụ nghiên cứu và trình diễn demo.

---

## Goals (Mục tiêu)

- Học được đặc trưng thị giác của tranh sơn dầu (nét cọ, texture, bảng màu)
- Duy trì tính nhất quán phong cách trên nhiều bối cảnh khác nhau
- Biểu diễn chính xác nội dung phong cảnh và địa danh Việt Nam
- Fine-tune mô hình nhẹ, hiệu quả bằng LoRA
- Triển khai mô hình trên giao diện web demo để người dùng tương tác

---

## Objectives (Mục tiêu cụ thể)

- Thu thập bộ dữ liệu kết hợp ảnh AI sinh và ảnh thực tế
- Chuẩn hóa và tiền xử lý dữ liệu ảnh
- Gán nhãn (caption) tự động cho ảnh
- Thiết lập môi trường huấn luyện
- Fine-tune Stable Diffusion bằng LoRA
- Triển khai mô hình lên giao diện web demo
- Đánh giá kết quả sinh ảnh theo hướng định tính

---

## Scope (Phạm vi)

- Bài toán: Text-to-Image
- Miền nội dung: phong cảnh, địa danh, môi trường Việt Nam
- Phong cách: tranh sơn dầu
- Không tập trung vào ảnh chân dung
- Không thực hiện full fine-tune toàn bộ mô hình

---

## Dataset / Inputs (Dữ liệu đầu vào)

Dữ liệu huấn luyện gồm hai nhóm chính:

### 1. Ảnh sinh bởi AI
- Mục đích: cung cấp thông tin về phong cách tranh sơn dầu
- Số lượng: ~100 ảnh
- Vai trò: học texture, nét cọ và bảng màu

### 2. Ảnh thực tế phong cảnh Việt Nam
- Mục đích: cung cấp ngữ nghĩa và bố cục
- Số lượng: ~1.200 ảnh
- Nội dung: danh lam thắng cảnh tại **63 tỉnh thành Việt Nam**

➡️ Tổng số ảnh huấn luyện: **~1.300 ảnh**

---

## Data Processing (Tiền xử lý dữ liệu)

- Chuẩn hóa kích thước ảnh
- Tiền xử lý riêng ảnh AI-generated để thống nhất phong cách
- Lọc ảnh chất lượng thấp
- Chuẩn hóa dữ liệu đầu vào cho Stable Diffusion

---

## Labeling / Captioning (Gán nhãn)

- Gán caption văn bản cho từng ảnh
- Sử dụng **BLIP-2** để tự động sinh caption
- Caption mô tả:
  - Nội dung phong cảnh
  - Đặc trưng tranh sơn dầu
- Caption được kiểm soát ở mức cơ bản

---

## Methodology (Phương pháp)

1. Thu thập dữ liệu
2. Tiền xử lý và chuẩn hóa ảnh
3. Gán nhãn bằng BLIP-2
4. Thiết lập môi trường huấn luyện
5. Fine-tune Stable Diffusion bằng LoRA
6. Triển khai mô hình lên web demo
7. Đánh giá kết quả định tính

---

## Training (Huấn luyện)

- Phương pháp: **LoRA (Low-Rank Adaptation)**
- Framework: Stable Diffusion

### Training Configuration
*(Sẽ cập nhật sau)*

- Learning rate: TBD  
- Batch size: TBD  
- Steps / epochs: TBD  
- LoRA rank: TBD  

### Evaluation Metrics
*(Sẽ bổ sung sau)*

---

## Web Demo (Triển khai giao diện web)

Mô hình sau khi fine-tune được triển khai dưới dạng **giao diện web demo**, cho phép người dùng tương tác trực tiếp.

### Chức năng chính
- Nhập **prompt văn bản** (hỗ trợ tiếng Việt)
- Tùy chỉnh một số tham số sinh ảnh cơ bản
- Hiển thị kết quả sinh ảnh theo thời gian thực
- Lưu và tải ảnh kết quả

### Mục đích của web demo
- Trình diễn trực quan khả năng của mô hình
- Hỗ trợ đánh giá định tính
- Tạo nền tảng mở rộng cho ứng dụng thực tế

> 📌 *Có thể bổ sung link demo hoặc ảnh chụp giao diện web tại đây trong các phiên bản sau.*

---

## Results & Analysis (Kết quả và phân tích)

Kết quả sinh ảnh cho thấy:

- Phong cách tranh sơn dầu **ổn định và nhất quán**
- Giữ tốt ngữ nghĩa phong cảnh Việt Nam
- Tổng quát tốt trên nhiều bối cảnh khác nhau
- Pipeline huấn luyện và inference hoạt động ổn định

---

## Milestones / Roadmap (Lộ trình)

- [x] Thu thập dữ liệu
- [x] Tiền xử lý dữ liệu
- [x] Gán nhãn ảnh
- [x] Fine-tune LoRA
- [x] Triển khai web demo
- [ ] Tinh chỉnh siêu tham số
- [ ] Đánh giá bằng metric
- [ ] Hoàn thiện tài liệu

---

## Usage (Sử dụng)

Ví dụ prompt:

