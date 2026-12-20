urls = [
    ("https://raw.githubusercontent.com/eakcabag/canli-tv/main/paket.m3u", None),
    ("https://raw.githubusercontent.com/kimbumuratyavuz/capcanli/main/spqr.m3u", None),
    ("https://raw.githubusercontent.com/batuhansabri55/AkcagozTV_Canli/main/tr.m3u", "bein"),
    ("https://raw.githubusercontent.com/Adnan4161/TvCanli41/main/%40Kargo1975_Saraydorf_de_rectv_%20txt.m3u", None)
]
import urllib.request, re

spor = ["spor", "sport", "bein", "b**n", "b n sport", "tabii", "tabi", "exxen", "smart", "tivibu", "eurosport", "cbc", "idman", "fb tv", "fbtv", "nba", "nhl", "ufc", "tjk", "real madrid", "mac saati", "sky sport", "bt sport", "eleven sport", "fox sport", "fifa", "red bull", "fight", "wrestling", "strongman", "horse tv", "net spor"]
haric = ["haber", "ekonomi", "ntv", "cnn", "halk", "sozcu", "tele 1", "tele1", "tgrt", "tv100", "tv 100", "ulke", "bloomberg", "cnbc", "a para", "apara", "ekoturk", "tbmm", "meclis", "tvnet", "krt", "24 tv", "24tv", "sinema", "cinema", "belgesel", "muzik", "cocuk", "dance", "slow", "akustik", "yerel", "cay", "manisa", "guneydogu", "kanal 32", "urfa", "kocaeli", "line tv", "metropol", "oncu", "kayseri", "tv 52", "tv52", "brt", "diyar", "dost", "sercem", "thaqalayn", "al-zahra", "trt 1", "trt1", "atv", "tv8", "tv 8", "movie", "box office", "boxoffice", "gurme", " iz", "b n iz", "h&e", "sine tb", "disney", "tabii tv", "series", "vavoo almanya", "moto sport", "motor sport", "youtube.com", "tay tv", "taytv", "tennis", "tenis", "bilardo", "billi"]

def temizle(t):
    for a, b in zip("\u0131\u0130\u011f\u011e\u00fc\u00dc\u015f\u015e\u00f6\u00d6\u00e7\u00c7", "iigguussoocc"):
        t = t.replace(a, b)
    return t.lower()

cikti = ["#EXTM3U"]
gorulen = set()

for url, ozel_filtre in urls:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        satirlar = [s.strip() for s in urllib.request.urlopen(req, timeout=15).read().decode("utf-8", errors="ignore").splitlines() if s.strip()]
        sayac = 0
        i = 0
        while i < len(satirlar):
            s = satirlar[i]
            if s.startswith("#EXTINF") or s.startswith("# EXTINF"):
                bilgi = re.sub(r'tvg-logo="data:image[^"]*"', '', s.replace("# EXTINF", "#EXTINF"))
                ekstra = []
                j = i + 1
                while j < len(satirlar) and satirlar[j].startswith("#") and not (satirlar[j].startswith("#EXTINF") or satirlar[j].startswith("# EXTINF")):
                    ekstra.append(satirlar[j].replace("# EXTVLCOPT", "#EXTVLCOPT"))
                    j += 1
                if j < len(satirlar) and (satirlar[j].startswith("http") or satirlar[j].startswith("hhttp")):
                    link = re.sub(r'^hhttp', 'http', satirlar[j])
                    kanal_adi = bilgi.split(",", 1)[-1]
                    tvg_id = bilgi.split("group-title")[0]
                    arama_metni = temizle(kanal_adi + " " + tvg_id + " " + link)
                    ozel_uygun = (ozel_filtre is None) or (ozel_filtre in arama_metni)
                    if ozel_uygun and any(k in arama_metni for k in spor) and not any(h in arama_metni for h in haric) and link not in gorulen:
                        gorulen.add(link)
                        bilgi_temiz = re.sub(r'group-title="[^"]*"', 'group-title="⚽ SPOR KANALLARI"', bilgi)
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

print(f"TOPLAM {len(gorulen)} SAF SPOR KANALI KAYDEDILDI.")
