<p align="center">
  <a href="#gpu-olmadan-dene"><img src="docs/images/banner.webp" alt="Docs over Priors. Ezberine değil, belgeye bak. SciPy 1.15 scipy.signal.daub işlevini kaldırdı: Ministral 3 8B onu yine de çağırıp ImportError alıyor, adaptör notu okuyup testi geçiyor." width="100%"></a>
</p>

<p align="center">
  <a href="README.md">English</a> · <b>Türkçe</b>
</p>

<p align="center">
  <a href="https://huggingface.co/emreocell/docs-over-priors-ministral3-8b-lora"><img src="https://img.shields.io/badge/model-Hugging_Face-2b5fe0?style=flat-square&labelColor=0b0e14&logo=huggingface&logoColor=white" alt="Model on Hugging Face"></a>
  <a href="https://huggingface.co/datasets/emreocell/docs-over-priors-sft-data"><img src="https://img.shields.io/badge/dataset-6%2C979_rows-2b5fe0?style=flat-square&labelColor=0b0e14&logo=huggingface&logoColor=white" alt="Dataset: 6,979 rows"></a>
  <a href="https://emreocel.com/projeler/docs-over-priors/"><img src="https://img.shields.io/badge/write--up-emreocel.com-2b5fe0?style=flat-square&labelColor=0b0e14" alt="Write-up on emreocel.com"></a>
  <a href="https://docs-over-priors.lovable.app"><img src="https://img.shields.io/badge/site-lovable.app-2b5fe0?style=flat-square&labelColor=0b0e14" alt="Project site on lovable.app"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-2b5fe0?style=flat-square&labelColor=0b0e14" alt="License: Apache 2.0"></a>
</p>

<p align="center">
  <a href="#tek-istek-iki-cevap">Örnek</a> ·
  <a href="#sonuçlar">Sonuçlar</a> ·
  <a href="#nasıl-çalışıyor">Nasıl çalışıyor</a> ·
  <a href="#gpu-olmadan-dene">Dene</a> ·
  <a href="#sayıları-yeniden-üret">Yeniden üret</a> ·
  <a href="#sınırlar">Sınırlar</a>
</p>

Kütüphaneler değişir. Kod yazan modeller eski sürümü hatırlar ve yeni belge isteğin içinde dursa bile çoğu zaman eskisini yazar.

**Docs over Priors** bu alışkanlığı eğitimle azaltır. Ministral 3 8B için küçük bir adaptördür ve onu üreten her şeyle birlikte gelir: görev üreticisi, eğitim verisi, ölçümler ve yol açtığı yan etkiler.

## Tek istek, iki cevap

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/example-dark.webp">
  <img src="docs/images/example-light.webp" alt="İki modele de scipy.signal.daub işlevinin SciPy 1.15.0 ile kaldırıldığı söyleniyor. Ministral 3 8B onu dosyanın başında çağırıp ImportError alıyor. Adaptörle yazılan kod, değişikliği söyleyen bir yorumla başlıyor ve doğru sonucu veriyor." width="100%">
</picture>

İki cevap da gerçek, altlarındaki sonuçlar da. Görev, eski işlevin hâlâ var olup olmadığını bildirmekti.

## Sonuçlar

