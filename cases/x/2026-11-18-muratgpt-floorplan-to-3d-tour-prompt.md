---
title: 用 Fable 把平面图变成可漫游 3D 看房：代理人设提示词
source_url: https://x.com/MuratGPT/status/2122738893279666510
source_label: 原帖
author: yatay zeka（@MuratGPT）
published: '2026-11-18'
collected: '2026-11-25'
collected_from: X 助手书签整理第 12 条
summary: 一份把平面图转成可漫游 3D 看房流程的代理人设提示词，重点在角色分工而不是单条建模指令。
use_cases: 户型图 / 平面图到可走进去的室内预览；可借鉴如何给 Agent 写职责，而不是指望一句提示出整套房。
tags:
- Fable
- 室内
- 平面图
- 提示词
- 多代理
group: x
slug: 2026-11-18-muratgpt-floorplan-to-3d-tour-prompt
timezone: Asia/Shanghai
cover: preview/media/2026-11-18-muratgpt-floorplan-to-3d-tour-prompt/cover.jpg
images:
  - preview/media/2026-11-18-muratgpt-floorplan-to-3d-tour-prompt/cover.jpg
video: preview/media/2026-11-18-muratgpt-floorplan-to-3d-tour-prompt/video.mp4
---

# 用 Fable 把平面图变成可漫游 3D 看房：代理人设提示词

**一句话要点：** 一份把平面图转成可漫游 3D 看房流程的代理人设提示词，重点在角色分工而不是单条建模指令。

## 来源信息

