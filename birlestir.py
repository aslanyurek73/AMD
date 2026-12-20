import urllib.request

with open("linkler.txt", "r", encoding="utf-8") as f:
    urls = [line.strip() for line in f if line.strip() and not line.startswith("#")]

cikti = ["#EXTM3U"]
gorulen_linkler = set()

for url in urls:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        icerik = urllib.request.urlopen(req, timeout=15).read().decode("utf-8", errors="ignore")
        satirlar = [s.strip() for s in icerik.splitlines() if s.strip()]
        
        i = 0
        while i < len(satirlar):
            satir = satirlar[i]
            if satir.startswith("#EXTINF") or satir.startswith("# EXTINF"):
                bilgi = satir.replace("# EXTINF", "#EXTINF")
                if i + 1 < len(satirlar):
                    yayin_url = satirlar[i + 1]
                    if yayin_url.startswith("http") and yayin_url not in gorulen_linkler:
                        gorulen_linkler.add(yayin_url)
                        cikti.append(bilgi)
                        cikti.append(yayin_url)
                    i += 1
            i += 1
        print(f"Basarili: {url}")
    except Exception as e:
        print(f"Hata ({url}): {e}")

with open("tek_liste.m3u", "w", encoding="utf-8") as f:
    f.write("\n".join(cikti))

print(f"Toplam {len(gorulen_linkler)} benzersiz kanal tek_liste.m3u dosyasina kaydedildi.")
