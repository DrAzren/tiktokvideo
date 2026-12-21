import json, re, difflib
from faster_whisper import WhisperModel
script = open("vo_prompt_v4.txt").read()
clean = re.sub(r"\[[^\]]+\]\s*", "", script)
m = WhisperModel("medium", device="cpu", compute_type="int8")
import soundfile as sf
audio,_=sf.read("vo16k.wav",dtype="float32")
segs, _ = m.transcribe(audio, language="ms", word_timestamps=True, initial_prompt=None, vad_filter=False, condition_on_previous_text=False)
ww = [w for s in segs for w in s.words]
json.dump([{"w": w.word.strip(), "s": w.start, "e": w.end} for w in ww], open("whisper_words.json","w"), ensure_ascii=False, indent=0)
norm = lambda x: re.sub(r"[^\w]", "", x.lower())
sw = clean.split()
a = [norm(x) for x in sw]; b = [norm(w.word) for w in ww]
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
out = [None]*len(sw)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for k in range(i2-i1): out[i1+k] = (ww[j1+k].start, ww[j1+k].end)
    elif j2 > j1:  # spread replaced span evenly
        s0, e0 = ww[j1].start, ww[j2-1].end; n = i2-i1
        for k in range(n): out[i1+k] = (s0+(e0-s0)*k/n, s0+(e0-s0)*(k+1)/n)
# fill gaps by interpolation
for i in range(len(out)):
    if out[i] is None:
        p = next((out[j][1] for j in range(i-1,-1,-1) if out[j]), 0)
        q = next((out[j][0] for j in range(i+1,len(out)) if out[j]), p+0.3)
        out[i] = (p, q)
json.dump({"language_code":"ms","words":[{"text":t,"start":round(s,3),"end":round(e,3)} for t,(s,e) in zip(sw,out)]},
          open("words.json","w"), ensure_ascii=False, indent=0)
print(len(sw), len(ww), round(sm.ratio(),3))
