"""Caption script for the SPM-leak video: display words mapped 1:1 onto edit/cut_words.json.

Syntax (one sentence per line):
  a | b        page break (a page = the words on screen together)
  *word*       emphasis (accent font + colour)
  word{t1+t2}  display word that covers the aligner tokens t1 t2 (phonetic spellings, merged words)
  ~word        token is spoken but not shown
"""

import json
import re
from pathlib import Path

W = Path(__file__).parent
WORDS = json.loads((W.parent / "edit" / "cut_words.json").read_text())

ALIAS = {
    "spm": ["es", "pi", "em"], "tiba-tiba": ["tiba", "tiba"], "undang-undang": ["undang", "undang"],
    "berbulan-bulan": ["berbulan", "bulan"], "stay": ["stei"], "up": ["ap"], "study": ["stadi"],
    "feeling": ["filing"], "anxious": ["engshes"], "kadang-kadang": ["kadang", "kadang"],
    "anak-anak": ["anak", "anak"], "certain": ["serten"], "case": ["keis"], "burnout": ["bernaut"],
    "sangat-sangat": ["sangat", "sangat"], "value": ["velyu"], "be": ["bi"], "apa-apa": ["apa", "apa"],
    "take": ["teik"], "care": ["ker"],
}

SCRIPT = """
Bayangkan, korang dah | habis satu kertas | *peperiksaan* terbesar | dalam hidup korang, | iaitu *SPM*.
Korang dah rasa *lega* | sebab dah selesai.
Tapi *tiba-tiba* | anda dapat tahu | bahawa soalan | peperiksaan tu *bocor* | dan anda perlu | *duduki semula*.
Apa agaknya | *perasaan* anda?
Beberapa hari lepas | kita dikejutkan | dengan isu *dakwaan* | kebocoran soalan SPM | yang *tular{tu+lah}* | di media sosial.
Pada *1{satu} Disember*, | Kementerian Pendidikan | mengesahkan siasatan | sedang dijalankan
dan kemudian | pada *2{dua} Disember* | Lembaga Peperiksaan | mengumumkan | *6{enam} subjek* terjejas, | iaitu Matematik, | Sejarah, | Biologi, | Perniagaan, | Sains dan Fizik.
Calon yang terlibat | perlu menduduki | *semula* kertas | peperiksaan tersebut.
Tapi pada hari ni | saya tak nak cakap | pasal *undang-undang* | ataupun siapa yang | patut *dipersalahkan*.
Saya nak kita lihat | kesannya terhadap | *kesihatan mental*.
Yang pertama, | individu yang | paling terjejas | adalah *pelajar* | itu sendiri{sendirilah}.
Bayangkan mereka dah | *berbulan-bulan* | buat persediaan,
dah setiap hari | *stay up* malam | untuk study, | dah habis jawab | peperiksaan
dan dah mula | rasa *lega*, | tiba-tiba kena | *ulang balik*.
Benda{mende} ni memang | boleh menyebabkan | *tekanan*, | *kekecewaan*, | feeling *anxious* | ataupun hilang | *motivasi* | kepada diri mereka.
Mungkin mereka akan | mula cakap dekat | diri mereka,
"Kalau aku *gagal* | yang seterusnya ni, | macam mana? | Aku dah buat | yang *terbaik* | dah hari itu."
Ataupun, | "Kenapa *aku* pula | yang kena tanggung | semua ni?"
Kita kena faham | bahawa bukan semua | pelajar mempunyai | *daya tahan emosi* | yang sama.
Yang kedua, | *ibu bapa*.
Ibu bapa pun | mungkin akan | rasa *risau* | tentang masa depan | anak, | rasa *kecewa* | yang sangat mendalam,
rasa *buntu*, | dah tak tahu | macam mana nak | bantu lagi dah.
Ada juga yang | perlu menyusun semula | *jadual kerja*, | *transport*, | *kewangan* | untuk urusan ulang | ~soalan jawab SPM ni.
Kadang-kadang | tak sedar, | *tekanan* ibu bapa | juga sebenarnya | menambahkan lagi | *tekanan* | pada anak-anak.
Jadi kita kena | elakkan daripada | terlalu *mendesak* | atau *membandingkan* | anak kita | dengan orang lain.
Yang ketiga, | *cikgu* pun | akan terkesan juga.
Mereka perlu | membantu pelajar | membuat persediaan | balik semula, | buat *kelas tambahan*, | urus *emosi* pelajar, | berhadapan dengan | pelbagai persoalan | yang ibu ayah | tanya nanti.
Dan dalam masa | yang sama, | cikgu sendiri pun | mungkin akan mengalami | *tekanan*, | *keletihan* | atau *kekecewaan{kecewaan}*.
Certain case | boleh sampai tahap | *burnout*.
Jangan lupa, | cikgu pun | *manusia* juga.
Jadi apa yang | kita boleh *buat*?
Ibu bapa, | jadilah tempat | anak untuk | *bercerita*, | bukan tempat | mereka rasa | semakin *tertekan*.
Dan cikgu, | kita bagi *sokongan*, | *ruang* | kepada pelajar.
Dan kepada calon | yang terlibat, | saya nak ingatkan | anda *satu perkara*.
Keputusan peperiksaan | itu memang | sangat-sangat *penting*, | tapi ia bukanlah | ukuran keseluruhan | *value diri* anda | ataupun | *masa depan* anda.
Kalau anda rasa | *kecewa*, | *penat*, | *marah*, | itu perasaan | *normal*. | Let it be.
Perasaan anda | sebenarnya *valid*.
Tapi jangan | hadapinya | *seorang diri*.
Cakaplah dengan | orang yang | anda *percaya*.
Apa-apa pun, | *take care*.
"""


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9\-]", "", s.lower())


def pages() -> list[dict]:
    """[{words:[{text, start, end, emph}], start, end, sentence}] in spoken order."""
    out, k = [], 0
    for si, line in enumerate(l for l in SCRIPT.strip().splitlines() if l.strip()):
        for chunk in line.split("|"):
            ws, emph = [], False
            for raw in chunk.split():
                opens, closes = raw.startswith(("*", '"*')), "*" in raw[1:] or raw == "*"
                if opens:
                    emph = True
                is_emph = emph
                if emph and raw.rstrip('.,?!"').endswith("*"):
                    emph = False
                raw = raw.replace("*", "")
                hidden = raw.startswith("~")
                raw = raw.lstrip("~")
                m = re.match(r"^(.*?)\{(.*?)\}(.*)$", raw)
                if m:
                    disp, toks = m.group(1) + m.group(3), m.group(2).split("+")
                else:
                    disp = raw
                    toks = ALIAS.get(norm(raw), [norm(raw)])
                got = [w["text"] for w in WORDS[k:k + len(toks)]]
                assert got == toks, f"caption script out of step at word {k}: script {toks} vs cut {got} (…{disp})"
                if not hidden:
                    ws.append({"text": disp, "start": WORDS[k]["start"], "end": WORDS[k + len(toks) - 1]["end"],
                               "emph": is_emph})
                k += len(toks)
            if ws:
                out.append({"words": ws, "start": ws[0]["start"], "end": ws[-1]["end"], "sentence": si})
    assert k == len(WORDS), f"caption script covers {k} of {len(WORDS)} words"
    return out


if __name__ == "__main__":
    P = pages()
    print(len(P), "pages")
    for p in P:
        print(f"{p['start']:7.2f}-{p['end']:7.2f}  {' '.join(('*' + w['text'] + '*') if w['emph'] else w['text'] for w in p['words'])}")
