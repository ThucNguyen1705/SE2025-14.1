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
## Pipeline (Quy trình kỹ thuật)

```text
 ┌───────────────┐
│   Dataset     │
│ (Images +     │
│  Captions)    │
└───────┬───────┘
        │
        ▼
┌────────────────────┐
│  Data Preprocessing│
│  & Captioning      │
│  (BLIP-2)          │
└───────┬────────────┘
        │
        ▼
┌────────────────────┐
│  SDXL + LoRA       │
│  Fine-tuning       │
└───────┬────────────┘
        │
        ▼
┌────────────────────┐
│  Image Generation  │
│  (Oil Painting)   │
└───────┬────────────┘
        │
        ▼
┌────────────────────┐
│  Web Demo          │
└────────────────────┘
```  
---
## Dataset 

### Tổng quan dataset

Bộ dữ liệu huấn luyện được xây dựng nhằm phục vụ đồng thời hai mục tiêu: học **phong cách tranh sơn dầu** và học **ngữ nghĩa phong cảnh Việt Nam**. Dataset bao gồm hai nhóm dữ liệu chính:

- **Ảnh sinh bởi AI**: được sử dụng để định hướng phong cách, giúp mô hình nhận diện và học các đặc trưng thị giác của tranh sơn dầu như nét cọ, texture và bảng màu.
- **Ảnh thực tế phong cảnh Việt Nam**: được sử dụng để cung cấp thông tin ngữ nghĩa và bố cục, bao gồm các danh lam thắng cảnh và địa danh trên khắp 63 tỉnh thành Việt Nam.

Tổng số ảnh sử dụng cho huấn luyện là khoảng **1.300 ảnh**, trong đó khoảng **100 ảnh AI-generated** và **1.200 ảnh thực tế**.

