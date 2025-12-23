
import os
import torch
from pathlib import Path
from options.test_options import TestOptions
from data import create_dataset
from models import create_model
from util import util


# 1. Thư mục ảnh gốc
INPUT_DIR = "data/vietnam_landscape_samples/images"

# 2. Thư mục lưu ảnh
OUTPUT_DIR = "data/vietnam_landscape_samples/images/pix2pix"

# 3. Danh sách các model pre-trained
MODELS_TO_RUN = [
    "style_vangogh_pretrained",
    "style_monet_pretrained",
    "horse2zebra_pretrained"
]
# -------------------------

def run_model_inference(opt, dataset, model_name, output_dir):
    print(f"\n--- Bắt đầu xử lý với model: {model_name} ---")
    opt.name = model_name
    model_path = Path(opt.checkpoints_dir) / model_name / "latest_net_G.pth"
    if not model_path.exists():
        print(f"Cảnh báo: Không tìm thấy model {model_name} tại {model_path}.")
        print(f"Hãy chạy: bash ./scripts/download_cyclegan_model.sh {model_name.replace('_pretrained', '')}")
        return
    model = create_model(opt)
    model.setup(opt)
    if opt.eval:
        model.eval()

    for i, data in enumerate(dataset):
        model.set_input(data)
        model.test()
        visuals = model.get_current_visuals()
        img_path = model.get_image_paths()

        original_filename = Path(img_path[0]).name
        base_name, ext = os.path.splitext(original_filename)
        output_filename = f"{base_name}_{model_name}{ext}"
        output_save_path = os.path.join(output_dir, output_filename)
        fake_image_tensor = visuals['fake']
        image_numpy = util.tensor2im(fake_image_tensor)
        print(f"  Đang lưu: {output_save_path}")
        util.save_image(image_numpy, output_save_path, aspect_ratio=opt.aspect_ratio)

    print(f"--- Hoàn tất model: {model_name} ---")


if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    if not os.path.isdir(INPUT_DIR):
        print(f"Lỗi: Không tìm thấy thư mục ảnh đầu vào tại: {INPUT_DIR}")
        print("Vui lòng đảm bảo bạn đã up thư mục 'data/vietnam_landscape_samples/images' lên GitHub.")
        exit()

    opt = TestOptions().parse_args([])

    opt.device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")
    opt.num_threads = 0
    opt.batch_size = 1
    opt.serial_batches = True
    opt.no_flip = True
    opt.display_winsize = 256
    opt.aspect_ratio = 1.0

    opt.model = 'test'
    opt.dataset_mode = 'single'
    opt.no_dropout = True

    opt.dataroot = INPUT_DIR

    print(f"Đang đọc dataset từ thư mục cục bộ: {INPUT_DIR}...")
    dataset = create_dataset(opt) #
    print(f"Tìm thấy tổng cộng {len(dataset)} ảnh để xử lý.")

    for model_name in MODELS_TO_RUN:
        run_model_inference(opt, dataset, model_name, OUTPUT_DIR)
    print(f"Tất cả kết quả đã được lưu: {OUTPUT_DIR}")