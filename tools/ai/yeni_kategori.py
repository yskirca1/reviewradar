"""Yeni kategori kurulumu (v24): ham yorumlar + konu listesi -> data/<kategori>.json, sonra Claude ile metinler.

  python3 tools/ai/yeni_kategori.py iskelet <kategori> --konular <konular.json> --ham <rv_*.json klasörü> --tarih "29 Kasım 2026"
  python3 tools/ai/siniflandir.py gonder|durum|topla|rapor <kategori> ...      # konuları etiketle (mevcut akış)
  python3 tools/ai/uygula.py <kategori>                                          # oranlar ve alıntılar
  python3 tools/ai/yeni_kategori.py metin <kategori>                             # dikkat, ders ve öneri metinleri

- Ürün listesi (kısa ad, marka, tam ad, segment) tools/ai/yeni/urunler.json'dan gelir; konu listesi yorumlar okunarak
  çıkarıldı ve tools/ai/yeni/<kategori>.konular.json olarak saklanır.
- Sayılar (yazili, yildiz, ort, onerilen_*) sayilar.py ile aynı formülle ham dosyadan hesaplanır.
- `metin`: Claude her ürüne 2-3 "zayıf nokta" ve 1 "ders" maddesi, kategoriye 5-6 öneri yazar. Metindeki her yüzde
  veriden hesaplanan bir değerle eşleşmek zorunda (uygula.py'deki izinli()); tutmayan ürün bir kez yeniden istenir,
  yine tutmazsa durur.
Anahtar: ANTHROPIC_API_KEY.
"""
import argparse, glob, json, os, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sayilar import sayilar  # noqa: E402
from uygula import kategori_oranlari, izinli, yuzdeler, MODEL  # noqa: E402

KOK = Path(__file__).resolve().parents[2]
YENI = KOK / 'tools' / 'ai' / 'yeni'


