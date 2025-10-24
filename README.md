# SE2025-14.1 — Vietnamese Oil Painting Generator

> **Text-to-Image AI** — Tạo tranh sơn dầu nghệ thuật từ mô tả văn bản và ảnh thực tế, lấy cảm hứng từ cảnh quan và văn hóa Việt Nam.

---

![Project](https://via.placeholder.com/1200x200?text=SE2025-14.1+-+Vietnamese+Oil+Painting+Generator)

**Trạng thái:** 🔄 Trong tiến trình (Kế hoạch 5 tuần)

**Công nghệ chính:** Stable Diffusion · LoRA/DreamBooth · CLIP · Python · PyTorch · FastAPI/Flask · Docker

---

## Mục lục
1. [Tóm tắt dự án](#tóm-tắt-dự-án)
2. [Mục tiêu & Phạm vi](#mục-tiêu--phạm-vi)
3. [Kiến trúc hệ thống (tóm tắt)](#kiến-trúc-hệ-thống-tóm-tắt)
4. [Dữ liệu](#dữ-liệu)
5. [Mô hình & Quy trình huấn luyện](#mô-hình--quy-trình-huấn-luyện)
6. [Triển khai & Giao diện người dùng](#triển-khai--giao-diện-người-dùng)
7. [Đánh giá & Metrics](#đánh-giá--metrics)
8. [Tiến độ thực hiện (5 tuần)](#tiến-độ-thực-hiện-5-tuần)
9. [Đóng góp nhóm](#đóng-góp-nhóm)
10. [Kết luận & Hướng phát triển tiếp theo](#kết-luận--hướng-phát-triển-tiếp-theo)
11. [Tài liệu & Liên hệ](#tài-liệu--liên-hệ)

---

## Tóm tắt dự án

Mục tiêu của **SE2025-14.1** là xây dựng một pipeline reproducible cho bài toán **text-to-image / image-to-image** chuyên biệt cho phong cách **tranh sơn dầu Việt Nam**. Dự án tập trung vào:

- Xây dựng **bộ dữ liệu chất lượng** (ảnh thực tế + metadata) cho miền cảnh quan Việt Nam.
- Fine-tune Stable Diffusion (hoặc sử dụng kỹ thuật adapter/LoRA) để tối ưu phong cách sơn dầu.
- Triển khai web demo để minh họa kết quả và thu thập đánh giá người dùng.

---

## Mục tiêu & Phạm vi

**Mục tiêu chính:**
- Sinh ảnh có tính nghệ thuật, màu sắc và kết cấu giống tranh sơn dầu.
- Đảm bảo độ phù hợp giữa prompt và nội dung ảnh.
- Xây dựng pipeline có thể lặp lại (reproducible) và dễ trình diễn.

**Phạm vi:**
- Ưu tiên **xây dựng bộ dữ liệu** và pipeline tiền xử lý.
- Mô hình sử dụng **Stable Diffusion** làm core (fine-tune / LoRA).
- Không bao gồm deployment production toàn diện (chỉ prototype/web demo).

---

## Kiến trúc hệ thống (tóm tắt)

```
+------------+       +-------------+        +------------+      +----------+
|  Web UI    | <---> | API Server  | <--->  | Inference  | <--->| Model
| (FastAPI)  |       | (FastAPI)   |        | Service    |      | Checkpoint
+------------+       +-------------+        +------------+      +----------+
       |                                                          ^
       |                                                          |
       v                                                          |
  User prompts / images                                      Fine-tuned Stable
                                                           Diffusion + LoRA
```

Các thành phần chính:
- **Web UI**: giao diện gửi prompt/ảnh, xem kết quả, gửi feedback.
- **API Server**: quản lý job, logging, rate limiting.
- **Inference Service**: xử lý model (text encoder + VAE + U-Net) và trả ảnh.
- **Bộ dữ liệu & Storage**: lưu ảnh gốc, ảnh sinh, metadata.

---

## Dữ liệu

**Nguồn:**
- Ảnh thực tế chụp cảnh quan, di tích, nông thôn, đô thị Việt Nam.
- Ảnh do AI sinh (tạo biến dị và mở rộng dữ liệu).


**Metadata & Tagging:**
- Vị trí/Địa danh, thành phần cảnh, palette màu, phong cách.
- Chuẩn hóa kích thước, tỉ lệ, và loại bỏ ảnh kém chất lượng.

**KPI dữ liệu:**
- Mục tiêu ban đầu: **10k–15k ảnh** có chú thích các tag đầy đủ.

---

## Mô hình & Quy trình huấn luyện

**Kiến trúc:** Stable Diffusion

**Quy trình:**
1. Thu thập dữ liệu thực tế (chứa ảnh và tag )
2. Sử dụng các mô hình chuyển đổi từ ảnh thực tế sang sơn dầu.
3. Tiền xử lý ảnh → chuẩn hóa size & augment.
4. Mã hóa prompt bằng CLIP text encoder.
5. Huấn luyện/Finetune Diffusion trên dataset phong cách sơn dầu.
6. Lưu checkpoint theo các mốc (baseline, mid, final) và đánh giá mô hinh.

**Hyperparameters khuyến nghị :**
- Batch size: (8–64)
- Learning rate: 1e-5 – 5e-5 
- Scheduler: AdamW
- Steps: 5k–50k 


---

## Triển khai & Giao diện người dùng

**Yêu cầu cơ bản:**
- Endpoint text-to-image: POST /generate
- Endpoint image-to-image: POST /img2img
- Dashboard: xem lịch sử, so sánh các phiên bản checkpoint, lưu metadata.

**Tính năng UX dự kiến:**
- Thanh trượt điều chỉnh `guidance_scale`, `strength`, `seed`.
- Gallery mẫu, chức năng download, và form feedback (thẩm mỹ/độ phù hợp).

---

## Đánh giá & Metrics

**Metrics tự động:**
- FID / KID: so sánh phân phối với tập ảnh thực.
- IS (Inception Score): tham khảo (cần cẩn trọng với domain nghệ thuật).

**Đánh giá con người:**
- Bảng khảo sát đánh giá tính sơn dầu, phù hợp prompt, và tính thẩm mỹ.

**Mục tiêu:**
- Có báo cáo so sánh baseline vs finetuned (hình ảnh minh họa + số liệu).

---

## Tiến độ thực hiện (5 tuần)

**Tuần 1 — Thu thập & Lên kế hoạch (Được diễn ra xuyên suốt các tuần )**
- Thu thập ảnh, thiết kế schema metadata, thống nhất chuẩn tag.
- Deliverable: dataset thô & schema metadata.
- Mục tiêu : 15k ảnh được sinh với tổng hợp đầy đủ tỉnh thành Việt Nam

**Tuần 2 — Tiền xử lý & Môi trường**
- Tiền xử lý ảnh, chia train/val/test, chuẩn bị environment GPU.
- Deliverable: dataset sạch & tập cấu hình huấn luyện.

**Tuần 3 — Finetune & Thử nghiệm**
- Finetune (LoRA/adapter), thử image-to-image chuyển sơn dầu.
- Deliverable: checkpoints & gallery demo.

**Tuần 4 — Triển khai demo & Đánh giá**
- Triển khai web demo, thu thập feedback và tính metrics.
- Deliverable: demo nội bộ + báo cáo đánh giá sơ bộ.

**Tuần 5 — Hoàn thiện báo cáo & Trình bày**
- Tinh chỉnh mô hình, chuẩn hóa kết quả, hoàn thiện README + slide.
- Deliverable: báo cáo hoàn chỉnh, slide & demo.

---

## Đóng góp nhóm

1. **Nguyễn Đăng Thực (Leader)** — Thu thập dữ liệu; chạy thử nghiệm mô hình diffusion; chuyển hóa ảnh thực tế sang tranh sơn dầu.
2. **Dương Ngọc Tiến** — Thu thập dữ liệu thực tế; phát triển web server (API, UI demo).
3. **Nguyễn Xuân Khánh** — Thu thập dữ liệu; tổng hợp, phân tích hình ảnh và và thống kê dữ liệu
4. **Nguyễn Khánh Toàn** — Thu thập dữ liệu AI sinh (vd: Gemini,...); đánh giá các chỉ số chất lượng (metrics) ảnh AI sinh và ảnh được chuyển hóa.

---

## Kết luận & Hướng phát triển tiếp theo

Trong giai đoạn đầu, trọng tâm của nhóm là xây dựng **bộ dữ liệu chất lượng** làm nền tảng cho mọi cải tiến mô hình. Sử dụng Stable Diffusion làm core cho phép tận dụng cộng đồng và checkpoint sẵn có, đồng thời triển khai LoRA/DreamBooth(dự kiến) để tối ưu phong cách sơn dầu mà không làm mất tính tổng quát.

**Hướng mở rộng:**
- Thu thập ảnh độ phân giải cao hơn & mở rộng đa dạng địa danh.
- Thử nghiệm multi-style conditioning (kết hợp nhiều phong cách nghệ thuật).
- Tối ưu inference (quantization, batching) cho deployment thực tế.

---

## Tài liệu & Liên hệ
- Tài liệu tham khảo: Stable Diffusion repo, papers on diffusion models, FID/KID methodology.
- Liên hệ nhóm: [email@example.edu] .

---

**Phiên bản:** 1.1 — Cập nhật giao diện chuyên nghiệp cho báo cáo môn học