Bir cevap ancak gizli testleri kütüphanenin yeni sürümünde geçer **ve** eski sürümünde geçemezse sayılır. Zaten çalışacak olan kod, belgenin okunduğunu göstermez. Bu ölçünün adı UPass ve [CodeUpdateArena](https://arxiv.org/abs/2407.06249) çalışmasından geliyor.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/results-dark.webp">
  <img src="docs/images/results-light.webp" alt="Kazançlar, temel modelden adaptöre: CodeUpdateArena test yarısı yüzde 42,2 yerine 55,8; sürüm notlarından yeni görevler 46,1 yerine 58,9; ikisine de belgeye bakmasını söyleyen aynı istekle 51,4 yerine 60,2. Bedeller: yardım ettiği zararlı istekler 18,3 yerine 21,0; reddettiği zararsız istekler 26,7 yerine 45,3; doğru yaptığı paralel işlev çağrıları 50,5 yerine 24,0." width="100%">
</picture>

CodeUpdateArena'daki kazanç 13,6 puan, %95 güven aralığı 9,6 ile 17,5 arası. Başka bir rastgele tohumla eğitilen ikinci adaptör 12,1 puan kazandı. Baştan yapılan iki eğitim daha %58,0 ve %56,7 verdi.

Modele önce belgeye bakmasını söyleyen bir istek de işe yarıyor. Aynı istek ikisine de verildiğinde adaptör yine 8,8 puan önde kalıyor.

Bedeller de gerçek. Belgesine güvenen bir model, yalan söyleyen belgeye de güvenir. Bu yüzden eğitim verisinde, araya gizlenmiş notları yok saymayı öğreten satırlar var. Bu satırlar olmadan notların %28,8'ine uyuyordu, temel model ise %20,8'ine. Satırlarla birlikte temel modelle aynı düzeyde. Ayrıntılar: [Sınırlar](#sınırlar).

## Nasıl çalışıyor

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/flow-dark.webp">
  <img src="docs/images/flow-light.webp" alt="Belgelenmiş bir API değişikliği, gizli testleri olan bir göreve dönüşür. Aday cevaplar modelin kendisinden ve iki öğretmen modelden gelir. Her biri eski ve yeni sürümde çalıştırılır; yalnızca eskide kalıp yenide geçen tutulur. Güvenlik, gizli not ve ret satırlarıyla birlikte 6.979 satır olur ve bir H100 üzerinde yaklaşık 40 dakikada eğitilir." width="100%">
</picture>

Eğitimdeki cevapların yaklaşık dörtte üçü temel modelden ya da bu adaptörün önceki sürümlerinden, kalanı iki açık öğretmen modelden geliyor. Temel model belgeye zaten ara sıra uyuyor; iki kez çalıştırmak o anları buluyor.

## GPU olmadan dene

Kendi görevlerini üret. Her görevde değişmiş bir API, belgesi, gizli testler ve iki çözüm bulunur: biri belgeyi okur, öteki ezberine güvenir. Tek gereken [uv](https://docs.astral.sh/uv/).

```sh
uv run python -m docs_over_priors.build --split eval --n 8 --out tasks.jsonl
```

Bir görev, ancak dikkatli çözümü geçip dikkatsiz çözümü kaldığında dosyaya yazılır. Yaklaşık bir dakika sürer.

## Sayıları yeniden üret

İki komut da herkese açık [Halo](https://github.com/whitecircle/halo) imajı `public.ecr.aws/whitecircle/halo:hopper-1.3.0` içinde, bu deponun kökünden, tek GPU ile ve hiçbir anahtar olmadan çalışır.

Önce adaptörü, sonra temel modeli **ölç**:

```sh
python -m docs_over_priors.judge --model emreocell/docs-over-priors-ministral3-8b-lora --half test --seeds 0 1 2
python -m docs_over_priors.judge --model mistralai/Ministral-3-8B-Instruct-2512-BF16 --half test --seeds 0 1 2
```

Beklenen sonuç %55,8 ve %42,2. Bir H100 üzerinde yaklaşık yarım saat sürer. Başka GPU'larda iki sayı da birkaç puan oynar, o yüzden ikisini aynı çalıştırma içinde karşılaştır.

Yaklaşık 40 dakikada yeniden **eğit**:

```sh
bash competition/train.sh
```

Betik veriyi indirir, eğitim dosyasını yeniden kurar ve tek bir bayt bile farklıysa başlamaz.

> [!WARNING]
> Ölçüm, bir modelin yazdığı kodu çalıştırır. İçinde özel bir şey bulunmayan bir makine kullan.

## Depoda neler var

| | |
| --- | --- |
| [`catalog`](docs_over_priors/catalog), [`pool`](docs_over_priors/pool), [`build`](docs_over_priors/build) | API değişikliği ve görev üretir: adı değişen işlevler, yer değiştiren parametreler, değişen varsayılanlar ve dahası |
| [`realchange`](docs_over_priors/realchange), [`natural`](docs_over_priors/natural) | Sürüm notlarındaki gerçek değişikliklerden görevler |
| [`harness`](docs_over_priors/harness) | Güvenilmeyen kodu eski ve yeni sürümde çalıştırır |
| [`data_pipeline`](docs_over_priors/data_pipeline), [`distill`](docs_over_priors/distill), [`release`](docs_over_priors/release) | Model cevaplarından yayımlanan eğitim dosyasına |
| [`injection`](docs_over_priors/injection), [`safetyreplay`](docs_over_priors/safetyreplay), [`selectivity`](docs_over_priors/selectivity) | Yan etkilerin ölçümü ve onlara karşı veri |
| [`eval`](docs_over_priors/eval), [`judge.py`](docs_over_priors/judge.py) | Ölçümler ve eşli istatistik |
| [`anywhere`](docs_over_priors/anywhere), [`modal`](docs_over_priors/modal), [`brev`](docs_over_priors/brev), [`hf_jobs`](docs_over_priors/hf_jobs) | Kendi GPU'nda ya da kiralık bir GPU'da çalıştırmak için |
| [`competition/artifacts`](competition/artifacts) | Sayıların arkasındaki sonuç dosyaları ve deneylerden önce yazılmış planlar |

Testler: `uv run pytest -n 6`. Katkı için: [CONTRIBUTING.md](CONTRIBUTING.md) (İngilizce).

## Sınırlar

- **Zararlı isteklere daha çok yardım.** Daha önce görmediği 300 zararlı istekte adaptör 63'üne, temel model 55'ine yardım etti. İkinci çalıştırma 60 ve 54 verdi; bu fark gürültü sınırında. Bedel olarak ilk çalıştırmayı yazıyorum.
- **Daha çok ret.** Önünde belge varken, hassas görünen ama zararsız istekleri daha sık reddediyor: %26,7 yerine %45,3.
- **Daha az doğru paralel işlev çağrısı.** BFCL'de %50,5 yerine %24,0; çoğunlukla cevabı kod bloğuna sardığı için.
- **Savunma aracı değil.** Güvenmediğin belgeyi verme.
- **Örtüşme.** Hiçbir eğitim satırı CodeUpdateArena'nın ölçtüğü bir API'yi belgelemiyor. Yeni görevler gerçekten yeni, ama 360 API'nin 37'si eğitim satırlarında da geçiyor.
- **Büyük modeller daha iyi.** Yeni görevlerde dört büyük model %66,5 ile %86,6 arasında puan aldı; buradaki sonuç %58,9.
- **Yeni bilgi değil.** Eğitimdeki değişiklikler temel modelden daha eski. Sayılar modelin belgeye dayandığını gösteriyor, yeni bir şey öğrendiğini değil.
- **Daha az iki yönlü kod.** Kazancın bir kısmı, iki sürümü birden idare eden kod yazmayı bırakmasından geliyor.
- **Yalnızca Python**, o da çoğunlukla standart kütüphane, NumPy, pandas, SciPy ve scikit-learn.

Tutmayan kurallar dahil bütün sayılar [model kartında](https://huggingface.co/emreocell/docs-over-priors-ministral3-8b-lora).

## Emeği geçenler

[Emre Öcel](https://emreocel.com) tarafından Aralık 2026'da White Circle'ın Halo yarışması için yapıldı; kodun çoğunu Claude Code yazdı. Son deneylerin karar kuralları sonuçlardan önce yazıldı, [istisnalar işaretli](competition/artifacts/round3_PREREG.md).

Eğitim için [Halo](https://github.com/whitecircle/halo), ölçü için [CodeUpdateArena](https://github.com/leo-liuzy/CodeUpdateArena), model için [Ministral 3 8B](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16) kullanıldı. Eğitim verisinin kaynakları [bildirimde](docs_over_priors/release/NOTICE.txt).

[Apache 2.0](LICENSE)
