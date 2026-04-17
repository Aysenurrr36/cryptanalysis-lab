# Cryptanalysis Lab

Bu proje, klasik şifreleme yöntemlerinin kırılması üzerine geliştirilmiş bir kriptografi çalışmasıdır.  
Proje kapsamında farklı şifreleme teknikleri analiz edilmiş ve Python kullanılarak kriptanaliz yöntemleri uygulanmıştır.

---

## Proje Amacı

Bu çalışmanın amacı:

- Klasik şifreleme yöntemlerini anlamak
- Şifreli metinleri analiz ederek çözmek
- Kriptanaliz tekniklerini uygulamalı olarak öğrenmek

---

##  İncelenen Şifreleme Yöntemleri

### 1. Sezar Şifresi (Caesar Cipher)

- Kaydırmalı şifreleme yöntemi
- Frekans ve kelime analizi kullanılarak kırılmıştır

**Kullanılan Teknikler:**
- En sık geçen kelime analizi (`kyv → the`)
- Harf kaydırma (shift) hesaplama
- Brute-force yaklaşımı

---

### 2. Monoalfabetik Substitution Şifresi

- Her harfin farklı bir harfle eşleştirildiği şifreleme yöntemi

**Kullanılan Teknikler:**
- Frekans analizi (E ve T harfleri)
- Kelime kalıp analizi
- Python ile harf frekans hesaplama

---

### 3. Vigenère Şifresi

- Çok alfabeli şifreleme yöntemi

**Kullanılan Teknikler:**
- Kasiski incelemesi (anahtar uzunluğu tespiti)
- Frekans analizi
- Metni sütunlara ayırma yöntemi

> Not: Anahtar uzunluğu bulunmasına rağmen anahtar kelime tam olarak çözülememiştir.

---

##  Kullanılan Teknolojiler

| Teknoloji | Açıklama |
|----------|--------|
| Python | Kriptanaliz işlemleri |
| Visual Studio Code | Geliştirme ortamı |

---

##  Kullanılan Yöntemler

- Frekans analizi
- Kasiski yöntemi
- Kelime tahmini (pattern matching)
- Harf eşleştirme teknikleri
- Python ile veri işleme

---

##  Proje İçeriği

- Şifreli metinler
- Analiz süreçleri
- Python kodları
- Çözüm adımları

📎 Detaylı analiz dokümanı:  
:contentReference[oaicite:0]{index=0}

---

##  Kurulum

```bash
git clone https://github.com/kullaniciadi/cryptanalysis-lab.git
cd cryptanalysis-lab
python main.py
```
