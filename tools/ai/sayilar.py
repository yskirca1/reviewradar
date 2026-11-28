"""Ham yorum dosyalarından (rv_<id>.json) ürün sayılarını yeniler; oranlara dokunmaz.

  python3 tools/ai/sayilar.py <kategori> --ham <rv_*.json klasörü> [--tarih "28 Kasım 2026"]

Yenilenen alanlar (aynı toplamadan, oranlarla aynı tarihe dayansın diye):
  yazili, yildiz (1-5 yıldızlı yazılı yorum sayıları), ort (yazılı yorumların ortalaması),
  onerilen_ort, onerilen_dusuk (Önerilen listesindeki 1-2 yıldızlılar), onerilen_n (100 değilse).
--tarih verilirse kategorinin `toplama` alanı yazılır. data/kategoriler.json'daki urun ve yorum
(okunan yorum = Önerilen + 1-2 yıldızlı örnek) sayıları da yeniden hesaplanır.
Ham dosyası olmayan ürüne dokunulmaz. Formüller 28.11.2026'da sweatshirt ve kulaklıkta mevcut değerleri birebir verdi.
"""
import argparse, glob, json, os
from pathlib import Path

KOK = Path(__file__).resolve().parents[2]


def sayilar(r):
    y = [r['dist'][str(i)] for i in range(1, 6)]
    t = [x for x in r['top'] if x.get('stars')]
    s = {'yazili': sum(y), 'yildiz': y,
         'ort': round(sum((i + 1) * c for i, c in enumerate(y)) / sum(y), 2) if sum(y) else 0,
         'onerilen_ort': round(sum(x['stars'] for x in t) / len(t), 2) if t else 0,
         'onerilen_dusuk': sum(x['stars'] <= 2 for x in t)}
    return s, len(r['top'])


def main():
    p = argparse.ArgumentParser(); p.add_argument('kategori'); p.add_argument('--ham', required=True); p.add_argument('--tarih')
    a = p.parse_args()
    yol = KOK / 'data' / f'{a.kategori}.json'
    ham = yol.read_text(encoding='utf-8'); son = '\n' if ham.endswith('\n') else ''
    d = json.loads(ham)
    n = 0
    for u in d['urunler']:
        f = glob.glob(os.path.join(a.ham, '**', f"rv_{u['id']}.json"), recursive=True)
        if not f:
            print('  ham yok:', u['id'], u['kisa']); continue
        s, on = sayilar(json.loads(Path(f[0]).read_text(encoding='utf-8')))
        degisen = {k: (u.get(k), v) for k, v in s.items() if u.get(k) != v}
        u.update(s)
        if on != 100:
            if u.get('onerilen_n') != on: degisen['onerilen_n'] = (u.get('onerilen_n', 100), on)
            u['onerilen_n'] = on
        elif 'onerilen_n' in u:
            degisen['onerilen_n'] = (u.pop('onerilen_n'), 100)
        if 'onerilen_n' in degisen or abs(degisen.get('yazili', (0, 0))[1] - (degisen.get('yazili', (0, 0))[0] or 0)) > 0:
            print(f"  {u['kisa'][:28]:28}", {k: v for k, v in degisen.items() if k in ('yazili', 'onerilen_n', 'onerilen_dusuk')})
        n += 1
    if a.tarih:
        d['toplama'] = a.tarih
    yol.write_text(json.dumps(d, ensure_ascii=False, indent=1) + son, encoding='utf-8')
    kp = KOK / 'data' / 'kategoriler.json'
    kham = kp.read_text(encoding='utf-8'); kson = '\n' if kham.endswith('\n') else ''
    kl = json.loads(kham)
    for k in kl:
        if k['id'] == a.kategori:
            k['urun'] = len(d['urunler'])
            k['yorum'] = sum(u.get('onerilen_n', 100) + u['ornek_dusuk'] for u in d['urunler'])
    kp.write_text(json.dumps(kl, ensure_ascii=False, indent=1) + kson, encoding='utf-8')
    print(f"{d['ad']}: {n}/{len(d['urunler'])} ürünün sayıları yenilendi")


if __name__ == '__main__':
    main()
