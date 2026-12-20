import urllib.request, re

urls = [
    ("https://raw.githubusercontent.com/eakcabag/canli-tv/main/paket.m3u", None),
    ("https://raw.githubusercontent.com/kimbumuratyavuz/capcanli/main/spqr.m3u", None),
    ("https://raw.githubusercontent.com/batuhansabri55/AkcagozTV_Canli/main/tr.m3u", "Akcagoz")
]

spor_anahtarlar = [
    "spor", "sport", "bein", "b**n", "tabii", "tabi", "exxen",
    "smart spor", "smartspor", "tivibu", "eurosport", "cbc",
    "idman", "fb tv", "fbtv", "nba", "nhl", "ufc", "tjk", "real madrid",
    "mac saati", "maç saati", "sky sport", "bt sport", "eleven sport", "fox sport"
]

haric_kelimeler = [
    "haber", "ekonomi", "ntv", "cnn", "halk tv", "halktv",
    "sozzu", "sözcü", "tele 1", "tele1", "tgrt", "tv100",
    "tv 100", "ulke", "ülke", "bloomberg", "cnbc", "a para",
    "apara", "ekoturk", "ekotürk", "tbmm", "meclis", "tvnet", "krt", "24 tv", "24tv",
    "sinema", "cinema", "belgesel", "muziks", "müzik", "cocuk", "çocuk", "dance", "slow", "akustik"
]

cikti = ["#EXMT3U"]
gorulen_linkler = set()

for url, etiket in urls:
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
                    url_k = yayin_url.lower()
                    spor_mi = any(k in bilgi_k or k in url_k for k in spor_anahtarlar)
                    haric_mi = any(k in bilgi_k for k in haric_kelimeler)
                    if spor_mi and not haric_mi and yayin_url not in gorulen_linker:
                        gorulen_linkler.add(yayin_url)
                        bilgi_temiz = re.sub('rgroup-title="[^"]*"', 'group-title="⚽ SPOR KANALLARI"', bilgi)
                        cikti.append(bilgi_temiz)
                        cikti.extend(ekstra)
                        cikti.append(yayin_url)
                        eklenen += 1
                    i = j
                else:
                    i = j - 1
            i += 1
        print(f"Basarili: {url} ({eklenem} spor kanali)")
    except Exception as e:
        print(f"Hata ({url}): {e}")

with open("tek_liste.m3u", "w", encoding="utf-8") as f:
    f.write("\n".join(cikti))

print(f"Toplam {len(gorulen_linkler)} benzorsiz spor kanali tek_liste.m3u dosyasina kaydedildi.")
