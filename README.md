# Mail Responder

Türkçe destek e-postalarını kategori, aciliyet ve sipariş numarasıyla etiketler. Sonraki aşamada bu bilgilerle cevap taslağı hazırlayacak.

## Kurulum

```bash
uv sync
ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
```

API anahtarı kullanacaksan `.env.example` dosyasını `.env` olarak kopyala, anahtarı oraya yaz ve komutları `uv run --env-file .env ...` ile çalıştır.

## Komutlar

```bash
uv run classify "kargom nerede?"
uv run pyright
uv run ruff check
uv run ruff format
```

## 1. hafta

- [ ] `data/emails.json`: 20 e-posta yaz ve doğru cevaplarını elle etiketle
- [ ] `src/mail_responder/email_classification.py`: Pydantic modelini yaz
- [ ] `src/mail_responder/classification_prompt.py`: prompt'u yaz
- [ ] `src/mail_responder/classify_email.py`: API çağrısını yaz
- [ ] 20 e-postayı çalıştır, yanlışları tek tek oku
