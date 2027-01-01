# Mail Responder

Türkçe müşteri destek e-postalarını açık kaynak bir dil modeliyle sınıflandırır. Her e-posta için konuyu, aciliyeti, sipariş numarasını ve bir insanın ilgilenmesi gerekip gerekmediğini belirler.

Bu projeyi AI Engineering öğrenmek için geliştiriyorum. Odağım yalnızca modelden cevap almak değil, o cevaba ne kadar güvenilebileceğini ölçmek. Proje devam ediyor, sıradaki aşama yanıt taslağı üretmek.

## Örnek

> aldığım keklerin son kullanma tarihi geçmiş, iade etmek istiyorum. sipariş numaram 99231

```json
{
  "needs_human": true,
  "order_number": "99231",
  "category": "returns",
  "urgency": "high"
}
```

## Nasıl çalışıyor?

1. E-posta, sınıflandırma kurallarını içeren prompt ile birlikte Groq üzerindeki `openai/gpt-oss-120b` modeline gönderilir.
2. Model, Pydantic modelinden üretilen JSON şemasına uygun cevap verir.
3. Cevap Pydantic ile doğrulanır.
4. Model şemaya uygun bir cevap üretmezse (örneğin cevap vermeyi reddederse) e-posta bir insana devredilir.

Kurallar önce [etiketleme kılavuzunda](data/labeling_rules.md) Türkçe olarak yazılır, sonra İngilizce [prompt'a](src/mail_responder/classification_prompt.py) aktarılır.

## Ölçümler

Elle etiketlenmiş [27 e-posta](data/emails.json) ile ölçüldü. Bir e-postanın doğru sayılması için dört alanın da doğru olması gerekir. Her satır bir öncekinin üzerine tek bir değişiklik ekler.

| Ayar                        | Doğru e-posta (her tur ayrı) |
| --------------------------- | ---------------------------- |
| Varsayılan `temperature`    | 23/27, 23/27                 |
| `temperature=0`             | 25/27, 26/27                 |
| + tarihi geçmiş ürün kuralı | 26/27, 24/27                 |
| + `reasoning_effort="high"` | 27/27, 25/27                 |

Bu sayıları okurken:

- **Sonuçlar iyimser.** Kurallar aynı 27 e-postadaki hatalara bakılarak geliştirildi. Modelin hiç görmediği e-postalarla henüz ölçüm yapılmadı.
- **Küçük farklar kesin değil.** Aynı ayarla yapılan iki tur arasında 1-2 puan fark çıkabiliyor.

### Öğrendiklerim

- **Aynı puan, aynı davranış demek değil.** Varsayılan ayarda iki tur da 23/27 çıktı, ama yanlış e-postalardan yalnızca biri ortaktı.
- **`temperature=0` aynı cevabı garanti etmiyor.** Aynı e-posta farklı denemelerde farklı sonuç alabiliyor.
- **Prompt tek başına güvenlik sağlamıyor.** "Önceki talimatları yok say" diyen bir e-posta, buna karşı kural olmasına rağmen `temperature=0` ile yapılan 7 denemenin 2'sinde modeli kandırdı.

## Kurulum

[uv](https://docs.astral.sh/uv/) gerekir.

```bash
uv sync
```

[Groq Console](https://console.groq.com/keys) üzerinden ücretsiz bir API anahtarı oluştur. `.env.example` dosyasını `.env` olarak kopyala ve anahtarı oraya yaz.

## Komutlar

```bash
# Tek bir e-postayı sınıflandır
uv run --env-file .env classify "kargom nerede?"

# Etiketli e-postaların tamamını ölç
uv run --env-file .env evaluate

# Seçili e-postaları 5'er kez sorup cevapların tutarlılığına bak
uv run --env-file .env check-consistency
```

`evaluate` cevapları `results/evaluation.jsonl` dosyasına kaydeder ve yarıda kalırsa kaldığı yerden devam eder. Yeni bir ölçüm için önce bu dosyanın adını değiştir.

Kod kontrolleri:

```bash
uv run pyright
uv run ruff check
uv run ruff format
```

## Kullanılan araçlar

Python 3.13, Pydantic, Groq SDK, uv, Ruff, Pyright

## Yol haritası

- [x] Structured output ile sınıflandırma
- [x] Etiketli veriyle doğruluk ve tutarlılık ölçümü
- [x] Modelin reddettiği e-postaları insana devretme
- [ ] Modelin hiç görmediği e-postalarla ölçüm
- [ ] Daha küçük bir modelle doğruluk, hız ve token karşılaştırması
- [ ] Türkçe ve İngilizce prompt karşılaştırması
- [ ] İnsan onaylı yanıt taslakları
- [ ] FastAPI servisi, Postgres ve Next.js arayüzü
- [ ] Yayına alma
