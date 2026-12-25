# Mail Responder

Türkçe destek e-postalarını kategori, aciliyet ve sipariş numarasıyla etiketler. Sonraki aşamada bu bilgilerle cevap taslağı hazırlayacak.

## Kurulum

```bash
uv sync
```

[Groq Console](https://console.groq.com/keys) üzerinden ücretsiz bir API anahtarı oluştur. `.env.example` dosyasını `.env` olarak kopyala ve anahtarı oraya yaz.

## Komutlar

```bash
uv run --env-file .env classify "kargom nerede?"
uv run pyright
uv run ruff check
uv run ruff format
```

## 1. hafta

- [x] `data/emails.json`: 20 e-posta yaz ve doğru cevaplarını elle etiketle
- [x] `src/mail_responder/email_classification.py`: Pydantic modelini yaz
- [x] `src/mail_responder/classification_prompt.py`: prompt'u yaz
- [ ] `src/mail_responder/classify_email.py`: API çağrısını yaz
- [ ] 20 e-postayı çalıştır, yanlışları tek tek oku
