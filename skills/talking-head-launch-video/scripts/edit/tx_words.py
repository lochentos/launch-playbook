"""Word timestamps for the talking-head takes with faster-whisper. Run it where Hugging Face is reachable (a linked computer's shell); the cloud workspace usually blocks it.
usage: PROMPT="Acme Studio, plugin, timeline" python3 tx_words.py MODEL_DIR TAKES_DIR CLIP_ID [CLIP_ID ...]
  MODEL_DIR  a downloaded faster-whisper-small model folder (Systran/faster-whisper-small)
  TAKES_DIR  one 16 kHz mono wav per clip, same stem as the clip:  ffmpeg -i CLIP.MP4 -ac 1 -ar 16000 TAKES_DIR/CLIP.wav
  TAKE_GLOB  env, clip id -> stem pattern (default DJI_*_{c}_D)
Merges into TAKES_DIR/words.json ({clip: [[start, end, word, prob], ...]}) - never overwrites other clips.
Prints each clip as word(start-end) so you can pick in/out points; ~10 s per 30 s clip on 4 cores."""
import sys, os, json, glob
from faster_whisper import WhisperModel
model_dir, D = sys.argv[1], sys.argv[2]; G = os.environ.get('TAKE_GLOB', 'DJI_*_{c}_D')
m = WhisperModel(model_dir, device="cpu", compute_type="int8", cpu_threads=4)
P = f"{D}/words.json"; out = json.load(open(P)) if os.path.exists(P) else {}
for c in sys.argv[3:]:
    f = glob.glob(f"{D}/{G.format(c=c)}.wav")[0]
    segs, _ = m.transcribe(f, language="en", word_timestamps=True, beam_size=5, condition_on_previous_text=False,
                           initial_prompt=os.environ.get('PROMPT', ''))
    out[c] = [[round(w.start, 2), round(w.end, 2), w.word.strip(), round(w.probability, 2)] for s in segs for w in s.words]
    print('==', c); print(' '.join(f'{w[2]}({w[0]:.2f}-{w[1]:.2f})' for w in out[c]))
    json.dump(out, open(P, 'w'))      # save after every clip
