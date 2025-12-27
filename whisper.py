

from faster_whisper import WhisperModel

model = WhisperModel("large-v3", device="cuda")

segments, info = model.transcribe("input.wav", language="zh")

text = "".join([seg.text for seg in segments])
print("You said:", text)