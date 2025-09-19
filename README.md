uv venv .venv   # tạo venv tên .venv
source .venv/bin/activate   # kích hoạt venv trên Linux/macOS
# hoặc
.venv\Scripts\activate      # kích hoạt venv trên Windows

uv pip install -r requirements.txt

# Thêm package vào requirements.txt
uv pip install <package> --save