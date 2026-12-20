import urllib.request

urls = [
    ("https://raw.githubusercontent.com/eakcabag/canli-tv/main/paket.m3u", None),
    ("https://raw.githubusercontent.com/kimbumuratyavuz/capcanli/main/spqr.m3u", None),
    ("https://raw.githubusercontent.com/batuhansabri55/AkcagozTV_Canli/main/tr.m3u", "bein")
]

haric_kelimeler = [
    "haber", "ekonomi", "ntv", "cnn", "halk tv", "halktv",
    "sozzu", "sözcü", "tele 1", "tele1", "tgrt", "tv100",
    "tv 100", "ulke", "ülke", "bloomberg", "cnbc", "a para",
    "apara", "ekoturk", "ekotürk", "tbmm", "meclis", "tvnet", "krt", "24 tv", "24tv"
]

cikti = ["#EXMT3U"]
gorulen_linkler = set()

for url, filtre in urls:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        icerik = urllib.request.urlopen(req, timeout=15).read().decode("utf-8", errors="ignore")
        satirlar = [s.strip() for s in icerik.splitlines() if s.strip()]
        eklenen = 0
        i = 0
        while i < len(satirlar):
            satir = satirlar[i]
            if satir.startswith("#EXTINF") or satir.startswith("# EXTINF"):
                bilgi = satir.replace("# EXTINF", "#EXTINF")
                ekstra = []
                j = i + 1
                while j < len(satirlar) and satirlar[j].startswith("#") and not (satirlar[j].startswith("#EXTINF") or satirlar[j].startswith("# EXTINF")):
                    ekstra.append(satirlar[j])
                    j += 1
                if j < len(satirlar) and satirlar[j].startswith("http"):
                    yayin_url = satirlar[j]
                    bilgi_k = bilgi.lower()
                    haric_mi = any(k in bilgi_k for k in haric_kelimeler)
                    uygun = (filtre is None) or (filtre.lower() in bilgi_k or filtre.lower() in yayin_url.lower())
                    if uygun and not haric_mi and yayin_url not in gorulen_linkler:
                        gorulen_linkler.add(yayin_url)
                        cikti.append(bilgi)
                        cikti.extend(ekstra)
                        cikti.append(yayin_url)
                        eklenen += 1
                    i = j
                else:
                    i = j - 1
            i += 1
        print(f"Basarili: {url} ({eklenem} kanal)")
    except Exception as e:
        print(f"Hata ({url}): {e}")

with open("tek_liste.m3u", "w", encoding="utf-8") as f:
    f.write("\n".join(cikti))

print(f"Toplam {len(gorulen_linkler)} benzersiz kanal tek_liste.m3u dosyasina kaydedildi.")
