"""Generate audio/<m|f>/<fnv1a(key)>.mp3: each key is spoken by an Arabic neural voice from the Arabic spelling made by
akk.tts() (Semitic sounds q, ṣ, ṭ, ḫ and long vowels are native to it; e sounds as i).
Needs: pip install edge-tts.  Usage: node tools/texts.js > /tmp/t.json && python tools/gen_audio.py /tmp/t.json
Existing files are skipped: delete audio/ after changing the voice or akk.tts()."""
import asyncio, json, os, sys
import edge_tts

VOICES = {'m': 'ar-SA-HamedNeural', 'f': 'ar-SA-ZariyahNeural'}
RATE = '-20%'  # slow: learners and a reconstructed language
ROOT = os.path.join(os.path.dirname(__file__), '..', 'audio')

def fnv(s):
    h = 0x811c9dc5
    for b in s.encode('utf8'):
        h = ((h ^ b) * 0x01000193) & 0xffffffff
    return f'{h:08x}'

async def main(path):
    data = json.load(open(path, encoding='utf8'))
    sem, jobs = asyncio.Semaphore(8), []
    for g, items in data.items():
        os.makedirs(os.path.join(ROOT, g), exist_ok=True)
        for key, text in items.items():
            out = os.path.join(ROOT, g, fnv(key) + '.mp3')
            if text and not os.path.exists(out): jobs.append((g, text, out))
    print(len(jobs), 'files to generate')
    async def one(g, t, out):
        async with sem:
            for attempt in range(3):
                try:
                    await edge_tts.Communicate(t, VOICES[g], rate=RATE).save(out); return
                except Exception as e:
                    if attempt == 2:
                        print('FAIL', g, t, e)
                        if os.path.exists(out): os.remove(out)   # never leave an empty file behind
                    await asyncio.sleep(2)
    await asyncio.gather(*(one(*j) for j in jobs))

asyncio.run(main(sys.argv[1]))
