# FTP Server

Python দিয়ে লেখা সহজ একটি FTP সার্ভার (`pyftpdlib` ভিত্তিক)।

## ইনস্টল

```bash
pip install -r requirements.txt
```

## চালানো

```bash
python3 ftp_server.py                          # default: 127.0.0.1:2121, user/pass
python3 ftp_server.py 0.0.0.0 21 myuser s3cret # custom host/port/credential
```

## বৈশিষ্ট্য

- ডিফল্টে শুধু `127.0.0.1:2121`-এ শোনে (loopback-only, নিরাপদ)
- ইউজার `user` / `pass` — সম্পূর্ণ read + write
- Anonymous ইউজার — শুধু `public/` ফোল্ডারে read-only
- Passive ports: 60000–60099
- ফাইল রুট: স্ক্রিপ্টের পাশের `ftp_root/` ডিরেক্টরি (স্বয়ংক্রিয়ভাবে তৈরি হয়)

## নোট

পাবলিক নেটওয়ার্কে খুলবেন না — দরকার হলে TLS (FTPS) যোগ করুন এবং শক্তিশালী পাসওয়ার্ড ব্যবহার করুন।
