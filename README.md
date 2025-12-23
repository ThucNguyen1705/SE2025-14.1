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

Vietnamese Oil Painting Generator là dự án sinh ảnh Text-to-Image dựa trên mô hình Stable Diffusion, được fine-tune bằng phương pháp LoRA, với mục tiêu tạo ra các hình ảnh mang phong cách tranh sơn dầu gắn liền với phong cảnh, địa danh và không gian văn hóa Việt Nam.

Dự án được xây dựng từ nhận định rằng các mô hình sinh ảnh phổ biến hiện nay tuy có khả năng tạo ảnh nghệ thuật tốt, nhưng thường chưa thể hiện rõ bản sắc thị giác của Việt Nam, đặc biệt trong các phong cách hội họa truyền thống như tranh sơn dầu. Do đó, dự án tập trung vào việc giúp mô hình đồng thời học được:

Phong cách nghệ thuật (nét cọ, texture, màu sắc đặc trưng của tranh sơn dầu)

Ngữ nghĩa nội dung (bố cục, cảnh quan và đặc trưng không gian Việt Nam)

Mô hình được huấn luyện trên bộ dữ liệu kết hợp giữa ảnh sinh bởi AI (để định hình phong cách) và ảnh thực tế phong cảnh Việt Nam (để học nội dung), từ đó đạt được khả năng sinh ảnh nhất quán về phong cách nhưng đa dạng về bối cảnh.

*Kết quả của dự án là một mô hình fine-tune nhẹ, dễ triển khai, có khả năng sinh ảnh từ mô tả văn bản tiếng Việt, phục vụ cho mục đích nghiên cứu, trình diễn demo và mở rộng sang các ứng dụng sáng tạo nội dung trong tương lai.*
---

## Goals (Mục tiêu)
Phong cách hình ảnh mà mô hình hướng tới là **tranh sơn dầu mang tính hội họa**, ưu tiên cảm xúc và biểu đạt nghệ thuật thay vì tái hiện chân thực tuyệt đối như ảnh chụp.

Các đặc trưng phong cách chính bao gồm:

### 1. Nét cọ và texture
- Nét cọ rõ ràng, có chiều hướng và độ dày đặc trưng
- Bề mặt tranh thể hiện **texture sơn dầu**, tạo cảm giác lớp sơn chồng lên nhau
- Tránh bề mặt quá mịn hoặc mang cảm giác “digital”

### 2. Màu sắc và ánh sáng
- Bảng màu hài hòa, thiên về tông ấm
- Màu sắc mang tính hội họa, không quá bão hòa
- Ánh sáng được xử lý theo hướng cảm xúc, không thuần vật lý như ảnh chụp

### 3. Mức độ giản lược và trừu tượng
- Chi tiết được giản lược có chủ đích
- Ưu tiên bố cục tổng thể và cảm giác không gian
- Cho phép sai lệch nhỏ về hình học để giữ tính nghệ thuật

### 4. Tính nhất quán phong cách
- Phong cách tranh sơn dầu được duy trì ổn định giữa các ảnh sinh ra
- Khi thay đổi bối cảnh (làng quê, núi rừng, sông nước…), phong cách không bị phá vỡ
- Hạn chế hiện tượng trôi style giữa các prompt khác nhau

### 5. Gắn kết phong cách với nội dung Việt Nam
- Phong cách hội họa được kết hợp chặt chẽ với:
  - Phong cảnh tự nhiên Việt Nam
  - Địa danh và không gian văn hóa đặc trưng
- Mục tiêu không chỉ là tạo tranh sơn dầu đẹp, mà là **tranh sơn dầu mang bản sắc Việt Nam**

Thông qua việc huấn luyện trên tập dữ liệu kết hợp giữa **ảnh sinh bởi AI (định hướng phong cách)** và **ảnh thực tế phong cảnh Việt Nam (định hướng nội dung)**, mô hình đạt được khả năng sinh ảnh **nhất quán về phong cách nhưng đa dạng về bối cảnh**.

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

### 1. Ảnh sinh bởi AI
- Mục đích: cung cấp thông tin về phong cách tranh sơn dầu
- Số lượng: 130 ảnh
- Vai trò: học texture, nét cọ và bảng màu

### 2. Ảnh thực tế phong cảnh Việt Nam
- Mục đích: cung cấp ngữ nghĩa và bố cục
- Số lượng: 1.306 ảnh
- Nội dung: danh lam thắng cảnh tại **Việt Nam** trên nhiều vùng miền, khu vực.

➡️ Tổng số ảnh huấn luyện: **1.436 ảnh**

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

