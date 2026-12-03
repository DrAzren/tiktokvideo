"""CTC forced alignment (torchaudio MMS_FA) of the corrected text per speech island.

Whisper word times swallow pauses, so cut edges come from here instead. Islands are bounded by
the long, unambiguous silences in env_db.npy. English words are spelled the way they sound
(MMS_FA is character-based); DISPLAY in captions maps them back. '*' = unknown sound.

Usage: align.py [island ...]   -> aligned.json
"""

import json
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
import torch
import torchaudio

E = Path(__file__).parent

A = ("bayangkan korang dah habis satu kertas peperiksaan terbesar dalam hidup korang iaitu es pi em "
     "korang dah rasa lega sebab dah selesai tapi tiba tiba anda dapat tahu bahawa soalan peperiksaan tu bocor "
     "dan anda perlu duduki semula apa agaknya perasaan anda beberapa hari lepas kita dikejutkan dengan isu "
     "dakwaan kebocoran soalan es pi em yang {tular} di media sosial pada {d1} kementerian pendidikan")
B = ("mengesahkan siasatan sedang dijalankan dan kemudian pada {d2} lembaga peperiksaan mengumumkan "
     "enam subjek terjejas iaitu matematik sejarah biologi perniagaan sains dan fizik")
D = ("perlu menduduki semula kertas peperiksaan tersebut tapi pada hari ni saya tak nak cakap pasal undang undang "
     "ataupun siapa yang patut dipersalahkan saya nak kita lihat kesannya terhadap kesihatan mental "
     "of kos yang pertama individu yang paling terjejas adalah pelajar itu sendirilah "
     "bayangkan mereka dah {bulan} buat persediaan dah setiap hari hari stei ap malam untuk stadi "
     "dah habis jawab peperiksaan dan dah mula rasa lega tiba tiba kena ulang balik "
     "{benda} ni memang boleh menyebabkan tekanan kekecewaan")
E1 = ("filing engshes ataupun hilang motivasi kepada diri mereka mungkin mereka akan mula cakap dekat diri mereka "
      "kalau aku gagal yang seterusnya ni macam mana aku dah buat yang terbaik dah hari itu "
      "ataupun kenapa aku pula yang kena tanggung semua ni kita kena faham bahawa bukan semua pelajar mempunyai "
      "daya tahan emosi yang sama dan yang kedua of kos ibu bapa ibu bapa pun mungkin akan rasa risau tentang "
      "masa depan anak {yang} rasa kecewa yang sangat mendalam rasa buntu dah tak tahu macam mana nak bantu lagi dah "
      "ada juga yang perlu menyusun semula jadual kerja transport kewangan untuk urusan {ulang} es pi em ni "
      "kadang kadang tak {sedar} tekanan ibu bapa juga sebenarnya menambahkan lagi tekanan pada anak anak jadi kita")
G = ("yang ketiga of kos cikgu pun akan terkesan juga mereka perlu membantu pelajar membuat persediaan balik semula "
     "buat kelas tambahan urus emosi pelajar berhadapan dengan pelbagai persoalan yang ibu ayah tanya nanti "
     "dan dalam masa yang sama cikgu sendiri pun mungkin akan mengalami tekanan keletihan atau {kecewa} "
     "serten keis boleh sampai tahap bernaut jangan lupa cikgu pun manusia juga "
     "jadi apa yang kita boleh buat ibu bapa jadilah tempat anak untuk bercerita bukan tempat mereka rasa semakin tertekan "
     "dan cikgu kita bagi sokongan ruang kepada pelajar dan kepada calon yang terlibat saya nak ingatkan anda satu perkara "
     "keputusan peperiksaan itu memang sangat sangat penting tapi ia bukanlah ukuran keseluruhan velyu diri anda "
     "ataupun masa depan anda kalau anda rasa kecewa penat marah itu perasaan normal let it bi "
     "perasaan anda sebenarnya valid tapi jangan hadapinya seorang diri jangan {hadap} ini elon "
     "cakaplah dengan orang yang anda percaya")


def variants(tpl: str, **opts: list[str]) -> list[str]:
    out = [tpl]
    for k, vs in opts.items():
        out = [o.replace("{" + k + "}", v) for o in out for v in vs]
    return out


ISL = {  # island id: (start, end, [hypotheses])
    "A": (3.80, 25.90, variants(A, tular=["tular", "tu lah", "tularlah"],
                                d1=["satu disember", "satu hari bulan disember", "satu haribulan dua belas"])),
    "B": (26.80, 37.40, variants(B, d2=["dua disember", "dua hari bulan disember"])),
    "C": (38.36, 39.40, ["calon yang terlibat"]),
    "D": (40.10, 69.15, variants(D, bulan=["berbulan bulan", "berbulan bulanlah"], benda=["benda", "mende", "menda"])),
    "E": (69.70, 112.22, variants(E1, yang=["yang", "*", ""],
                                  ulang=["ulang soalan jawab", "perulang soalan jawab", "mengulang soalan jawab",
                                         "berulang soalan jawab"],
                                  sedar=["sedar", "sedap"])),
    "F": (112.90, 116.66, ["kena elakkan daripada terlalu mendesak atau membandingkan anak kita dengan orang lain"]),
    "G": (117.66, 173.95, variants(G, kecewa=["kekecewaan", "kecewaan"], hadap=["hadap", "harap", "hadapi"])),
    "H": (176.38, 177.70, ["apa apa pun teik ker"]),
}


def main() -> None:
    only = set(sys.argv[1:])
    bundle = torchaudio.pipelines.MMS_FA
    model = bundle.get_model(with_star=True).eval()
    tokenizer = bundle.get_tokenizer()
    aligner = bundle.get_aligner()
    audio, sr = sf.read(E / "audio.wav", dtype="float32")
    assert sr == bundle.sample_rate

    out = json.loads((E / "aligned.json").read_text()) if only and (E / "aligned.json").exists() else {}
    for iid, (a, b, hyps) in ISL.items():
        if only and iid not in only:
            continue
        wav = torch.from_numpy(audio[int(a * sr):int(b * sr)]).unsqueeze(0)
        with torch.inference_mode():
            emission, _ = model(wav)
        ratio = wav.shape[1] / emission.shape[1] / sr  # seconds per frame
        scored = []
        for h in hyps:
            words = h.split()
            spans = aligner(emission[0], tokenizer(words))
            scored.append((float(np.mean([s.score for ws in spans for s in ws])), h, words, spans))
        scored.sort(key=lambda x: -x[0])
        score, h, words, spans = scored[0]
        out[iid] = {
            "hyp": h, "score": round(score, 3),
            "words": [{"text": w, "start": round(a + ws[0].start * ratio, 3), "end": round(a + ws[-1].end * ratio, 3),
                       "score": round(float(np.mean([s.score for s in ws])), 3)} for w, ws in zip(words, spans)],
        }
        print(f"{iid} score={score:.3f}  ({len(hyps)} hyps; runner-up {scored[1][0]:.3f})" if len(hyps) > 1
              else f"{iid} score={score:.3f}")
    out = dict(sorted(out.items(), key=lambda kv: kv[1]["words"][0]["start"]))
    (E / "aligned.json").write_text(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
