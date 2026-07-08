# 🔐 SecureVoiceChat

> Ứng dụng chat tin nhắn thoại bảo mật sử dụng **RSA**, **AES-GCM** và **Socket Programming** được phát triển bằng **Python** và **CustomTkinter**.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-green)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightblue)
![RSA](https://img.shields.io/badge/Encryption-RSA-orange)
![AES-GCM](https://img.shields.io/badge/Encryption-AES--GCM-red)

---

# 📖 Giới thiệu

**SecureVoiceChat** là ứng dụng nhắn tin thoại bảo mật được xây dựng nhằm đảm bảo tính:

- 🔒 Bảo mật dữ liệu
- ✅ Toàn vẹn thông tin
- 👤 Xác thực người gửi
- 📩 Truyền tải an toàn qua mạng

Ứng dụng sử dụng kết hợp:

- RSA để mã hóa khóa AES
- AES-GCM để mã hóa file âm thanh
- Chữ ký số RSA để xác thực
- Socket TCP để truyền dữ liệu
- SQLite để lưu trữ thông tin người dùng và tin nhắn

---

# 🎯 Chức năng chính

## 👤 Quản lý tài khoản

- Đăng ký
- Đăng nhập
- Lưu mật khẩu bằng Bcrypt
- Quản lý khóa RSA cho từng người dùng

---

## 🎤 Tin nhắn thoại

- Ghi âm trực tiếp
- Chọn file âm thanh
- Mã hóa file bằng AES-GCM
- Ký số bằng RSA
- Gửi tin nhắn qua Socket
- Nhận tin nhắn
- Giải mã
- Phát âm thanh

---

## 💬 Quản lý cuộc trò chuyện

- Danh sách người dùng
- Hiển thị lịch sử chat
- Trạng thái Online
- Trạng thái đã gửi
- Đã nhận
- Đã xem
- Xóa tin nhắn

---

## 🔐 Bảo mật

- RSA 2048 bit
- AES-GCM
- Digital Signature
- Mã hóa khóa AES bằng RSA
- Xác thực chữ ký số
- Không truyền dữ liệu dưới dạng văn bản thuần (Plain Text)

---

# 🛠 Công nghệ sử dụng

| Công nghệ | Mô tả |
|-----------|------|
| Python 3 | Ngôn ngữ lập trình |
| CustomTkinter | Giao diện Desktop |
| SQLite | Cơ sở dữ liệu |
| Socket Programming | Giao tiếp Client/Server |
| Cryptography | RSA, AES-GCM |
| Pygame | Phát âm thanh |
| Bcrypt | Mã hóa mật khẩu |

---

# 📂 Cấu trúc dự án

```text
SecureVoiceChat
│
├── audio/                 # File âm thanh
│
├── controllers/           # Điều khiển nghiệp vụ
│
├── crypto/                # AES, RSA
│
├── database/
│   ├── db.py
│   ├── message_repository.py
│   └── user_repository.py
│
├── gui/
│   ├── frames/
│   ├── navigation.py
│   └── widgets.py
│
├── keys/
│   └── users/
│
├── models/
│
├── services/
│
├── app.py
├── requirements.txt
└── README.md
```

---

# 🔄 Luồng hoạt động

```text
Người gửi

     │

     ▼

Ghi âm / Chọn file

     │

     ▼

Sinh khóa AES

     │

     ▼

Mã hóa file bằng AES-GCM

     │

     ▼

Mã hóa khóa AES bằng RSA

     │

     ▼

Ký số RSA

     │

     ▼

Gửi qua Socket

================ INTERNET ================

     ▼

Người nhận

     │

     ▼

Xác thực chữ ký

     │

     ▼

Giải mã khóa AES

     │

     ▼

Giải mã file âm thanh

     │

     ▼

Phát âm thanh
```

---

# 🗄 Cơ sở dữ liệu

Hệ thống sử dụng SQLite.

Các bảng chính:

- users
- voice_messages

---

# 🚀 Cài đặt

## Clone project

```bash
git clone https://github.com/minhducc14/SecureVoiceChat.git
```

---

## Di chuyển vào thư mục

```bash
cd SecureVoiceChat
```

---

## Cài đặt thư viện

```bash
pip install -r requirements.txt
```

---

## Chạy chương trình

```bash
python app.py
```

---

# 📷 Giao diện

## Đăng nhập

> Thêm ảnh vào:

```
screenshots/login.png
```

---

## Đăng ký

```
screenshots/register.png
```

---

## Giao diện Chat

```
screenshots/chat.png
```

---

## Gửi tin nhắn

```
screenshots/send.png
```

---

## Nhận tin nhắn

```
screenshots/receive.png
```

---

# 📌 Các tính năng nổi bật

✔ Đăng nhập / Đăng ký

✔ Gửi file âm thanh

✔ Ghi âm

✔ Mã hóa AES-GCM

✔ Mã hóa RSA

✔ Chữ ký số

✔ Hiển thị Online

✔ Trạng thái gửi

✔ Trạng thái đã xem

✔ Xóa tin nhắn

✔ Phát âm thanh sau giải mã

---

# 📚 Kiến thức áp dụng

- Lập trình hướng đối tượng (OOP)
- Mô hình MVC
- Socket Programming
- SQLite
- Cryptography
- RSA
- AES-GCM
- Digital Signature
- Hash Password (Bcrypt)

---

# 👨‍💻 Tác giả

**Nguyễn Minh Đức**

Sinh viên ngành Công nghệ thông tin

---

# 📄 Giấy phép

Dự án được phát triển phục vụ mục đích học tập và nghiên cứu.

Không sử dụng cho mục đích thương mại.

---

# ⭐ Nếu thấy dự án hữu ích

Hãy nhấn ⭐ Star repository để ủng hộ dự án.

Cảm ơn bạn!
