# Jüri demosu: 2-3 dakikalık akış

Akış yalnızca sitenin kendi bağlantılarıyla yürür; ayrı bir kılavuz ekranı yok. Adresler canlı sitenin köküne göredir: `https://yusufselimkirca.com/reviewradar/` + aşağıdaki `#/…` kısmı. Her adres doğrudan yapıştırılarak da açılır, geri ve ileri tuşları çalışır. Bir bağlantı sayfanın belirli bir parçasına gidiyorsa (konu başlığındaki oran, tablodaki ürün satırı, konu kartı, süzgeçli liste, Yöntem bölümü) o parça açılınca bir an lacivert zeminle vurgulanır, sonra kendiliğinden söner.

## Neden filtre kahve?

Demo kategorisi **Filtre kahve**. Seçim, her kategoride en sık 4 şikâyet için "saklanan örnek yorum o konunun ne kadarını kapsıyor?" sorusuyla yapıldı (her ürünün konudaki yaklaşık yorum sayısı, o üründe o konuya etiketli bir alıntı varsa "kapsanmış" sayıldı):

v23'ten (28 Kasım 2026) beri bütün kategorilerde yorumlar Claude ile etiketlendiği için alıntı kapsamı her yerde yüksek: en sık 4 şikâyette %96-100 (filtre kahve %99: tat %100, son kullanma tarihi %100, patlak paket %98, yanlış ürün %99). Eski sözlük döneminde filtre kahve %92 ile en iyisiydi, termos %38 ile en kötüsü.

Filtre kahvede şikâyet oranı %10 ve üstü olan her ürünün o konuda en az bir alıntısı var (tat 13/13, son kullanma tarihi 5/5, patlak paket 4/4, yanlış ürün 7/7). Yani jüri hangi ürüne tıklarsa tıklasın büyük ihtimalle müşterinin kendi cümlesini görür. Hikâyesi de net: büyük markada şikâyet satıcı ve lojistikten (son kullanma tarihi yakın ürün), KOBİ'de damak tadından geliyor. Ana sayfadaki "Örnekle başla" düğmesi bu kategoriye gider.

## Akış

Ekranların dili (v21, renkler v22): her sayfa tek büyük cümleyle açılır, altında o cümleyi gösteren resim (10 küçük yorum balonu, kaçı dolu) ve tam yüzde durur. Kırmızı şikâyet, yeşil müşterinin sevdiği, lacivert tıklanır demek; ana sayfada bu bir satırda yazar. Kehribar (turuncu-sarı) yalnızca "Ara" düğmesinde, "Örnekle başla" çerçevesinde ve yıldızda.

**1. Ana sayfa** `#/`
- Göster: lacivert bantta büyük arama kutusu (kehribar "Ara" düğmesi) ve altında örnek aramalar (termos, Karaca, sızdırıyor, tüylenme). Kategori kartlarında solda kategorinin fotoğrafı, yanında 1 numaralı şikâyeti ("Isıyı tutmuyor", 10 balondan yaklaşık 4'ü kırmızı, %39).
- Tıkla: arama kutusunun altındaki **"Örnekle başla: Filtre kahve"** bağlantısı.
- Söyle: "Rakip ürünlerin binlerce yorumunu tek tek okuduk; şimdi bir kategoriye bakalım."

**2. Kategori sayfası** `#/kategori/filtre-kahve`
- Göster: ilk ekrandaki cümle: "Filtre kahvede 1-2 yıldızlı yaklaşık her 3 yorumdan 1'inde aynı şikâyet var: Tadı ve aroması beklentiyi karşılamıyor." Yanında 10 balondan 3'ü kırmızı ve %33. Altında numaralı adımlar: 1 Sorun, 2 Kimde, 3 Ne yapmalı, 4 Ürünler, 5 Kontrol listesi.
- Göster: "1 Sorun ne?" adımındaki dört şikâyet (Tadı ve aroması beklentiyi karşılamıyor %33, Tarihi yaklaşmış ürün geliyor %20, Paketi patlak geliyor %15, Yanlış ya da farklı ürün geliyor %10).
- Tıkla: **"Tarihi yaklaşmış ürün geliyor %20"** satırı.
- Söyle: "Sayfa önce cevabı söylüyor. Şimdi ikinci şikâyete bakalım: bu %20 nereden geliyor?"

**3. Konu görünümü** `#/kategori/filtre-kahve/konu/skt`
- Göster: cümle "Bu şikâyet büyük marka ürünlerinde çok daha sık: büyük markada %31, KOBİ'de %1. En sık Tchibo Profesional 4x250 ürününde (%59)." ve iki çubuk (büyük marka %31, KOBİ %1). Aşağıda "Bu oran hangi ürünlerden oluşuyor?" tablosu: Tchibo Profesional %59 en üstte; altta toplam: yaklaşık 154,8 yorum ÷ 788 okunan 1-2 yıldızlı yorum = %20.
- Tıkla: tablodaki **"Tchibo Profesional Special Filtre Kahve 4x250 g"**.
- Söyle: "Bu sorun büyük markaların sorunu. KOBİ'nin en kolay farkı: taze kahve."

**4. Ürün sayfası, aynı konu** `#/urun/filtre-kahve/52915799/konu/skt`
- Göster: sayfa doğrudan konu kartında açılır: 10 balondan yaklaşık 6'sı kırmızı, bu üründe şikâyet oranı %59, müşterinin kendi cümlesi (ör. "ama son kullanma tarihi çok yakın. 4 paket olduğunu düşünürsek…"). Sayfanın başında hüküm: "Zayıf noktası: Son kullanma tarihi yakın geldi." (%59, kategoride %20); hükmün altında yazılı yorumların yıldızları tek çubukta (5'ten 1 yıldıza; 1 ve 2 yıldız kırmızı tonda, yüzdeleri altında).
- Tıkla (isteğe bağlı): **"Bu ürünün bütün yorumları Trendyol'da"** (yeni sekmede açılır).
- Söyle: "Her rakamın arkasında gerçek yorum var; isterseniz Trendyol'da kendiniz okuyabilirsiniz."

