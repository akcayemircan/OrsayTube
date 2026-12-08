# OrsayTube

[English](../../README.md)

OrsayTube, Samsung Orsay TV’de, Android TV’de veya TV tarayıcısında YouTube oynatır. Android telefondaki uygulama sunucuyu çalıştırır, TV ise ev ağı üzerinden telefona bağlanır.

## İndirme

Dosyaları [son sürüm sayfasından](../../../../releases/latest) indirebilirsin.

| Dosya | Ne işe yarar? |
| --- | --- |
| Telefon APK’sı | Android telefonda sunucuyu çalıştırır |
| Android TV APK’sı | Android TV veya Google TV’yi telefona bağlar |
| Samsung Orsay kurulum ZIP’i | Smart Hub’daki `develop` hesabıyla widget kurar |
| Tam paket ZIP’i | APK’ları, widget kurulumunu, kaynak kodu ve belgeleri içerir |

## Kurulum

1. APK’yı telefona kurup OrsayTube’u aç. Telefonu ve TV’yi aynı ağa bağla.
2. Android TV’de TV APK’sını kurup aç. Telefon bulunamazsa sunucu adresini elle gir.
3. TV tarayıcısında telefonda görünen adresi aç. Örneğin `http://192.168.1.5:8080`.
4. Samsung Orsay widget’ını kurmak için [kurulum rehberindeki](INSTALL.md) Smart Hub adımlarını izle.

v4.7, A.U sarısını ve lacivertini telefon uygulamasına, Android TV simgesine ve Samsung Orsay widget’ına getirir. Telefon APK’sını aynı paket kimliği ve imza ile önceki sürümün üzerine kurabilirsin.

## Nasıl çalışır?

Telefon arama ve akış çözümleme için NewPipe Extractor’ı kullanır. TV, telefondaki yerel sunucuya bağlanır. TV oynatıcısı MP4’e öncelik verir ve uygun akış varsa 720p sunar. Eski TV tarayıcılarında arayüz kumandayla kullanılabilir.

## Kaynak kodu ve derleme

- [mobile/](../../mobile/) telefon uygulamasını, web arayüzünü, gömülü TV APK’sını, widget’ı ve Java bağımlılıklarını içerir.
- [samsung-widget/](../../samsung-widget/) Samsung Orsay widget kaynaklarını içerir.
- [extractor-patch/](../../extractor-patch/) NewPipe Extractor yamasını içerir.
- [scripts/](../../scripts/) derleme betiklerini içerir.

Telefon APK’sı için JDK 21, Android build tools 34 veya üzeri, Android platform 33 ve R8 gerekir. [Derleme betiğine](../../scripts/build_apk_orsaytube.sh) göre `SDK`, `JDK` ve `R8` yollarını ayarla. Android TV APK’sını derlemek için ayrı TV kaynak ağacını `TVAPK_SRC` ile belirt. [Widget betiği](../../scripts/build_widget.py) widget ZIP’ini ve bilgisayardan kurulum dosyalarını üretir.

## Krediler

Telefon sunucusunun ve WebView’in mimarisinde [diekaiju/localtube](https://github.com/diekaiju/localtube) projesinden esinlenildi. Arama ve akış çözümlemede [NewPipe Extractor](https://github.com/TeamNewPipe/NewPipeExtractor) kullanılıyor. Ayrıntılar [üçüncü taraf bildirimlerinde](LICENSE-NOTICE.txt).
