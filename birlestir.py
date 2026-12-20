import urllib.request, re

urls = [
    "https://raw.githubusercontent.com/eakcabag/canli-tv/main/paket.m3u",
    "https://raw.githubusercontent.com/kimbumuratyavuz/capcanli/main/spqr.m3u",
    "https://raw.githubusercontent.com/batuhansabri55/AkcagozTV_Canli/main/tr.m3u"
]

spor = [
    "spor", "sport", "bein", "b**n", "tabii", "tabi", "exxen",
    "smart", "tivibu", "eurosport", "cbc", "idman", "fb tv", "fbtv",
    "nba", "nhl", "ufc", "tjk", "real madrid", "mac saati", "sky sport",
    "bt sport", "eleven sport", "fox sport"
]

haric = [
    "haber", "ekonomi", "ntv", "cnn", "halk", "sozcu", "tele 1", "tgrt",
    "tv100", "ulke", "bloomberg", "cnbc", "a para", "ekoturk", "tbmm",
    "meclis", "tvnet", "krt", "24 tv", "sinema", "cinema", "belgesel",
    "muzik", "cocuk", "dance", "slow", "akustik"
]

cikti = ["#EXTM3U"]
gorulen = set()

for url in urls:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        satirlar = [s.strip() for s in urllib.request.urlopen(req, timeout=15).read().decode("utf-8", errors="ignore").splitlines() if s.strip()]
        sayac = 0
        i = 0
        while i < len(satirlar):
            s = satirlar[i]
            if s.startswith("#EXTINF") or s.startswith("# EXTINF"):
                bilgi = s.replace("# EXTINF", "#EXTINF")
                ekstra = []
                j = i + 1
                while j < len(satirlar) and satirlar[j].startswith("#") and not (satirlar[j].startswith("#EXTINF") or satirlar[j].startswith("# EXTINF")):
                    ekstra.append(satirlar[j])
                    j += 1
                if j < len(satirlar) and satirlar[j].startswith("http"):
                    link = satirlar[j]
                    metin = (bilgi + " " + link).lower()
                    if any(k in metin for k in spor) and not any(h in metin for h in haric) and link not in gorulen:
                        gorulen.add(link)
                        bilgi_temiz = re.sub('rgroup-title="[^"]*"', 'group-title="⚽ SPOR KANALLARI"', bilgi)
                        cikti.append(bilgi_temiz)
                        cikti.extend(ekstra)
                        cikti.append(link)
                        sayac += 1
                i = j
            else:
                i += 1
        print(f"Basarili: {sayac} spor kanali alindi.")
    except Exception as e:
        print(f"Hata: {e}")

with open("tek_liste.m3u", "w", encoding="utf-8") as f:
    f.write("\n".join(cikti))

print(f"TOPLAM {len(gorulen)} SPOR KANALI KAYDEDILDI.")
