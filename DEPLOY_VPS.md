# Hướng dẫn deploy website Pmd (pmdlang.com) lên VPS

> Tài liệu này hướng dẫn từng bước đưa website tĩnh Pmd Language lên VPS Ubuntu, chạy bằng Nginx + HTTPS (Let's Encrypt). Không cần build step — website là HTML/CSS/JS thuần.
>
> - **Domain chính thức:** `pmdlang.com` (+ `www.pmdlang.com`)
> - **Email liên hệ:** thuong@pmdlang.com
> - **Repo GitHub (website):** `github.com/PMD-Lang/pmd-website` (tạo repo trước khi làm theo mục 2)
> - **Repo code ngôn ngữ (riêng, không dùng cho website):** `github.com/PMD-Lang/pmd`
> - **Thư mục website trên VPS:** `/var/www/pmdlang.com`
> - **Yêu cầu:** VPS Ubuntu 22.04 hoặc 24.04, quyền root/sudo, đã trỏ DNS về IP VPS.

---

## 0. Chuẩn bị trước khi deploy

### 0.1. Tạo repo GitHub và đẩy code lên

Trên máy local (đã có sẵn thư mục `pmd-website/`):

```bash
cd pmd-website
git init
git add .
git commit -m "Pmd website 1.0.1 — first public release"
git branch -M main
git remote add origin https://github.com/PMD-Lang/pmd-website.git
git push -u origin main
```

> Repo `PMD-Lang/pmd-website` phải tồn tại trên GitHub trước (tạo trên github.com, để trống, không tick README/.gitignore/license). Nếu repo dùng nhánh mặc định khác `main`, sửa lại các lệnh `git pull` ở mục 5 cho khớp.

### 0.2. Mua / chuẩn bị domain và trỏ DNS

1. Mua domain `pmdlang.com` ở nhà đăng ký bất kỳ (Namecheap, Cloudflare Registrar, Porkbun…).
2. Tại trang quản lý DNS của domain, tạo 2 bản ghi A trỏ về IP public của VPS (thay `203.0.113.10` bằng IP thật của bạn):

   | Type | Host | Value | TTL |
   |------|------|-------|-----|
   | A | `@` | `203.0.113.10` | 300 |
   | A | `www` | `203.0.113.10` | 300 |

3. Kiểm tra DNS đã lan tỏa chưa (có thể mất 5 phút – 24 giờ):

```bash
dig +short pmdlang.com
dig +short www.pmdlang.com
nslookup pmdlang.com
```

Cả hai lệnh phải trả về IP VPS. **Chưa trỏ DNS xong thì chưa làm mục 4 (Certbot sẽ fail).**

### 0.3. Chuẩn bị VPS

- VPS Ubuntu 22.04/24.04, tối thiểu 1 vCPU / 1 GB RAM / 10 GB disk (website tĩnh rất nhẹ).
- Mở port **22 (SSH), 80 (HTTP), 443 (HTTPS)** ở firewall của nhà cung cấp VPS (Vultr/DigitalOcean/Hetzner…).
- SSH vào VPS bằng user root hoặc user có sudo.

---

## 1. Cài đặt phần mềm cần thiết trên VPS

```bash
# Cập nhật hệ thống
sudo apt update && sudo apt upgrade -y

# Cài Nginx, git, certbot (plugin Nginx) và các công cụ phụ
sudo apt install -y nginx git certbot python3-certbot-nginx curl unzip ufw

# Kiểm tra phiên bản
nginx -v
git --version
certbot --version
```

---

## 2. Clone website về VPS

```bash
# Tạo thư mục web và clone code
sudo mkdir -p /var/www/pmdlang.com
sudo chown -R $USER:$USER /var/www/pmdlang.com
cd /var/www/pmdlang.com
git clone https://github.com/PMD-Lang/pmd-website.git .

# Kiểm tra file đã về đủ
ls -la
ls assets/ | head
```

> Nếu repo là private, dùng deploy key (khuyến nghị) hoặc Personal Access Token thay cho mật khẩu:
>
> ```bash
> # Deploy key (chỉ đọc) — tạo key trên VPS, add public key vào repo Settings → Deploy keys
> ssh-keygen -t ed25519 -C "pmdlang-deploy" -f ~/.ssh/pmd_deploy -N ""
> cat ~/.ssh/pmd_deploy.pub   # copy nội dung này vào GitHub
> GIT_SSH_COMMAND="ssh -i ~/.ssh/pmd_deploy" git clone git@github.com:PMD-Lang/pmd-website.git .
> ```

### Quyền file

```bash
sudo chown -R www-data:www-data /var/www/pmdlang.com
sudo find /var/www/pmdlang.com -type d -exec chmod 755 {} \;
sudo find /var/www/pmdlang.com -type f -exec chmod 644 {} \;
```

---

## 3. Cấu hình Nginx

Tạo file cấu hình `/etc/nginx/sites-available/pmdlang.com`:

```bash
sudo nano /etc/nginx/sites-available/pmdlang.com
```

Dán nội dung sau:

```nginx
server {
    listen 80;
    listen [::]:80;
    server_name pmdlang.com www.pmdlang.com;

    root /var/www/pmdlang.com;
    index index.html;

    # Gzip
    gzip on;
    gzip_types text/plain text/css application/javascript application/json image/svg+xml;
    gzip_min_length 1024;

    # Trang 404 riêng
    error_page 404 /404.html;

    location / {
        try_files $uri $uri/ $uri/index.html =404;
    }

    # Cache lâu cho assets tĩnh (logo, css, js, favicon)
    location /assets/ {
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    # Không cho truy cập file ẩn / file build
    location ~ /\. {
        deny all;
    }
    location ~ \.(py|md)$ {
        deny all;
    }

    # Bảo mật cơ bản
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header Referrer-Policy "no-referrer-when-downgrade" always;
}
```

Kích hoạt site và kiểm tra:

```bash
sudo ln -s /etc/nginx/sites-available/pmdlang.com /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default
sudo nginx -t
sudo systemctl reload nginx
```

Mở trình duyệt vào `http://pmdlang.com` — phải thấy trang chủ Pmd. Nếu thấy trang mặc định của Nginx thì kiểm tra lại `server_name` và `root`.

---

## 4. Bật HTTPS bằng Certbot (Let's Encrypt — miễn phí)

> Chỉ chạy khi DNS ở mục 0.2 đã trỏ đúng (cả `pmdlang.com` và `www.pmdlang.com` đều về IP VPS).

```bash
sudo certbot --nginx -d pmdlang.com -d www.pmdlang.com
```

- Nhập email của bạn khi Certbot hỏi (dùng để nhận nhắc nhở hết hạn chứng chỉ; có thể dùng thuong@pmdlang.com).
- Đồng ý điều khoản (Y), chọn có/không chia sẻ email với EFF (tùy ý).
- Chọn **2 — Redirect** để mọi HTTP tự chuyển sang HTTPS.

Certbot sẽ tự sửa file Nginx (thêm block 443 + chứng chỉ) và tự cài cron gia hạn. Kiểm tra:

```bash
sudo certbot renew --dry-run   # phải báo "The dry run was successful"
sudo nginx -t && sudo systemctl reload nginx
```

Mở `https://pmdlang.com` — phải có ổ khóa, không cảnh báo. Kiểm tra điểm SSL tại https://www.ssllabs.com/ssltest/ (mục tiêu A/A+).

> **Lưu ý:** Certbot tự gia hạn qua systemd timer (`certbot.timer`). Kiểm tra bằng `systemctl list-timers | grep certbot`.

---

## 5. Cập nhật website sau này

Mỗi lần sửa nội dung / thêm trang mới trên máy local:

```bash
# Máy local
cd pmd-website
git add .
git commit -m "Mô tả thay đổi"
git push origin main
```

Trên VPS, kéo code mới về (không cần restart Nginx vì là file tĩnh):

```bash
cd /var/www/pmdlang.com
git pull origin main
sudo chown -R www-data:www-data /var/www/pmdlang.com
```

> Không có cache server-side nên thay đổi hiện ngay. Nếu trình duyệt vẫn thấy bản cũ, hard-refresh (Ctrl+Shift+R) hoặc chờ hết cache 30 ngày của thư mục `/assets/` (chỉ ảnh hưởng file trong `assets/`).

### (Tùy chọn) Tự động deploy bằng webhook

Nếu muốn push code là VPS tự cập nhật, dùng GitHub webhook + script nhỏ, hoặc cron kéo mỗi 10 phút:

```bash
# Cron kéo code mỗi 10 phút (chỉ dùng khi repo public và ít thay đổi)
crontab -e
# thêm dòng:
*/10 * * * * cd /var/www/pmdlang.com && git pull --quiet origin main
```

---

## 6. Backup

Website là file tĩnh + repo GitHub đã là một bản backup. Nên backup thêm định kỳ:

```bash
# Backup thủ công: nén toàn bộ thư mục web + cấu hình Nginx + chứng chỉ
sudo tar -czf ~/pmdlang-backup-$(date +%F).tar.gz \
  /var/www/pmdlang.com /etc/nginx/sites-available/pmdlang.com \
  /etc/letsencrypt/live/pmdlang.com

# Backup tự động mỗi tuần (cron, chạy 03:00 Chủ nhật)
sudo crontab -e
# thêm dòng:
0 3 * * 0 tar -czf /root/pmdlang-backup-$(date +\%F).tar.gz /var/www/pmdlang.com /etc/nginx/sites-available/pmdlang.com /etc/letsencrypt/live/pmdlang.com && find /root/pmdlang-backup-*.tar.gz -mtime +30 -delete
```

Khôi phục: giải nén file backup về đúng vị trí, chạy `sudo nginx -t && sudo systemctl reload nginx`.

---

## 7. Bảo mật cơ bản

```bash
# 1. Bật firewall UFW: chỉ mở SSH/HTTP/HTTPS
sudo ufw allow OpenSSH
sudo ufw allow 'Nginx Full'
sudo ufw --force enable
sudo ufw status

# 2. Tắt đăng nhập root bằng mật khẩu, chỉ dùng SSH key (sửa /etc/sudoers nếu cần)
sudo nano /etc/ssh/sshd_config
#   PermitRootLogin prohibit-password
#   PasswordAuthentication no
sudo systemctl reload ssh

# 3. Cài fail2ban chống brute-force SSH
sudo apt install -y fail2ban
sudo systemctl enable --now fail2ban

# 4. Cập nhật hệ thống định kỳ
sudo apt update && sudo apt upgrade -y
# (nên bật unattended-upgrades để tự cập nhật bản vá bảo mật)
sudo apt install -y unattended-upgrades
sudo dpkg-reconfigure -plow unattended-upgrades
```

---

## 8. Troubleshooting thường gặp

| Triệu chứng | Nguyên nhân thường gặp | Cách xử lý |
|---|---|---|
| Mở domain thấy trang mặc định Nginx | Site chưa được enable / `server_name` sai | `ls /etc/nginx/sites-enabled/` phải có `pmdlang.com`; kiểm tra `server_name pmdlang.com www.pmdlang.com;` rồi `sudo nginx -t && sudo systemctl reload nginx` |
| `502/404` ở trang con (vd: /vi/spec/) | Thiếu `try_files` | Đảm bảo block `location /` có `try_files $uri $uri/ $uri/index.html =404;` |
| Certbot báo `Failed to verify domain` | DNS chưa trỏ về VPS / port 80 bị chặn | `dig +short pmdlang.com` phải trả IP VPS; mở port 80 ở firewall nhà cung cấp; thử lại sau khi DNS lan tỏa |
| HTTPS báo chứng chỉ không hợp lệ | Certbot chưa chạy / gia hạn lỗi | `sudo certbot certificates` xem hạn; `sudo certbot renew --force-renewal -d pmdlang.com -d www.pmdlang.com` |
| Ảnh/logo/favicon bị vỡ | Thiếu file trong `assets/` hoặc sai quyền | `ls /var/www/pmdlang.com/assets/`; chạy lại lệnh `chown/chmod` ở mục 2 |
| `git pull` báo conflict | File trên VPS bị sửa tay | `cd /var/www/pmdlang.com && git status` xem file lạ; `git checkout -- <file>` để bỏ sửa local rồi pull lại |
| Trang hiển thị bản cũ | Cache trình duyệt / cache assets 30 ngày | Hard-refresh Ctrl+Shift+R; với file trong `assets/` bị đổi tên thì đổi tên file để phá cache |
| Nginx không start sau khi sửa config | Lỗi cú pháp | `sudo nginx -t` sẽ chỉ đúng dòng lỗi; sửa rồi reload lại |
| Không SSH được sau khi tắt PasswordAuthentication | Chưa add SSH key | Dùng console của nhà cung cấp VPS để vào, add public key vào `~/.ssh/authorized_keys` |

### Lệnh kiểm tra nhanh khi có sự cố

```bash
sudo nginx -t
sudo systemctl status nginx --no-pager
sudo tail -n 50 /var/log/nginx/error.log
sudo tail -n 50 /var/log/nginx/access.log
curl -I https://pmdlang.com
curl -I https://pmdlang.com/vi/spec/
```

---

## 9. Checklist sau khi deploy xong

- [ ] `http://pmdlang.com` tự redirect sang `https://pmdlang.com`
- [ ] `https://pmdlang.com` và `https://www.pmdlang.com` đều mở được, có ổ khóa
- [ ] Trang chủ + 12 trang tiếng Anh + 12 ngôn ngữ × 12 trang đều mở được (kiểm tra nhanh: `/vi/`, `/zh/spec/`, `/ja/isa/`, `/de/cli/`…)
- [ ] Logo, favicon, ảnh OG hiển thị (không vỡ)
- [ ] Trang 404 riêng hiển thị khi mở URL sai (vd: `https://pmdlang.com/khong-co-trang-nay`)
- [ ] `https://pmdlang.com/sitemap.xml` và `https://pmdlang.com/robots.txt` mở được
- [ ] `sudo certbot renew --dry-run` thành công
- [ ] Backup đầu tiên đã tạo (mục 6)
- [ ] UFW + fail2ban đang chạy (mục 7)

---

*Website Pmd Language — pmdlang.com — Liên hệ: thuong@pmdlang.com*