* **Link dữ liệu:** [Truy cập Kaggle Dataset](https://www.kaggle.com/datasets/nguyendangthuc11/data-final)

### Tiền xử lý dữ liệu

Sau khi thu thập, dữ liệu ảnh được đưa qua các bước tiền xử lý nhằm đảm bảo tính nhất quán và chất lượng cho quá trình huấn luyện:

- Chuẩn hóa kích thước ảnh về cùng độ phân giải
- Tiền xử lý riêng đối với ảnh AI-generated để đảm bảo sự đồng nhất về phong cách tranh sơn dầu
- Lọc bỏ các ảnh có chất lượng thấp hoặc không phù hợp
- Chuẩn hóa định dạng dữ liệu đầu vào tương thích với pipeline huấn luyện Stable Diffusion


### Gán nhãn (Captioning)

Mỗi ảnh trong dataset được gán một caption văn bản để phục vụ huấn luyện theo cơ chế text-to-image:

- Sử dụng mô hình **BLIP-2** để tự động sinh caption cho ảnh
- Caption tập trung mô tả cả **nội dung phong cảnh** và **đặc trưng nghệ thuật** liên quan đến tranh sơn dầu
- Các caption được kiểm soát và chỉnh sửa ở mức cơ bản nhằm giảm nhiễu và đảm bảo phù hợp với mục tiêu huấn luyện

## 📊 Thống kê Dữ liệu (Analytics)

Dưới đây là các biểu đồ phân tích sự phân bố của dữ liệu hình ảnh và chú thích (caption) trong tập dữ liệu.

### 1. Phân bố theo Cảnh quan và Vùng miền
<p align="center">
  <img src="analytics data/analytics_canh_quan.png" width="48%" alt="Thống kê Cảnh quan" style="margin-right: 2%;" />
  <img src="analytics data/analytics_vung_mien.png" width="48%" alt="Thống kê Vùng miền" />
</p>
<p align="center">
  <i>(Trái: Số lượng ảnh theo loại cảnh quan được phân loại tự động. Phải: Sự phân bố ảnh theo các vùng miền địa lý Việt Nam.)</i>
</p>

<br>

### 2. Phân bố độ dài chú thích (Caption Length)
<p align="center">
  <img src="analytics data/length_token.png" width="90%" alt="Phân bố độ dài token" style="border: 1px solid #ddd; border-radius: 8px; padding: 10px;" />
</p>
<p align="center">
  <i>(Biểu đồ histogram thể hiện tần suất số lượng token (độ dài từ) trong các câu mô tả ảnh. Đa số chú thích có độ dài từ 10 đến 30 token.)</i>
</p>

## Training 

### Lựa chọn mô hình nền

Dự án sử dụng **Stable Diffusion XL (SDXL)** làm mô hình nền cho quá trình fine-tune. Việc lựa chọn SDXL xuất phát từ các lý do chính sau:

- SDXL có khả năng biểu diễn **chi tiết không gian và bố cục** tốt hơn so với các phiên bản Stable Diffusion trước, phù hợp với bài toán sinh ảnh phong cảnh.
- Chất lượng hình ảnh đầu ra cao hơn, đặc biệt ở các cảnh có chiều sâu, ánh sáng phức tạp và nhiều thành phần thị giác.
- Khả năng tổng quát tốt trên các prompt dài và mô tả giàu ngữ nghĩa, bao gồm mô tả bằng tiếng Việt.

Những đặc điểm này giúp SDXL trở thành lựa chọn phù hợp để học đồng thời **phong cách tranh sơn dầu** và **nội dung phong cảnh Việt Nam**.


### Phương pháp fine-tune

Mô hình được fine-tune bằng phương pháp **LoRA (Low-Rank Adaptation)** thay vì huấn luyện lại toàn bộ mô hình, nhằm đạt được sự cân bằng giữa hiệu quả và chi phí huấn luyện.

Các lý do chính để lựa chọn LoRA bao gồm:

- Giảm đáng kể số lượng tham số cần huấn luyện, phù hợp với quy mô dataset và tài nguyên tính toán.
- Giữ nguyên trọng số gốc của mô hình nền, giúp hạn chế hiện tượng mất khả năng tổng quát.
- Dễ dàng lưu trữ, chia sẻ và triển khai mô hình sau khi huấn luyện.
- Cho phép tiếp tục fine-tune hoặc kết hợp nhiều phong cách trong các giai đoạn sau.


### Cấu hình huấn luyện

Các thông số huấn luyện chi tiết (learning rate, batch size, số bước huấn luyện, LoRA rank, v.v.) sẽ được cập nhật sau khi hoàn tất quá trình thử nghiệm và đánh giá.
# 🖥️ Phần cứng & Môi trường
* **GPU:** NVIDIA A100 (40GB VRAM)
* **Framework:** PyTorch 2.1 + CUDA 11.8
* **Precision:** `bf16` (Brain Float 16) - Giúp giảm bộ nhớ mà không mất độ chính xác.

# 📊 Hyperparameters
* **Epochs:** `3`
* **Batch Size:** `4` (per device)
* **Gradient Accumulation:** `4` (Effective batch size = 16)
* **Learning Rate:** `2e-4`
* **LR Scheduler:** `Cosine` (với 100 warmup steps)
* **Optimizer:** `AdamW (8-bit)`

# 🛠️ Cấu hình LoRA (Adapter)
* **Rank (r):** `16`
* **Alpha:** `32` (Scaling factor = 2x Rank)
* **Dropout:** `0.05`
* **Target Modules:** `q_proj`, `v_proj`, `k_proj`, `o_proj`
* **Link checkpoint Huấn :** [Truy cập Kaggle Model]([https://www.kaggle.com/datasets/nguyendangthuc11/data-final](https://www.kaggle.com/models/nguyendangthuc11/check-point-stablediffusion))

### Hướng dẫn setup và chạy web
Để chạy dự án, bạn cần mở 2 cửa sổ Terminal: một cho Backend và một cho Frontend.

Bước 1: Di chuyển vào thư mục backend**
cd backend
Bước 2: Tạo và kích hoạt môi trường ảo

Bash

# Tạo môi trường (Chỉ chạy 1 lần duy nhất)
python -m venv .venv

# Kích hoạt môi trường (Bắt buộc mỗi lần chạy)
.\.venv\Scripts\activate
(Khi thấy (.venv) màu xanh ở đầu dòng là thành công)

Bước 3: Cài đặt thư viện (Chạy lần lượt)

Bash

# 1. Cài PyTorch hỗ trợ GPU (Quan trọng: phải đúng phiên bản CUDA)
pip install torch torchvision torchaudio --index-url [https://download.pytorch.org/whl/cu121](https://download.pytorch.org/whl/cu121)

# 2. Cài các thư viện xử lý AI và Web
pip install fastapi uvicorn requests python-multipart deep-translator diffusers transformers accelerate safetensors peft
Bước 4: Khởi động Server

Bash

uvicorn main:app --reload --host 127.0.0.1 --port 8000
Server sẽ chạy tại: http://127.0.0.1:8000

Phần 2: Frontend (Giao diện React)
Bước 1: Di chuyển vào thư mục frontend (Mở terminal mới)

Bash

cd frontend
Bước 2: Cài đặt thư viện Node

Bash

npm install
Bước 3: Khởi động Web

Bash

npm run dev



## Demo


https://github.com/user-attachments/assets/ef60f087-2df9-48d5-9b85-a73e6d1a1f8b


