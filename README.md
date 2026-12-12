# BLM101_25360859036_AyseBozdag
* Ad Soyad: **Ayşe Bozdağ**
* Öğrenci Numarası: **25360859036**
* Bölüm: **Bilgisayar Mühendisliği**

# Proje Konusu
Görsel Veri Temsili ve Piksel Sanatı (Metin tabanlı P3 PPM formatında görüntü matrisi ve piksel tabanlı görsel üretimi)

# Kurulum ve Çalıştırma
Bu proje için Python 3.x sürümü yeterlidir ve harici bir kütüphane kurulmasına gerek yoktur. Kodun çalıştırılması için önce depo bilgisayara klonlanır (git clone ), ardından proje klasörüne girilir (cd ). Daha sonra kaynak kod klasöründeki (src/ veya kodlar/) ana Python dosyası terminal üzerinden çalıştırılır; örneğin python src/main.py veya sistemdeki yapıya göre python3 src/main.py komutu kullanılır. Komuttaki dosya adını repodaki gerçek ana .py dosyasına göre yazmak gerekir.

# Kodun Mimarisi:
Program, dijital görüntülerin sayısal verilerden nasıl oluştuğunu göstermek amacıyla piksel matrisi ve metin tabanlı PPM (P3) dosya yapısına göre düzenlenmiştir. Yapı; girdi ve boyut bilgilerinin alındığı kısım, satır-sütun düzeninde RGB renk değerlerinin üretildiği kısım ve elde edilen verilerin .ppm dosyasına aktarıldığı kısım olmak üzere parçalara ayrılır.

# Fonksiyonların Amaçları: 
Desen veya renk üreten fonksiyon, seçilen şekil ya da piksel sanatı kuralına göre her piksel konumu için 0–255 aralığında kırmızı, yeşil ve mavi değerlerini hesaplar. Matris oluşturan fonksiyon, belirlenen genişlik ve yükseklik değerlerine göre satır ve sütun düzenini kurar ve renk verilerini sırayla yerleştirir. Dosya yazma fonksiyonu, P3 başlık satırlarını (P3, genişlik yükseklik ve maksimum değer 255) ve RGB sayılarını sırayla .ppm dosyasına kaydeder. Ana fonksiyon ise parametreleri yönetip renk matrisini üreterek çıktı dosyasının oluşturulmasını sağlar.

# Çalışma Mantığı:
Önce görüntünün genişliği, yüksekliği ve kanal başına en yüksek renk değeri olan 255 tanımlanır. Ardından iç içe döngülerle satır ve sütunlar yukarıdan aşağıya ve soldan sağa doğru taranır. Her piksel için kırmızı, yeşil ve mavi bileşenler (0–255) üretilir ve her hücre üç sayı ile ifade edilir. Son aşamada P3 başlığı ve üretilen tüm RGB değerleri metin dosyasına yazılarak görüntü dosyası elde edilir. 