def yaz(yol, veri):
    yol.write_text(json.dumps(veri, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


def iskelet(a):
    tanim = json.loads((YENI / 'urunler.json').read_text(encoding='utf-8'))[a.kategori]
    kon = json.loads(Path(a.konular).read_text(encoding='utf-8'))
    tem = [{'id': t['id'], 'ad': t['ad'], 'unlem': t['unlem']} for t in kon['temalar']]
    olk = [{'id': t['id'], 'ad': t['ad']} for t in kon['olumlu_konular']]
    assert len({t['id'] for t in tem}) == len(tem) and len({t['id'] for t in olk}) == len(olk), 'yinelenen konu kimliği'
    U = []
    for uid, kisa, marka, ad, seg in tanim['urunler']:
        f = glob.glob(os.path.join(a.ham, '**', f'rv_{uid}.json'), recursive=True)
        if not f:
            sys.exit(f'ham yok: {uid} {kisa}')
        h = json.loads(Path(f[0]).read_text(encoding='utf-8'))
        s, on = sayilar(h)
        u = {'id': uid, 'kisa': kisa, 'marka': marka, 'ad': ad, 'segment': seg,
             'gorsel': h['meta']['gorsel'].replace('https://cdn.dsmcdn.com/', 'https://cdn.dsmcdn.com/mnresize/400/-/', 1),
             'link': h['meta']['url'].split('?')[0].replace('/yorumlar', '')}
        u.update(s)
        if on != 100:
            u['onerilen_n'] = on
        u.update({'ornek_dusuk': len([r for r in h['neg'] if (r.get('text') or '').strip()]),
                  'sikayet': {t['id']: 0 for t in tem}, 'olumlu': {k['id']: 0 for k in olk},
                  'dikkat': [], 'ders': [], 'alinti': []})
        U.append(u)
    d = {'id': a.kategori, 'ad': tanim['ad'], 'ust': tanim['ust'], 'toplama': a.tarih, 'kaynak': 'Trendyol',
         'esanlam': kon['esanlam'], 'temalar': tem, 'olumlu_konular': olk, 'oneriler': [], 'urunler': U}
    yaz(KOK / 'data' / f'{a.kategori}.json', d)
    kp = KOK / 'data' / 'kategoriler.json'
    kl = json.loads(kp.read_text(encoding='utf-8'))
    kayit = {'id': a.kategori, 'ad': tanim['ad'], 'ust': tanim['ust'], 'durum': 'hazir', 'esanlam': kon['esanlam'],
             'urun': len(U), 'yorum': sum(u.get('onerilen_n', 100) + u['ornek_dusuk'] for u in U),
             'gorsel': next(u['gorsel'] for u in U if u['segment'] == U[0]['segment'])}
    kl = [k for k in kl if k['id'] != a.kategori] + [kayit]
    yaz(kp, kl)
    print(f"{tanim['ad']}: {len(U)} ürün, {len(tem)} şikâyet, {len(olk)} olumlu konu; okunan yorum {kayit['yorum']}")


SISTEM = (
    'Bir pazar araştırması sitesi için Türkçe metin yazıyorsun. Site, Trendyol yorumlarını okuyup KOBİ satıcılarına bir kategoride '
    'müşterilerin neden 1-2 yıldız verdiğini ve neyi sevdiğini anlatıyor. Sana bir kategorinin ölçümleri veriliyor: her ürün için '
    '1-2 yıldızlı okunan yorumlarda her şikâyet konusunun oranı, "Önerilen" ilk 100 yorumda her olumlu konunun oranı, örnek yorumlar; '
    'kategori düzeyinde büyük marka ve KOBİ oranları.\n'
    'YAZ: (a) her ürün için "dikkat": 2-3 madde, o ürünün zayıf noktaları; (b) her ürün için "ders": tam 1 madde, rakip bir KOBİ için '
    'çıkarılacak ders; (c) kategori için "oneriler": 5-6 öneri, her biri {baslik, metin, konular, sevilenler}. Öneriler KOBİ satıcısına '
    'somut iş tavsiyesi; en sık şikâyetlerden ve büyük marka/KOBİ farkından başla. "konular" önerinin dayandığı şikâyet kimlikleri, '
    '"sevilenler" dayandığı olumlu konu kimlikleri (yalnızca verilen kimlikler; metinde gerçekten geçenler).\n'
    'KURALLAR: (1) Yazdığın her yüzde, verideki bir yüzdeyle birebir aynı olmalı ve tam sayı olmalı (ör. %23). Yeni yüzde uydurma, '
    'toplama, ortalama ya da fark hesaplama; iki konuyu birleştirip tek oran yazma. Kat, oran farkı gibi türetilmiş sayılar yazma. '
    '(2) Bir şikâyet oranından söz ederken paydasını doğru söyle: "olumsuz yorumların %X\'i" (1-2 yıldızlı okunanlar); olumlu oranlar için '
    '"önerilen yorumların %X\'i". (3) Müşteri sözünü tırnakla aktaracaksan yalnızca verilen örnek yorumlardan birebir al, kısa tut. '
    '(4) Kısa, düz Türkçe cümleler; deyim ve süslü ifade yok; madde başına en çok 2 cümle, öneri metni en çok 3 cümle. Abartı, pazarlama dili ve emoji yok. '
    '(5) Okunan 1-2 yıldızlı yorumu 30\'dan az olan üründe oranlara dayanarak kesin hüküm kurma; bunu belirt. '
    '(6) Cevabı yalnızca kaydet aracıyla ver.')

ARAC = {'name': 'kaydet', 'description': 'Metinler', 'input_schema': {'type': 'object', 'properties': {
    'urunler': {'type': 'array', 'items': {'type': 'object', 'properties': {
        'id': {'type': 'string'}, 'dikkat': {'type': 'array', 'items': {'type': 'string'}}, 'ders': {'type': 'array', 'items': {'type': 'string'}}},
        'required': ['id', 'dikkat', 'ders']}},
    'oneriler': {'type': 'array', 'items': {'type': 'object', 'properties': {
        'baslik': {'type': 'string'}, 'metin': {'type': 'string'},
        'konular': {'type': 'array', 'items': {'type': 'string'}}, 'sevilenler': {'type': 'array', 'items': {'type': 'string'}}},
        'required': ['baslik', 'metin', 'konular', 'sevilenler']}}},
    'required': ['urunler', 'oneriler']}}


def ozet(d, tem, olk, sadece=None):
    yp = lambda v: f'%{round(v * 100)}'
    urunler = []
    for p in d['urunler']:
        if sadece and p['id'] not in sadece:
            continue
        urunler.append({
            'id': p['id'], 'ad': p['kisa'], 'marka': p['marka'], 'segment': p['segment'],
            'yazili_yorum': p['yazili'], '1-2 yildiz payi': f"%{round(100 * (p['yildiz'][0] + p['yildiz'][1]) / p['yazili'])}",
            'okunan_1_2_yildizli': p['ornek_dusuk'],
            'sikayet (olumsuz yorumlarda)': {f"{k} ({tem[k]['ad']})": yp(v) for k, v in sorted(p['sikayet'].items(), key=lambda x: -x[1]) if v},
            'olumlu (onerilen yorumlarda)': {f"{k} ({olk[k]['ad']})": yp(v) for k, v in sorted(p['olumlu'].items(), key=lambda x: -x[1]) if v},
            'ornek_yorumlar': [f"({a['yildiz']}★) {a['metin']}" for a in p['alinti']][:10]})
    iki = len({p['segment'] for p in d['urunler']}) > 1
    y = sum(p['yazili'] for p in d['urunler']); dd = sum(p['yildiz'][0] + p['yildiz'][1] for p in d['urunler'])
    return {'kategori': d['ad'], 'tum_urunlerde_1_2_yildiz_payi': f'%{round(100 * dd / y)}',
            'kategori_sikayet_oranlari': {f"{k} ({t['ad']})": ({'tum': yp(t['tum']), 'buyuk_marka': yp(t['buyuk']), 'kobi': yp(t['kobi'])} if iki else yp(t['tum']))
                                          for k, t in sorted(tem.items(), key=lambda x: -x[1]['tum'])},
            'not': None if iki else 'Bu kategorideki bütün ürünler KOBİ; büyük marka karşılaştırması yapma.',
            'kategori_olumlu_oranlari': {f"{k} ({t['ad']})": yp(t['tum']) for k, t in sorted(olk.items(), key=lambda x: -x[1]['tum'])},
            'urunler': urunler}


def iste(icerik):
    import anthropic
    r = anthropic.Anthropic().messages.create(model=MODEL, max_tokens=16000, system=SISTEM, tools=[ARAC], tool_choice={'type': 'auto'},
                                              messages=[{'role': 'user', 'content': json.dumps(icerik, ensure_ascii=False)}])
    b = next((x for x in r.content if x.type == 'tool_use'), None)
    if not b:
        sys.exit('Model metin döndürmedi')
    y = b.input
    for k in ('urunler', 'oneriler'):
        if isinstance(y.get(k), str):
            y[k] = json.loads(y[k])
    return y


def metin(a):
    yol = KOK / 'data' / f'{a.kategori}.json'
    d = json.loads(yol.read_text(encoding='utf-8'))
    tem, olk = kategori_oranlari(d)
    izin = izinli(d, tem, olk)
    tids, oids = set(tem), set(olk)

    def kontrol_urun(u):
        if not (2 <= len(u['dikkat']) <= 3) or len(u['ders']) != 1:
            return 'madde sayısı'
        kotu = [x for t in u['dikkat'] + u['ders'] for x in yuzdeler(t) if x not in izin]
        return f'veride olmayan yüzde {kotu}' if kotu else None

    bekleyen = {p['id'] for p in d['urunler']}
    oneriler = None
    for tur in range(3):
        y = iste(ozet(d, tem, olk, None if tur == 0 else bekleyen))
        by = {u['id']: u for u in y.get('urunler') or []}
        for p in d['urunler']:
            if p['id'] in bekleyen and p['id'] in by:
                hata = kontrol_urun(by[p['id']])
                if hata:
                    print(f"  red ({tur + 1}. tur): {p['kisa']}: {hata}")
                    continue
                p['dikkat'], p['ders'] = by[p['id']]['dikkat'], by[p['id']]['ders']
                bekleyen.discard(p['id'])
        if oneriler is None and 5 <= len(y.get('oneriler') or []) <= 6:
            kotu = [(o['baslik'], [x for x in yuzdeler(o['metin']) if x not in izin]) for o in y['oneriler']]
            kotu = [k for k in kotu if k[1]]
            idler = all(set(o['konular']) <= tids and set(o['sevilenler']) <= oids and o['konular'] for o in y['oneriler'])
            if not kotu and idler:
                oneriler = [{'baslik': o['baslik'], 'metin': o['metin'], 'konular': o['konular'], 'sevilenler': o['sevilenler']} for o in y['oneriler']]
            else:
                print(f'  öneriler red ({tur + 1}. tur):', kotu or 'kimlik hatası')
        if not bekleyen and oneriler:
            break
    if bekleyen or not oneriler:
        sys.exit(f'Metin tamamlanamadı: bekleyen ürün {sorted(bekleyen)}, öneri {"var" if oneriler else "yok"}. Dosya yazılmadı.')
    d['oneriler'] = oneriler
    yaz(yol, d)
    print(f"{d['ad']}: {len(d['urunler'])} ürünün metni ve {len(oneriler)} öneri yazıldı")


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    s = p.add_subparsers(dest='komut', required=True)
    i = s.add_parser('iskelet'); i.add_argument('kategori'); i.add_argument('--konular', required=True); i.add_argument('--ham', required=True); i.add_argument('--tarih', required=True)
    m = s.add_parser('metin'); m.add_argument('kategori')
    a = p.parse_args()
    {'iskelet': iskelet, 'metin': metin}[a.komut](a)