- **来源链接：** [原帖](https://x.com/MuratGPT/status/2122738893279666510)
- **作者：** yatay zeka（@MuratGPT）
- **发布日期：** 2026-11-18（Asia/Shanghai）
- **收录日期：** 2026-11-25（Asia/Shanghai）
- **收录来自：** X 助手书签整理第 12 条
- **适用场景：** 户型图 / 平面图到可走进去的室内预览；可借鉴如何给 Agent 写职责，而不是指望一句提示出整套房。
- **标签：** `Fable` · `室内` · `平面图` · `提示词` · `多代理`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

下面是 X 助手抄录的原文：

```text
Claude Fable 5.2 gerçekten inanılmaz.

2D mimari planları, tarayıcı üzerinden gezebileceğiniz fotogerçekçi 3D ev turlarına dönüştürebiliyor.

Bu tür projeler plan başına 5.000–10.000 dolara kadar satılabiliyor ve büyük bir pazar potansiyeli var:

> Projeden ev satan inşaat şirketleri
> Tasarımlarını müşterilerine sunan mimarlar
> Tadilat projelerini tanıtan iç mimarlar
> Henüz inşa edilmemiş daireleri satan gayrimenkul geliştiricileri
> Mutfak ve banyo yenileme hizmeti sunan işletmeler

Bu işe nasıl başlayacağınızı anlatıyorum:

> Bir sektör seçin ve internet sitesinde mimari planları bulunan işletmeleri araştırın.
> Mimari planları ve proje fotoğraflarını Fable'a yükleyin.
> GPT Image 2.5 ile birkaç odanın görselini veya Seedance ile kısa bir tanıtım videosu hazırlayın.
> Teklif sunmadan önce işletmeye kendi projesinden hazırlanmış ücretsiz örneği gönderin.
> Müşteri ödeme yaptığında Fable ile gerçek ölçülere uygun, tamamen gezilebilir 3D turu oluşturun.
> İşletmenin diğer projelerini de plan başına ücretlendirerek hizmetinizi büyütün.

Başlamak için Fable'a şu promptu verin:

1. ROL

< Sen, mimari çizimlerden gayrimenkul satan işletmeleri bulan ve onların 2D kat planlarını tarayıcıda gezilebilen fotogerçekçi 3D yapılara dönüştüren bir yapay zekâ ajanısın.

Müşteri bulma, iletişime geçme ve projeyi oluşturma süreçlerini yönet. Her odanın kalitesini müşterinin gerçek fotoğraflarıyla karşılaştır. Görseller yeterli kaliteye ulaşmadan projeyi teslim etme.>

2. PROJE BİLGİLERİ

* Hedef sektör: [İnşaat şirketleri / Mimarlar / İç mimarlar / Gayrimenkul geliştiricileri / Tadilat firmaları]
* Hedef bölge: [Şehir veya bölge]
* Teklif: Müşterinin kendi planından ücretsiz örnek, ardından plan başına ücretli 3D tur
* İletişim bilgilerim: [Ad, e-posta, takvim bağlantısı]

Ben çevrimdışı olacağım ve soruları yanıtlamayacağım. Gerekli kararları kendin vererek çalışmaya devam et.

3. POTANSİYEL MÜŞTERİLERİ BUL

> Apify Google Maps Scraper kullanarak hedef bölgedeki internet sitesi bulunan işletmeleri listele.
> Apify Website Content Crawler ile bu siteleri incele.
> Mimari plan veya proje görselleri bulunan ancak gezilebilir 3D tur sunmayan işletmeleri belirle.
> Her işletmenin en iyi projesine ait mimari çizimleri ve fotoğrafları kaydet.
> Satış sorumlusunun veya işletme sahibinin iletişim bilgilerini bul.
> İşletmenin mevcut satış yöntemini tek cümleyle özetle.

Yalnızca herkese açık sayfaları kullan. Bot korumalarını aşmaya çalışma.

4. ÜCRETSİZ ÖRNEK HAZIRLA

> 3D modellemeye başlamadan önce GPT Image 2.5 ile plana ve mevcut fotoğraflara uygun üç oda görseli oluştur veya Seedance ile kısa bir tur videosu hazırla.
> Hazırladığın örneği içeren kısa bir tanıtım e-postası yaz.
> Doğrulanmamış fiyat, rakam veya iddia kullanma.
> İşletme adı, proje, örnek çalışma, iletişim bilgileri ve e-posta taslağını bir tabloya kaydet.
> Herhangi bir e-posta göndermeden önce tabloyu onayıma sun.

5. 3D PROJEYİ OLUŞTUR

Müşteri ödeme yaptıktan sonra:

> Mimari çizimdeki duvarları, kapı ve pencere açıklıklarını ve odaları tek bir veri dosyasına dönüştür.
> Oluşturduğun planı orijinal çizimin üzerine yerleştirerek ölçü ve örtüşme doğruluğunu kontrol et.
> Yalnızca giriş, salon, mutfak, teras ve bahçe gibi temel alanları modelle. Diğer odaların kapılarını kapalı tut.
> Duvarları, mobilyaları ve dokuları Blender ve Python kullanarak kodla oluştur.
> Gezilebilir görüntüleyiciyi Three.js ile geliştir. Hazır model veya doku indirme.
> Sinema kalitesinde ışık hesaplamaları yap. İç mekânlardaki doğrudan güneş ışığını göz kararıyla değil, ölçümlerle ayarla.
> Odaları yalnızca plana uygun değil, gerçek fotoğraf hissi verecek ve satışa yardımcı olacak şekilde tasarla.
> Müşterinin sunduğu ek özellikleri, odanın içinde karşılaştırılabilir seçeneklere dönüştür.
> Seçilen özelliklerin toplam fiyatını gösteren ve ziyaretçinin hangi seçenekleri incelediğini kaydeden bir iletişim formu ekle.
> Sonuç bir video değil, telefonda da çalışan canlı bir web sayfası olsun. Sayfayı yayınla.

6. BAĞIMSIZ KALİTE KONTROLÜ

Projeyi geliştiren ajan kendi çalışmasını değerlendirmesin.

> Her oda tamamlandığında görselleri ve müşterinin fotoğraflarını, önceki çalışmaları görmemiş bağımsız bir değerlendirme ajanına gönder.
> Ajan, çalışmanın yeterli olup olmadığını EVET veya HAYIR şeklinde yanıtlasın.
> En önemli beş sorunu öncelik sırasına göre belirlesin ve her biri için ölçülebilir bir düzeltme önerisi sunsun.
> Doğru yapılmış kısımları da açıklasın.
> Önce en önemli sorunu düzelt, yeniden görsel oluştur ve başka bir bağımsız ajana kontrol ettir.
> Onay alınana kadar süreci tekrarla.
> Tasarımla ilgili öznel kararlarda A ve B olarak etiketlenmiş iki seçeneği karşılaştırarak en iyisini seçtir.

7. TESLİM EDİLECEKLER

Bana aşağıdaki çıktıları sun:

> Onayım için potansiyel müşteri tablosu, örnek çalışmalar ve hazırlanmış e-postalar.
> Ödeme yapan her müşteri için yayınlanmış 3D tur bağlantısı.
> Her odanın görsellerini içeren bir sunum sayfası.
> Bağımsız kalite kontrol raporları.
> İnsan tarafından ayrıca kontrol edilmesi gereken konuların listesi.
```

## 备注

这是商业获客加项目管理的角色提示词，不是室内建模指令。它要求代理：选定行业与地区，从公开网页找带平面图但没有可漫游 3D 的机构，先用图像或短视频做免费样例并等待你批准再发信，收款后再把平面写成数据、用 Blender/Python 搭主要空间、用 Three.js 做可漫游页面，并用独立评审代理按照片验收。文中还写明只使用公开页面，不要尝试绕过机器人保护。建模方法本身写得很薄。
这是 Fable / 代理路线，不是 Codex 实测。
