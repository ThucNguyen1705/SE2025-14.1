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

## Overview 

Vietnamese Oil Painting Generator là dự án sinh ảnh Text-to-Image dựa trên mô hình Stable Diffusion, được fine-tune bằng phương pháp LoRA, với mục tiêu tạo ra các hình ảnh mang phong cách tranh sơn dầu gắn liền với phong cảnh, địa danh và không gian văn hóa Việt Nam.

Dự án được xây dựng từ nhận định rằng các mô hình sinh ảnh phổ biến hiện nay tuy có khả năng tạo ảnh nghệ thuật tốt, nhưng thường chưa thể hiện rõ bản sắc thị giác của Việt Nam, đặc biệt trong các phong cách hội họa truyền thống như tranh sơn dầu. Do đó, dự án tập trung vào việc giúp mô hình đồng thời học được:

- Phong cách nghệ thuật (nét cọ, texture, màu sắc đặc trưng của tranh sơn dầu)

- Ngữ nghĩa nội dung (bố cục, cảnh quan và đặc trưng không gian Việt Nam)

Mô hình được huấn luyện trên bộ dữ liệu kết hợp giữa ảnh sinh bởi AI (để định hình phong cách) và ảnh thực tế phong cảnh Việt Nam (để học nội dung), từ đó đạt được khả năng sinh ảnh nhất quán về phong cách nhưng đa dạng về bối cảnh.

*Kết quả của dự án là một mô hình fine-tune nhẹ, dễ triển khai, có khả năng sinh ảnh từ mô tả văn bản tiếng Việt, phục vụ cho mục đích nghiên cứu, trình diễn demo và mở rộng sang các ứng dụng sáng tạo nội dung trong tương lai.*
---

## Goals 

Phong cách hình ảnh mà mô hình hướng tới là tranh sơn dầu mang tính hội họa, trong đó nét cọ được thể hiện rõ ràng với texture đặc trưng của sơn dầu, màu sắc hài hòa thiên về tông ấm và ánh sáng mang tính cảm xúc thay vì tái hiện chân thực như ảnh chụp. Chi tiết trong ảnh được giản lược có chủ đích nhằm nhấn mạnh bố cục tổng thể và cảm giác không gian, cho phép sai lệch nhỏ về hình học để giữ tính nghệ thuật. Phong cách này được duy trì nhất quán giữa các ảnh sinh ra, ngay cả khi bối cảnh thay đổi, đồng thời được kết hợp chặt chẽ với nội dung phong cảnh và không gian văn hóa Việt Nam nhằm tạo ra các tác phẩm tranh sơn dầu mang bản sắc Việt.

---

## Objectives 

- Xây dựng bộ dữ liệu huấn luyện có định hướng rõ ràng, kết hợp giữa ảnh sinh bởi AI nhằm giúp mô hình học phong cách tranh sơn dầu và ảnh thực tế phong cảnh Việt Nam nhằm cung cấp ngữ nghĩa nội dung và bố cục không gian.
- Thiết kế và triển khai pipeline tiền xử lý, gán nhãn và huấn luyện nhằm fine-tune Stable Diffusion bằng phương pháp LoRA, đảm bảo tính nhất quán phong cách và khả năng tổng quát trên nhiều bối cảnh khác nhau.
- Phát triển hệ thống sinh ảnh từ mô tả văn bản tiếng Việt và triển khai mô hình dưới dạng giao diện web demo để phục vụ đánh giá định tính và trình diễn kết quả.

---


## Scope 

Dự án tập trung vào bài toán sinh ảnh Text-to-Image với phong cách tranh sơn dầu, trong đó nội dung chính là phong cảnh, địa danh và không gian văn hóa Việt Nam. Phạm vi triển khai giới hạn ở việc fine-tune mô hình Stable Diffusion bằng phương pháp LoRA nhằm đảm bảo hiệu quả huấn luyện và khả năng triển khai, không thực hiện full fine-tune toàn bộ mô hình gốc. Dự án không hướng tới các bài toán sinh ảnh chân dung hoặc tái hiện khuôn mặt người, mà tập trung vào việc duy trì tính nhất quán phong cách và khả năng tổng quát của mô hình trên nhiều bối cảnh phong cảnh khác nhau.


---
## Dataset (Dữ liệu)

### 1. Tổng quan dataset

Bộ dữ liệu huấn luyện được xây dựng nhằm phục vụ đồng thời hai mục tiêu: học **phong cách tranh sơn dầu** và học **ngữ nghĩa phong cảnh Việt Nam**. Dataset bao gồm hai nhóm dữ liệu chính:

- **Ảnh sinh bởi AI**: được sử dụng để định hướng phong cách, giúp mô hình nhận diện và học các đặc trưng thị giác của tranh sơn dầu như nét cọ, texture và bảng màu.
- **Ảnh thực tế phong cảnh Việt Nam**: được sử dụng để cung cấp thông tin ngữ nghĩa và bố cục, bao gồm các danh lam thắng cảnh và địa danh trên khắp 63 tỉnh thành Việt Nam.

Tổng số ảnh sử dụng cho huấn luyện là khoảng **1.300 ảnh**, trong đó khoảng **100 ảnh AI-generated** và **1.200 ảnh thực tế**.

---

### 2. Tiền xử lý dữ liệu

Sau khi thu thập, dữ liệu ảnh được đưa qua các bước tiền xử lý nhằm đảm bảo tính nhất quán và chất lượng cho quá trình huấn luyện:

- Chuẩn hóa kích thước ảnh về cùng độ phân giải
- Tiền xử lý riêng đối với ảnh AI-generated để đảm bảo sự đồng nhất về phong cách tranh sơn dầu
- Lọc bỏ các ảnh có chất lượng thấp hoặc không phù hợp
- Chuẩn hóa định dạng dữ liệu đầu vào tương thích với pipeline huấn luyện Stable Diffusion

---

### 3. Gán nhãn (Captioning)

Mỗi ảnh trong dataset được gán một caption văn bản để phục vụ huấn luyện theo cơ chế text-to-image:

- Sử dụng mô hình **BLIP-2** để tự động sinh caption cho ảnh
- Caption tập trung mô tả cả **nội dung phong cảnh** và **đặc trưng nghệ thuật** liên quan đến tranh sơn dầu
- Các caption được kiểm soát và chỉnh sửa ở mức cơ bản nhằm giảm nhiễu và đảm bảo phù hợp với mục tiêu huấn luyện

---


## Methodology 

Quy trình tổng thể của dự án bao gồm:

1. Thu thập dữ liệu (ảnh AI sinh + ảnh thực tế Việt Nam)
2. Tiền xử lý và chuẩn hóa dữ liệu
3. Gán nhãn tự động bằng BLIP-2
4. Thiết lập môi trường huấn luyện
5. Fine-tune Stable Diffusion bằng LoRA
6. Sinh ảnh và đánh giá kết quả định tính

---

## Training 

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

