# Pasha Network – IDM Trial Reseter

Bu proje, **tek bir `.py` dosyası** içerisinde:

- PowerShell GUI (`.ps1`)
- Windows Registry payload (`.reg`)

barındıran, çalıştığı anda bunları **geçici dizine çıkarıp** **sırayla çalıştıran**
minimal ve native bir Windows orchestrator’dır.

Harici dosya, klasör veya installer gerektirmez.

---

## ✨ Özellikler

- 📦 **Tek dosya:** `run.py`
- 🧠 `.ps1` ve `.reg` **string olarak gömülü**
- 🪟 **Borderless GUI**
    - “Pasha Network wishing you good use”
    - Kapatılamaz (X yok, taskbar yok)
    - 5 saniye sonra otomatik kapanır
- 🧹 Registry işlemleri **sessiz** (`regedit /s`)
- 🗂️ Runtime sırasında dosyalar **temp dizinine** çıkarılır
- ❌ `.pyw` değil → **normal `.py`**
- ⚠️ HKLM anahtarları için **Admin yetkisi gerekir**

---

## 🗂️ Dosya Yapısı

```text
run.py   ← her şey bunun içinde
```

# ENGLISH

# Pasha Network – IDM Trial Reseter

This project bundles everything into a **single `.py` file**, including:

- A PowerShell GUI (`.ps1`)
- A Windows Registry payload (`.reg`)

At runtime, these components are **extracted to a temporary directory** and **executed sequentially** by a minimal, native Windows orchestrator.

No external files, folders, or installers are required.

---

## ✨ Features

- 📦 **Single file:** `run.py`
- 🧠 `.ps1` and `.reg` **embedded as strings**
- 🪟 **Borderless GUI**
    - “Pasha Network wishing you good use”
    - Cannot be closed (no X button, no taskbar entry)
    - Automatically closes after 5 seconds
- 🧹 **Silent registry operations** (`regedit /s`)
- 🗂️ Files are written only to a **temporary directory at runtime**
- ❌ Not `.pyw` → **standard `.py`**
- ⚠️ **Administrator privileges required** for HKLM registry keys

---

## 🗂️ File Structure

```text
run.py   ← everything is contained inside this file
