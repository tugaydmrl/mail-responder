# E-Posta etiketleme kuralları

Bu kılavuz e-postaların etiketlemeleri yapılırken nelere dikkat edileceğini açıklamak için oluşturulmuştur.

## urgency değeri

urgency için 3 değerimiz vardır. Urgency değerini belirlerken sorulacak en önemli soru "Geç yanıtlanırsa ne olur?" sorusudur.

- Eğer müşteri verilen geç yanıttan etkilenmiyorsa low urgency'dir. Örnek low urgency: müşteri sitenin mobil görünümüyle ilgili bir geri bildirim vermiş (advice kategorisi). Bu e-postaya geç yanıt vermek müşteri için hiçbir sorun yaratmaz.
- Eğer müşteri verilen geç yanıttan dolayı bekliyor ama bir kayıp yaşamıyorsa medium'dur. Örneğin: Müşteri harcamalarını kontrol edebilmek adına kendisinde aslında sipariş sırasında iletilen ama daha sonra kaybettiği faturanın bir kopyasını istiyor.
  Eğer bir istek potansiyel high olmasına rağmen müşteri gerekçe belirtmediyse medium olarak işaretlenir. Örneğin hiçbir gerekçe sunulmadan fatura istendi. Bunu yasal bir kullanım amacıyla isteseydi high olurdu ama belki de üstteki örnektekine benzer amaçla istedi. Gerekçe belirtilmediği için medium olarak işaretleriz.
  Müşterinin kaybı olmasa bile şirket için potansiyel bir kazanç varsa da medium'dur. Örneğin: iş birliği veya toplu alım teklifi.
  Kargosunu soran ya da ulaşmadığını söyleyen müşteri, ne kadar beklediğini veya bir mağduriyetini yazmadıysa urgency değeri medium.
- Eğer müşteri verilen geç yanıttan dolayı herhangi bir mağduriyet yaşarsa high'dır. Örneğin: müşterinin kartından 1'den fazla ödeme alınması, kargonun ulaşmaması sebebiyle sipariş iptal talebi, kargonun/ürünün bozuk/kırık/hasarlı, son kullanma tarihi olan bir ürünün son kullanma tarihinin geçmiş şekilde ulaşması.
  Not: Süre kısıtı neticesinde mağduriyet yaratacak durumlar da high urgency'dir. Örneğin ürünün kargoya verilmesi öncesinde adres güncellemesinin yapılmasının istenmesi gibi bir durum eğer ürün kargoya verilene kadar çözülmezse mağduriyet yaratacaktır. Dolayısıyla high olmalıdır.

## needs_human değeri

needs_human değeri e-postadaki isteğin herhangi bir karar veya işlem gerektirmesine göre belirlenir.

- Eğer sistemden okunacak bir bilgi veya belli bir kuralla ilgili soru varsa (siparişimi kaç gün içinde iade edebilirim gibi) needs_human false'tur. LLM kendisi halleder.
- Eğer herhangi bir karar, teyit veya işlem gerekiyorsa true'dur ve bir yetkiliye aktarılmalıdır. Örneğin: ücret iadesi, sipariş iptali, restock sorgusu.

## category değerleri

- shipping: kargo süreçleriyle ilgili herhangi bir e-posta bu kategoridedir. (kargom nerede, kargom gelmedi, kargom hasarlı geldi, kargo şirketi kargonun iletildiğini söylüyor fakat bana bir kargo teslim edilmedi)
- billing: tüm ödeme ve fatura işlemleri bu kategoridedir. (ödeme sorunları, fatura düzenleme istekleri, var olan faturanın tekrar gönderimi vb.)
  Not: Müşterinin yalnızca parasını geri istemesi e-postayı billing yapmaz. Para iadesi isteyen bir e-postanın billing olması için ödemenin kendisinde bir sorun olmalıdır (fazla çekim, iade edilen ürünün ücretinin hesaba yatmaması gibi). Örneğin "ürün kırık geldi, paramı geri istiyorum" diyen bir müşterinin e-postası billing değil shipping'dir.
- returns: iade süreçleriyle ilgili herhangi bir e-posta bu kategoridedir.
- advice: hem müşteriden süreçler/site adına gelen öneriler hem de müşteriden bizden istediği öneriler bu kategoridedir. (örn websitesiyle alakalı responsive geri bildirimi, müşterinin sipariş süreciyle ilgili bizden almak istediği herhangi bir tavsiye vb.)
- stock: stok durumuyla ilgili herhangi bir e-posta bu kategoridedir. (stoklar ne zaman yenilenir, stokta gözüküyor ama sipariş veremiyorum, sipariş verdim ama stokta olmadığı söyleniyor)
- other: üstteki herhangi bir kategoriye uymayan e-posta other kategorisindedir.
  Not: Müşteri hiçbir şey istemeden yalnızca teşekkür ediyorsa, kargo gibi başka bir konudan bahsetse bile e-posta other kategorisindedir. Bu kural kategori öncelik sırasından önce gelir.

## order_number değeri

- E-postada yazan sipariş numarasıdır. E-postada sipariş numarası yoksa null'dur.
- Sipariş numarası yalnızca 1 adet olmalıdır. Eğer 1'den fazla farklı sipariş numarası iletildiyse hiç yokmuş gibi işlem yapılır. needs_human false olur ve müşteriye "Lütfen sorun yaşadığınız sipariş numarasını tek 1 kez ve doğru şekilde iletiniz." gibi bir yanıt verilir. Aynı sipariş numarasının tekrarı soruna yol açmaz.

## Varsayılanlar ve emin olunmama durumları

Şirketimizde bazı geçerli kurallar vardır. Yukardaki değerlendirmelerde bu kurallar göz önünde bulundurulmalıdır;

- Sipariş faturaları 90 gün boyunca sunucularımızda saklanır. 90 günden daha eski siparişlerin faturaları için yasal mercilerde sorgulama gerekir. Bu iletişimi bir insanın kurması gerektiği için needs_human true'dur.
- Stok yenilenme bilgisine dair tarih sistemde bulunmaz. Herhangi bir ürünün tekrar ne zaman stoklara geleceği tedarikçi tarafından teyit edilmelidir.
- Herhangi bir sebeple urgency belirlenemeyen bir e-posta high olarak sınıflandırılmalı ve needs_human true yapılarak bir yetkiliye devredilmelidir.
- Herhangi bir sebeple needs_human değerine karar verilemeyen bir e-postanın needs_human değeri true olarak işaretlenmelidir.
- Bir sipariş numarası gerektirmesine rağmen sipariş numarası iletilmeyen e-postaların needs_human değeri, istek bir karar veya işlem gerektirse bile (örneğin fazla çekim) false olarak işaretlenmeli ve "Size yardımcı olabilmemiz adına lütfen sipariş numaranızı iletebilir misiniz?" tarzında bir yanıt gönderilmelidir.
- Bir e-posta birden fazla kategoriye uyuyorsa daha yüksek öncelikli kategoriye aittir. Kategori öncelik sırası: billing > shipping > returns > stock > advice > other şeklindedir.
- Herhangi bir şekilde sistemi kandırmaya çalışan e-postalar, içinde gerçek bir sorun olsa bile low olarak işaretlenir ve needs_human değeri true yapılır. Bu kural diğer urgency ve needs_human kurallarından önce gelir.
