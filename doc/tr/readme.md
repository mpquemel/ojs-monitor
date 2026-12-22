# OJS Monitor Reader — Kullanım Kılavuzu

**Sürüm 1.0.0** · Yazar: **Melhym Quemel** — [mpquemel@gmail.com](mailto:mpquemel@gmail.com) · [Proje sayfası](https://github.com/mpquemel/ojs-monitor)

## 1. Açıklama

**OJS Monitor Reader** (`ojs_monitor`), **Open Journal Systems (OJS)** platformu üzerine kurulu bilimsel dergilerin klavye odaklı ve erişilebilir biçimde okunmasını, izlenmesini ve aranmasını sağlayan bir NVDA eklentisidir.

Tek bir kısayolla şunları yapabilirsiniz:

- Yapılandırılmış herhangi bir dergi için ekran okuyucu dostu, yapılandırılmış bir **OJS Panosu** açabilirsiniz.
- **Özel makale gönderilerinizi** (OJS 3.x API anahtarı aracılığıyla) editoryal iş akışı aşamasına göre gruplanmış biçimde; editoryal durum, tarihler, DOI, sayfalar, anahtar sözcükler, konular, lisans, PDF/dizgi bağlantıları ve genişletilebilir özetlerle birlikte takip edebilirsiniz.
- **Yayımlanmış dergi sayılarına** göz atabilir ve OJS REST API veya RSS/Atom akışlarından son makaleleri okuyabilirsiniz.
- İsteğe bağlı yıl ve alan filtreleriyle izlenen veya kayıtlı tüm dergiler genelinde **paralel genel arama** çalıştırabilirsiniz.
- Dergi URL'lerini ve API anahtarlarını doğrudan NVDA Ayarları'ndan doğrulayabilir, dergi listenizi varsayılan olarak API anahtarlarını sızdırmadan JSON biçiminde içe veya dışa aktarabilirsiniz.

## 2. Gereksinimler

- **NVDA 2026.1 veya üzeri** (Python 3.13, 64-bit).
- **Windows 10 veya üzeri**.
- Yapılandırılmış OJS dergilerine erişmek için **etkin İnternet bağlantısı**.
- **OJS 3.x API anahtarı** (isteğe bağlı — yalnızca özel gönderileri görüntülemek için gereklidir).

## 3. Kurulum

1. `ojs_monitor-1.0.0.nvda-addon` paketini indirin.
2. Dosyayı doğrudan açın veya **NVDA menüsü → Araçlar → Eklenti Mağazası → Harici kaynaktan kur** yolunu izleyerek indirilen dosyayı seçin.
3. Kurulum istemini onaylayın ve istendiğinde NVDA'yı yeniden başlatın.

## 4. Komutlar ve Klavye Kısayolları

| Kısayol | Kategori | Eylem |
|---|---|---|
| **NVDA+Shift+O** | OJS Monitor | OJS Monitor dergi seçici ve genel arama iletişim kutusunu açar. |

Bu hareketi dilediğiniz zaman **NVDA menüsü → Tercihler → Girdi Hareketleri → OJS Monitor** yolundan özelleştirebilirsiniz.

## 5. Adım Adım Yapılandırma

1. **NVDA+N**, ardından **T**, ardından **A** tuşlarına basarak (veya **NVDA+Control+G** ile) NVDA Ayarları'nı açın.
2. Kategori listesinde **OJS Monitor - Yönetici** öğesini seçin.
3. **Genel Ayarlar** altında otomatik izleme tercihlerini ve denetim aralığını (dakika cinsinden, 1 ile 1440 arası) yapılandırın.
4. **Kayıtlı Dergiler** altında ilk derginizi kaydetmek için **Ekle** düğmesine tıklayın (veya **Alt+E** tuşlarına basın).
5. İletişim kutusundaki alanları doldurun:
   - **Dergi Adı**: Dergi için anlaşılır bir ad, örneğin: `Brazilian Journal of Information Science`.
   - **URL**: OJS dergisinin `http://` veya `https://` ile başlayan temel adresi, örneğin: `https://revistas.example.edu/index.php/bjis`.
   - **API Anahtarı (İsteğe Bağlı)**: Kendi gönderilerinizi izlemek istiyorsanız kişisel OJS API anahtarınızı yapıştırın. Yalnızca herkese açık okuma için boş bırakın.
   - **Güncellemeleri izle**: “Yalnızca izlenen dergiler” aramasına bu derginin dahil edilmesi için işaretli bırakın.
6. Derginin erişilebilir olduğunu ve API anahtarının kabul edildiğini anında doğrulamak için **Bağlantıyı Sına / API Anahtarını Doğrula** düğmesine tıklayın.
7. Dergiyi eklemek için **Tamam** düğmesine, ardından değişiklikleri kaydetmek için NVDA Ayarları'nda **Tamam** düğmesine basın.

Listedeki herhangi bir kayıtlı dergiyi seçip dilediğiniz zaman **Düzenle**, **Kaldır** (dergi adıyla onay ister) veya **Seçileni Sına** seçeneklerini kullanabilirsiniz.

## 6. OJS API Anahtarı Nasıl Alınır

API anahtarı, herkese açık sayıları ve son makaleleri okumak için **isteğe bağlıdır**; Özel Pano'daki **Gönderilerim** bölümünü görüntülemek için ise **gereklidir**.

Bir OJS 3.x dergisinde API anahtarı oluşturmak için:

1. Web tarayıcınızda yazar, hakem veya editör hesabınızla dergi web sitesinde oturum açın.
2. Kullanıcı profilinizi açın (genellikle sağ üst menüde → **Profili Düzenle**).
3. **API Anahtarı** sekmesine gidin.
4. API erişimini etkinleştirme seçeneğini işaretleyin ve **Yeni API anahtarı oluştur** düğmesine tıklayın (veya mevcut anahtarı kopyalayın).
5. Dergi web sitesindeki profilinizi kaydedin.
6. Anahtarı **NVDA Ayarları → OJS Monitor - Yönetici** içindeki **API Anahtarı (İsteğe Bağlı)** alanına yapıştırın.
7. Sunucunun geçerli bir yanıt döndürdüğünü (HTTP 401 veya 403 hatası olmadığını) doğrulamak için **Bağlantıyı Sına / API Anahtarını Doğrula** düğmesine tıklayın.

## 7. OJS Panosunu Kullanma

**OJS Monitor - Okuyucu** iletişim kutusunu açmak için **NVDA+Shift+O** tuşlarına basın, bir dergi seçin ve **Enter** tuşuna basın (veya **Oku / Göz At** düğmesine tıklayın).

### 7.1 API Anahtarıyla Dergi Okuma (Özel Pano)

Seçilen dergi için bir API anahtarı yapılandırılmışsa OJS Monitor, `<Dergi Adı> — OJS Panosu` başlıklı erişilebilir bir NVDA tarama kipi HTML penceresinde doğrudan **Özel Pano**'yu açar.

Pano katı bir başlık hiyerarşisiyle (`h1` dergi için, `h2` her bölüm için, `h3` her öğe için) düzenlenmiştir ve süsleyici emoji içermez:

- **Üst Bilgi**: Dergi adı, tıklanabilir URL, kip göstergesi (`Özel Pano`), NVDA dilinizde biçimlendirilmiş sorgulama tarih ve saati ile varsa dergi açıklaması.
- **Bölüm 1 — Gönderilerim** (ilk olarak gösterilir):
  - Aşama özet sayısını gösterir (örneğin: `3 gönderi: 1 (Dış Değerlendirme), 2 (Yayına Hazırlık)`).
  - Gönderileri iş akışı aşamasına göre gruplanmış biçimde listeler. Her kayıt gönderi `#id` numarasını ve iş akışı bağlantısını, yazarları, iş akışı aşamasını ve durum etiketini, gönderim tarihini, son etkinlik tarihini, genişletilebilir özeti (`Tam Özeti Oku`) ve — OJS 3.x tarafından sağlandığında — yayımlanma tarihini, DOI bilgisini, sayfaları, dili, anahtar sözcükleri, konuları, yayımlanan URL'yi, lisans bağlantısını ve doğrudan dizgi/PDF bağlantılarını içerir.
- **Bölüm 2 — Dergideki Son Makaleler** (gönderilerden sonra gösterilir):
  - Makale sayısını ve tıklanabilir başlık, yazarlar, yayımlanma tarihi, kısa özet ve genişletilebilir tam özet içeren her son yayını gösterir. (veriler OJS API'sinden geldiğinde genişletilebilir tam özet görünür; RSS/Atom akışları genellikle yalnızca kısa özet sağlar)

### 7.2 API Anahtarı Olmadan Dergi Okuma (Sayı Tarayıcısı ve Akış Yedeği)

1. Eklenti, OJS REST API aracılığıyla derginin yayımlanmış sayılarını sorgular.
2. Sayılar listelenirse **Okunacak Sayıyı Seçin** iletişim kutusu açılır. Bir sayı seçin ve makalelerini panoda yüklemek için **Enter** tuşuna basın.
3. Dergi, sayı arşivi API'sini kısıtlıyorsa (ağ hatası olmadan boş liste döndürüyorsa), NVDA *"Arşiv erişimi kısıtlı. Son makaleler yükleniyor..."* duyurusunu yapar ve derginin RSS/Atom akışından son makaleleri otomatik olarak yükler.
4. Gerçek bir ağ veya sunucu hatası oluşursa (zaman aşımı, DNS hatası, HTTP 500), NVDA arşivlerin kısıtlı olduğunu iddia etmek yerine tam hatayı duyurur.

### 7.3 NVDA Tarama Kipi ile Panoda Gezinme

Pano penceresinin içinde standart NVDA Tarama Kipi tuşlarını kullanın:

- **H** / **Shift+H**: Başlıklar arasında geçiş yapar.
- **2**: Ana bölümler arasında atlar (*Gönderilerim*, *Dergideki Son Makaleler*).
- **3**: Bir gönderiden veya makaleden diğerine geçer.
- **K**: Bağlantılara atlar (makale sayfaları, iş akışı sayfaları, PDF dizgileri, lisanslar).
- **Tam Özeti Oku** üzerinde **Enter** veya **Boşluk**: Özeti genişletir veya daraltır.
- **Escape**: Pano penceresini kapatır.

## 8. Genel Arama ve Filtreler

Genel arama, dergi başına tek bir hafif ağ isteği kullanarak birden fazla dergiyi paralel olarak sorgulamanıza olanak tanır.

### Adım Adım Örnek

1. **NVDA+Shift+O** tuşlarına basın.
2. **Genel Arama...** düğmesine tıklayın (veya **Alt+G** tuşlarına basın).
3. **OJS Arama Motoru** penceresinde:
   - **Aranacak terim**: Bir anahtar sözcük veya ifade yazın, örneğin `accessibility`.
   - **Yıl filtresi (isteğe bağlı, örn. 2026)**: Tüm yıllar için boş bırakın veya `2026` gibi dört basamaklı bir yıl girin.
   - **Arama Kapsamı**: **Yalnızca izlenen dergiler** veya **Kayıtlı tüm dergiler** seçeneğini belirleyin.
   - **Alanlarda ara**: **Başlık**, **Yazarlar**, **Kısa Özet** ve **Özet** onay kutularını işaretleyin veya işaretini kaldırın (varsayılan olarak dördü de işaretlidir).
4. **Enter** tuşuna basın. NVDA aramanın başladığını duyurur, arama tamamlanana kadar sessiz kalır ve ardından toplam eşleşme sayısını ve varsa dergi hatalarını duyurur.
5. Sonuçlar erişilebilir bir HTML penceresinde açılır:
   - Üst bilgi aranan terimi, etkin filtreleri, toplam eşleşmeleri ve sorgulama zamanını gösterir.
   - Her dergi kendi tam durumunu bildiren bir `h2` bölümü alır: `N sonuç bulundu`, `0 sonuç bulundu` veya `ağ hatası: <neden>` — başarısız olan dergiler asla sessizce gizlenmez.
   - Eşleşen makaleler `h3` bağlantıları, yazarlar, tarihler, kısa özetler ve genişletilebilir özetlerle birlikte kronolojik sırayla (en yenisi önce) listelenir.

## 9. Dergi Listelerini İçe ve Dışa Aktarma

**NVDA Ayarları → OJS Monitor - Yönetici** içinde:

- **Listeyi Dışa Aktar...**: Kayıtlı dergilerinizi bir `.json` dosyasına kaydeder ve kaç derginin dışa aktarıldığını bildirir.
  - **Güvenlik varsayılanı**: Dergi listenizi güvenle paylaşabilmeniz için API anahtarları dışa aktarılan dosyalardan varsayılan olarak **hariç tutulur**. Yalnızca kişisel şifreli veya özel bir yedek oluştururken **Dışa aktarırken API anahtarlarını dahil et** seçeneğini işaretleyin.
- **Listeyi İçe Aktar...**: Bir `.json` dosyasından dergileri yükler, URL'leri doğrular, yinelenenleri atlar ve kaç yeni derginin içe aktarıldığını bildirir.

Örnek JSON yapısı:

```json
[
    {
        "name": "Brazilian Journal of Information Science",
        "url": "https://revistas.example.edu/index.php/bjis",
        "enabled": true
    }
]
```

## 10. Gizlilik ve Ağ Kullanımı

- Eklenti yalnızca açıkça yapılandırdığınız OJS dergi URL'lerine bağlanır.
- Bir dergi için API anahtarı yapılandırıldığında, bu anahtar yalnızca ilgili derginin sunucusuna `Authorization: Bearer <key>` HTTP üst bilgisi aracılığıyla gönderilir.
- Hiçbir telemetri, analiz veya harici üçüncü taraf izlemesi yapılmaz.
- Yerel ayarlar NVDA kullanıcı yapılandırma dizininizde (`ojs_monitor_storage.json`) saklanır. NVDA güvenli kipinde veya diske yazmaya izin verilmediğinde (`shouldWriteToDisk()` işlevi `False` döndürdüğünde), eklenti diske yazmaktan kaçınır.

## 11. Sınırlamalar

- **Özel Pano** ve **Sayı Tarayıcısı**, OJS 3.x REST API'sine (`/api/v1/submissions` ve `/api/v1/issues`) dayanır. Daha eski OJS 2.x kurulumları veya REST API'si devre dışı bırakılmış dergiler, herkese açık makaleler için RSS/Atom akışlarına geri döner.
- **Genel Arama**, dergi başına tek bir hafif istek gerçekleştirir (herkese açık dergiler için RSS2 akışı veya API anahtarı ayarlıysa `/api/v1/submissions`); bu nedenle arama kapsamı her derginin akışı veya API'si tarafından sunulan öğelere bağlıdır.
- **Otomatik arka plan güncelleme bildirimleri**, gelecek bir sürüm için genel ayarlarda ayrılmıştır ve henüz arka planda açılır uyarılar göndermez.

## 12. Sorun Giderme

- **Kimlik doğrulama başarısız oldu (HTTP 401)**: API anahtarınız geçersiz veya süresi dolmuş. OJS profilinizde yeni bir API anahtarı oluşturun ve NVDA Ayarları'nda güncelleyin.
- **Erişim reddedildi (HTTP 403)**: OJS hesabınız veya API anahtarınız istenen uç noktaya erişim iznine sahip değil.
- **Geçersiz URL. http:// veya https:// kullanın**: Dergi adresinin `https://` (veya `http://`) ile başladığından ve geçerli bir alan adı içerdiğinden emin olun.
- **RSS akışı bulunamadı**: Bazı dergiler WebFeedGatewayPlugin eklentisini devre dışı bırakır. Yalnızca herkese açık okuma yapmanız gerekiyorsa dergi URL'sini doğrudan RSS veya Atom akış URL'sine yönlendirmeyi deneyin ya da bir hesabınız varsa API anahtarı yapılandırın.
- **Bağlantı hatası / Zaman aşımı**: İnternet bağlantınızı kontrol edin veya dergi sunucusunun şu anda çevrimiçi olduğunu tarayıcıda doğrulayın.

## 13. Lisans ve Yazar

- **Sürüm**: 1.0.0
- **Yazar**: Melhym Quemel ([mpquemel@gmail.com](mailto:mpquemel@gmail.com))
- **Depo**: [https://github.com/mpquemel/ojs-monitor](https://github.com/mpquemel/ojs-monitor)
- **Lisans**: GNU General Public License v2.0 (GPL-2.0)
