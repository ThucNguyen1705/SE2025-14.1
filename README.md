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

Mô hình được huấn luyện để sinh ảnh từ **mô tả văn bản tiếng Việt**, phục vụ các mục đích nghiên cứu, sáng tạo nội dung và minh họa nghệ thuật.

---

## Goals (Mục tiêu)

- Học được đặc trưng thị giác của tranh sơn dầu (nét cọ, texture, bảng màu)
- Duy trì tính nhất quán phong cách trên nhiều bối cảnh khác nhau
- Biểu diễn chính xác nội dung phong cảnh và địa danh Việt Nam
- Xây dựng mô hình fine-tune nhẹ, hiệu quả bằng LoRA
- Đảm bảo pipeline huấn luyện có thể mở rộng và tái sử dụng

---

## Objectives (Mục tiêu cụ thể)

- Thu thập bộ dữ liệu kết hợp ảnh AI sinh và ảnh thực tế
- Chuẩn hóa và tiền xử lý dữ liệu ảnh
- Gán nhãn (caption) tự động cho ảnh
- Thiết lập môi trường huấn luyện
- Fine-tune Stable Diffusion bằng LoRA
- Đánh giá kết quả sinh ảnh theo hướng định tính

---

## Scope (Phạm vi)

- Bài toán: Text-to-Image
- Miền nội dung: phong cảnh, địa danh, môi trường Việt Nam
- Phong cách: tranh sơn dầu
- Không tập trung vào ảnh chân dung hoặc khuôn mặt người
- Không thực hiện full fine-tune toàn bộ mô hình gốc

---

## Dataset / Inputs (Dữ liệu đầu vào)

Dữ liệu huấn luyện được xây dựng theo **hai nhóm mục tiêu rõ ràng**:

### 1. Ảnh sinh bởi AI (AI-generated images)
- Mục đích: cung cấp **thông tin về phong cách tranh sơn dầu**
- Số lượng: ~100 ảnh
- Nội dung: tranh sơn dầu phong cảnh
- Vai trò: giúp mô hình nhận diện texture, nét cọ và bảng màu đặc trưng

### 2. Ảnh thực tế phong cảnh Việt Nam
- Mục đích: cung cấp **thông tin ngữ nghĩa và bố cục**
- Số lượng: ~1.200 ảnh
- Nội dung: danh lam thắng cảnh, địa danh, môi trường tự nhiên trên khắp **63 tỉnh thành Việt Nam**
- Vai trò: giúp mô hình học đặc trưng không gian và bối cảnh Việt Nam

➡️ **Tổng số ảnh sử dụng để huấn luyện: ~1.300 ảnh**

---

## Data Processing (Tiền xử lý dữ liệu)

Quy trình tiền xử lý được thiết kế nhằm đảm bảo **tính nhất quán về phong cách và chất lượng dữ liệu**:

- Chuẩn hóa kích thước ảnh về cùng độ phân giải
- Tiền xử lý riêng đối với ảnh AI-generated để đảm bảo sự đồng nhất về phong cách sơn dầu
- Lọc bỏ ảnh nhiễu hoặc chất lượng thấp
- Chuẩn hóa định dạng ảnh phù hợp với pipeline huấn luyện Stable Diffusion

---

## Labeling / Captioning (Gán nhãn)

- Mỗi ảnh được gán một caption văn bản
- Sử dụng mô hình **BLIP-2** để tự động sinh caption
- Caption tập trung mô tả:
  - Nội dung phong cảnh, địa danh
  - Các yếu tố nghệ thuật liên quan đến tranh sơn dầu
- Caption được kiểm soát và chỉnh sửa ở mức cơ bản nhằm phù hợp với mục tiêu huấn luyện

---

## Methodology (Phương pháp)

Quy trình tổng thể của dự án bao gồm:

1. Thu thập dữ liệu (ảnh AI sinh + ảnh thực tế Việt Nam)
2. Tiền xử lý và chuẩn hóa dữ liệu
3. Gán nhãn tự động bằng BLIP-2
4. Thiết lập môi trường huấn luyện
5. Fine-tune Stable Diffusion bằng LoRA
6. Sinh ảnh và đánh giá kết quả định tính

---

## Training (Huấn luyện)

- Phương pháp fine-tune: **LoRA (Low-Rank Adaptation)**
- Framework: Stable Diffusion

### Training Configuration
*(Thông số chi tiết sẽ được cập nhật sau)*

- Learning rate: TBD  
- Batch size: TBD  
- Số bước / epochs: TBD  
- LoRA rank: TBD  

### Evaluation Metrics
*(Các metric đánh giá sẽ được bổ sung trong giai đoạn tiếp theo)*

---

## Results & Analysis (Kết quả và phân tích)

Các kết quả sinh ảnh cho thấy:

- **Phong cách tranh sơn dầu được học một cách nhất quán**:
  - Nét cọ rõ, dày và có chiều sâu
  - Texture bề mặt tranh ổn định giữa các ảnh
  - Màu sắc mang tính hội họa, không mang cảm giác ảnh chụp

- **Khả năng tổng quát tốt trên nhiều bối cảnh**:
  - Phong cảnh nông thôn, làng quê
  - Ruộng bậc thang, sông nước, núi đá vôi
  - Không gian văn hóa và sinh hoạt Việt Nam

- **Giữ ngữ nghĩa tốt so với prompt đầu vào**:
  - Bố cục tiền cảnh – trung cảnh – hậu cảnh rõ ràng
  - Các yếu tố đặc trưng Việt Nam được thể hiện chính xác

---

## Milestones / Roadmap (Lộ trình)

- [x] Thu thập dữ liệu
- [x] Tiền xử lý dữ liệu
- [x] Gán nhãn ảnh
- [x] Fine-tune LoRA ban đầu
- [ ] Tinh chỉnh siêu tham số
- [ ] Đánh giá bằng metric
- [ ] Hoàn thiện demo và tài liệu

---

## Usage (Sử dụng)

Ví dụ prompt:

