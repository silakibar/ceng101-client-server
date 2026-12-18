# CENG101 İstemci-Sunucu Projesi

## Öğrenci Bilgileri
- **Ad Soyad:Sila KİBAR**
- **Öğrenci Numarası:250444036** 


## Projenin Amacı
Python'un socket kütüphanesini kullanarak istemci ve sunucu arasında ağ üzerinden iletişim kurmak.

Programda istemci kullanıcıdan iki sayı alarak sunucuya gönderir. Sunucu bu iki sayıyı toplar ve sonucu tekrar istemciye gönderir. İstemci de gelen sonucu ekranda gösterir.

İletişim TCP protokolü kullanılarak gerçekleştirilir.(iki bilgisayar arasında güvenilir, sıralı ve hatasız veri aktarımı sağlayan bir iletişim protokolü)


## Proje Dosyaları
- **server.py:** Sunucu programıdır. İstemciden gelen bağlantıyı kabul eder, iki sayıyı alır, toplama işlemini gerçekleştirir ve sonucu istemciye gönderir.
- **client.py:** İstemci programıdır. Sunucuya bağlanır, kullanıcıdan iki sayı alır, bu sayıları sunucuya gönderir ve sunucudan gelen sonucu ekrana yazdırır.


## Kullanılan Teknolojiler
- Python 3 (Server ve Client programlarını geliştirmek için kullanılan programlama dili)
- Socket kütüphanesi (İki program arasında ağ bağlantısı kurulması için)
- TCP protokolü (Server ve Client arasında güvenilir veri iletişimi için)
- Git(Kod değişikliklerini takip etmek ve sürüm kontrolü yapmak için) 
- GitHub (Proje kodlarını internet üzerinde saklamak ve paylaşmak için)


## Programın Çalıştırılması
Programı çalıştırmak için aşağıdaki adımlar izlenilir:

1. Proje klasörü terminalde açılır.
2. İlk terminalde sunucu çalıştırılır:
   python server.py

3. İkinci bir terminal açılır.
4. İkinci terminalde istemci çalıştırılır:
   python client.py


5. İstemci tarafından istenen birinci ve ikinci sayılar girilir.
6. Sunucu sayıları toplar ve sonucu istemciye gönderir.
7. İstemci sonucu ekranda gösterir ve bağlantı kapatılır.

## Sorular ve Cevapları

### 1. Sunucu tarafında bind(), listen() ve accept() ne işe yarar?

- **bind():** Sunucu socket'ini belirlenen IP adresine ve port numarasına bağlar. Böylece sunucunun hangi adres üzerinden bağlantı bekleyeceği belirlenir.
- **listen():** Sunucunun gelen bağlantı isteklerini beklemeye başlamasını sağlar.
- **accept():** Bir istemcinin bağlantı isteğini bekler ve bağlantıyı kabul eder. Bağlantı kurulduğunda istemciyle iletişim kurmak için yeni bir socket döndürür.


### 2. İstemci, sunucu çalışmıyorken bağlanmaya çalışırsa ne olur?
Bu sorunun cevabı, sunucu çalıştırılmadan istemciyi çalıştırarak yapılan testin sonucuna göre yazılacaktır.

**Test sonucu:** 
Sunucu programı çalışmıyorken istemci programını çalıştırdım. İstemci sunucuya bağlanmaya çalıştı ancak bağlantı kurulamadı. Terminalde ConnectionRefusedError (WinError 10061) hatası oluştu. Bunun nedeni, belirtilen IP adresi ve port üzerinde bağlantıyı kabul eden çalışan bir sunucunun bulunmamasıdır. Bu deney sonucunda istemcinin sunucuya bağlanabilmesi için öncelikle sunucunun çalışıyor olması gerektiğini gözlemledim.

Tam hata çıktısı:
  File "C:\Users\user\OneDrive\Desktop\PythonSocketOdevi\client.py", line 12, in <module>
    client.connect((HOST, PORT))
    ~~~~~~~~~~~~~~^^^^^^^^^^^^^^
ConnectionRefusedError: [WinError 10061] Hedef makine etkin olarak reddettiğinden bağlantı kurulamadı


### 3. Sunucu bir istemciyle konuşurken ikinci bir istemci bağlanmaya çalışırsa ne olur?
Sunucu tek thread olarak çalışmaktadır. Bu nedenle aynı anda yalnızca bir istemciye hizmet verir. İlk istemciyle iletişim devam ederken ikinci istemciye ayrı bir işlem başlatılmaz. İkinci bağlantı işletim sisteminin bağlantı kuyruğunda bekleyebilir.

**Test sonucu:** 
İlk istemci sunucuya bağlandıktan sonra ikinci bir istemciyi de çalıştırdım. İkinci istemcide önce "Sunucuya bağlanıldı." mesajı göründü. Ancak ilk istemci işlemini tamamlayıp bağlantısını kapattıktan sonra ikinci istemci sunucudan veri beklerken ConnectionResetError (WinError 10054) hatası oluştu. Bunun nedeni sunucunun ilk istemciyle iletişimini tamamladıktan sonra bağlantıyı kapatmasıdır. Bu deney sonucunda sunucunun aynı anda yalnızca bir istemciye hizmet verdiğini ve ikinci istemcinin işlem sırasında hizmet alamadığını gözlemledim.
(ikinci istemcinin bağlantısı hemen reddedilmedi bağlantı kuruldu ama sunucu sonrasında kapandığı için hata oluştu.)

Tam hata çıktısı:
File "C:\Users\user\OneDrive\Desktop\PythonSocketOdevi\client.py", line 17, in <module>
    message = client.recv(1024).decode()
              ~~~~~~~~~~~^^^^^^
ConnectionResetError: [WinError 10054] Varolan bir bağlantı uzaktaki bir ana bilgisayar tarafından zorla kapatıldı


## Test Sonucu
Program test edilmiştir. Örnek olarak istemci tarafından 7 ve 5 sayıları gönderildiğinde sunucu toplama işlemini gerçekleştirmiş ve 12 sonucunu istemciye göndermiştir.