**5. Ne yapmalı?** Tarayıcının geri tuşuyla iki kez geri gel ya da kırıntıdaki "Filtre kahve"ye tıkla, sonra adım menüsünde **"3 Ne yapmalı"**.
- Göster: 2. öneri "Taze kahve en güçlü kozun", altında "Dayandığı şikâyet: Son kullanma tarihi yakın geldi %20". Önerilerin altında yeşil çubuklarla "Müşteriler neyi seviyor?" (telefonda ilk 4 satır, kalanı "Tümünü göster (6)").
- Söyle: "Öneriler şikâyete bağlı; oran tıklanınca aynı kanıta döner."

**6. Kapanış (süre kalırsa)** "2 Kimde var?" adımında cümle: "1-2 yıldız payı iki grupta yakın: büyük markada %8,0, KOBİ'de %7,2. En büyük fark Tadı kötü, aroması yok, ekşi şikâyetinde: büyük markada %18, KOBİ'de %57." Altındaki **KOBİ %7,2** rakamına tıkla.
- Adres: `#/kategori/filtre-kahve?sirala=cok&tip=kobi`
- Söyle: "KOBİ ürünleri, en çok 1-2 yıldız alandan başlayarak. Bu görünümün de kendi adresi var; satıcıya bağlantı olarak gönderilebilir."

## "Bu rakam nereden?" sorularına hangi tık

| Soru | Tık | Ne görünür |
|---|---|---|
| "%20 şikâyet oranı nereden?" | "1 Sorun ne?" adımındaki şikâyet satırı → `#/kategori/filtre-kahve/konu/skt` | Ürün ürün oran, okunan 1-2 yıldızlı yorum ve yaklaşık yorum; toplamı başlıktaki oranı verir. |
| "3'te 1 ne demek?" | Cümlenin altındaki %33 → `#/kategori/filtre-kahve/konu/tat`; hesap `#/yontem/cumle` | Cümle ekrandaki yüzdeyi söyler: onluğa yakınsa "10'da N", basit kesre yakınsa kesir (%33 → 3'te 1); resim tam payı gösterir; payda okunan 1-2 yıldızlı yorumlar. |
| "Bu ürün için ne yazmışlar?" | Konu tablosunda ürün adı → `#/urun/filtre-kahve/<ürün>/konu/<konu>` | O konuya etiketli saklanan alıntılar, yıldızıyla. Alıntı yoksa site bunu yazar ve Trendyol bağlantısı verir. |
| "%7,7 (1-2 yıldız payı) nereden?" | "1 Sorun ne?" adımındaki %7,7 → `#/kategori/filtre-kahve?sirala=cok` | Ürünler 1-2 yıldız payına göre sıralı; her kartta ürünün payı. Hesap: "?" düğmesi ve `#/yontem/yildiz`. |
| "2 / 1.300 ne demek?" | "1 Sorun ne?" adımındaki 2 / 1.300 → `#/yontem/iki-ornek` | Neden iki ayrı örnek okunduğu: "Önerilen" sıralamada düşük puanlı yorum neredeyse hiç görünmüyor. |
| "KOBİ ile büyük marka farkı nereden?" | "2 Kimde var?" adımındaki %8,0 / %7,2 ya da "Aynı şikâyet, iki grupta" satırı | O tipin ürünleri ya da konunun segment ara toplamları. |
| "Öneri neye dayanıyor?" | Önerinin altındaki konu bağlantısı | Konu görünümü; eşlemenin nasıl yapıldığı `#/yontem/oneri`. |
| "Yorumlar gerçek mi, tarihleri ne?" | Ürün sayfasında "Trendyol'da" bağlantısı; `#/yontem/alinti` | Alıntılar kelimesi kelimesine; tarih saklanmadı, bunu Yöntem açıkça yazar. |
| "Ana sayfadaki 578.743 nereden?" | Ana sayfadaki rakam → `#/yontem/yildiz` | Yöntem sayfası, rakamlar veriden canlı hesaplanır. |
| "Hangi kategoriye girmeli?" | Üst menü → `#/firsat` | Başta cümle ve seçili ağırlıkla ilk üç kategori, her biri puanın kendi ölçütünden tek cümlelik gerekçeyle ("Dengeli": Yüz serumu 84, Telefon kılıfı 72, Filtre kahve 62). Altında bütün kategoriler tek tabloda; hücreler ilgili kategori görünümüne gider. |

## Hazırlık

- Sunumdan önce siteyi bir kez aç (veri dosyaları önbelleğe girsin) ve temayı "Açık" seç.
- Telefonda göstereceksen aynı akış çalışır; konu tablosu satır satır kart olarak görünür. Telefonda sayfalar kısa tutulur: kategori sayfasında ürünler satır kart ve ilk 4'ü görünür ("Tüm ürünleri göster (13)"), 5. adım kontrol listesi kapalı gelir (başlığında "0 / 11 işaretlendi", dokununca açılır); Yöntem'de bölümler kapalı, içindekilerden dokunulan açılır; fırsatta ilk üç kategori kart, kalanı kısa satır (dokununca ayrıntı). 1-3. adımlar ve baştaki cümle her zaman açık.
- Karşılaştırma çubuğu açıksa "Temizle" ile kapat; ekranın altını kaplamasın.
