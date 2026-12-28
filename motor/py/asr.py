import sys,json
from faster_whisper import WhisperModel
m=WhisperModel("base.en",compute_type="int8",cpu_threads=4)
import soundfile as sf,scipy.signal as g
w,sr=sf.read(sys.argv[1],dtype="float32")
w=w.mean(1);w=g.resample_poly(w,1,3).astype("float32")
s,_=m.transcribe(w,beam_size=1)
print("\n".join(f"{x.start:.1f} {x.text}" for x in s))
