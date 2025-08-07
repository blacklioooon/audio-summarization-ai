# Ses Dosyası Özetleyici - Yapay Zeka Destekli (Ollama + Jupyter)

Bu proje , [Ollama](https://ollama.com/) kullanarak yerel bir büyük dil modeli (LLM) ortamı kurmayı ve Python/Jupyter ile nasıl entegre edileceğini gösterir.
Amaç: çevrimdışı (offline) çalışan güçlü bir özetleme ve doğal dil işleme altyapısı oluşturmak.



## 🚀 Projeye Başlarken

### 1. Depoyu indir

```bash
git clone https://github.com/blacklioooon/audio-summarization-ai

```

### 2. Sanal ortam oluştur ve aktif et

```bash

python3 -m venv venv

source venv/bin/activate  # Windows kullanıyorsan: venv\Scripts\activate

pip install -r requirements.txt
```

### 3. Ollama'yı kur ve model indir

[Ollama'nın resmi sitesine](https://ollama.com/) giderek işletim sistemine uygun kurulum talimatlarını takip et.

Sonrasında örnek bir model indir (örneğin: `phi3`):

```bash

ollama pull phi3
```

### 4. (Opsiyonel) Kullanılabilir modelleri listele

```bash

ollama list
```

Örnek çıktı:

```
NAME                    ID              SIZE    MODIFIED
codellama:latest        8fdf8f752f6e    3.8 GB  3 ay önce
phi:latest              c6afdcfc5564    1.6 GB  4 ay önce
phi3:latest             a2c89ceaed85    2.3 GB  az önce
stablelm2:zephyr        1b81980a10e6    982 MB  3 ay önce
```

### 5. (Opsiyonel) Daha güçlü bir model indir (örneğin: Mistral)

```bash

ollama pull mistral
```

### 6. Jupyter Notebook'u başlat

```bash

jupyter notebook
```

---

## 🛠️ Kullanılan Teknolojiler

* Python 3
* Ollama (yerel LLM çalıştırıcı)
* phi3 / mistral / codellama modelleri
* Jupyter Notebook
* (isteğe bağlı) Langchain

---

##  Notlar

Bu proje , API anahtarı veya bulut bağlantısı olmadan doğal dil işleme deneyleri yapmak için idealdir. Tamamen yerel çalışır.

---

##  Bağlantılar

* Ollama: [https://ollama.com](https://ollama.com)
* phi3 Modeli:[https://huggingface.co/microsoft/phi-2](https://huggingface.co/microsoft/phi-2)

* GitHub Deposu: (bağlantıyı sen ekleyebilirsin)

---

## ✨ Geliştirici
AHMED 
Bu proje , yapay zekaya yeni başlayan ama her gün öğrenmeye devam eden biri tarafından geliştirildi. 