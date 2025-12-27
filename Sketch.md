
# Chinese Tutor Bot — V1 Sketch

## Goal (V1)
A local-first Chinese tutor bot that:
- listens to my spoken Mandarin
- transcribes what I said
- responds in Mandarin (and optionally English)
- gives *basic* feedback
- talks back to me

V1 priority: **conversation loop**, not perfect tone grading.

---

## Core Principles
- Local-first (privacy + speed)
- Simple pipeline (one happy path)
- No overengineering
- Ship something that talks back within 1 week

---

## System Overview

User (voice)
  ↓
Microphone
  ↓
Speech-to-Text (Whisper)
  ↓
Conversation / Teaching Logic (LLM)
  ↓
Text-to-Speech
  ↓
Audio reply to user

---

## Components

### 1. Speech Input
**Purpose:** Capture user audio

Options:
- Python mic recording (sounddevice / pyaudio)
- Save short WAV clips (5–10s)

Notes:
- No streaming in V1
- Push-to-talk is fine

---

### 2. Speech-to-Text (Mandarin)
**Tool:** Whisper (via faster-whisper)

Model:
- `small` or `medium`
- Language: Chinese (`zh`)

Output:
- Mandarin text
- timestamps (optional)

V1 ignores:
- tone accuracy
- phoneme-level analysis

---

### 3. Conversation / Tutor Brain
**Tool:** Ollama + Qwen2.5-Instruct

Model:
- `qwen2.5:7b-instruct` or `14b` if VRAM allows

Role:
- Mandarin tutor
- Patient, corrective, encouraging
- Speaks *mostly* Chinese
- Uses English only when helpful

System prompt (rough):
"You are a Mandarin Chinese tutor.
Speak primarily in Chinese.
Correct mistakes gently.
Encourage the student to respond in Chinese.
Keep responses concise.
Ask follow-up questions."

Inputs:
- User transcript
- Short conversation history

Outputs:
- Tutor response text

---

### 4. Teaching Logic (V1 = light)
**Handled inside LLM prompt**

Responsibilities:
- Decide when to correct
- Decide when to ask questions
- Decide when to switch to English
- Keep conversation flowing

V1 scope:
- Conversational practice
- Simple corrections
- Vocabulary reinforcement

NOT in V1:
- formal lesson plans
- spaced repetition
- tone grading
- progress tracking

---

### 5. Text-to-Speech (Mandarin)
**Options (pick one for V1):**

Option A (simple):
- Piper TTS (Mandarin voice)
- Offline, fast

Option B (better voice):
- Edge TTS (online)
- Slight dependency, better prosody

Output:
- Spoken Mandarin response

---

### 6. Audio Output
- Play generated speech immediately
- No UI needed
- CLI or minimal script is fine

---

## V1 Pipeline (Concrete)

1. Record user audio → `input.wav`
2. Whisper transcribes → `user_text`
3. Append to conversation history
4. Send to Qwen tutor → `reply_text`
5. Convert reply_text → `reply.wav`
6. Play audio
7. Loop

---

## Tech Stack

- OS: NixOS (stable, frozen)
- Language: Python
- Models:
  - Whisper (faster-whisper)
  - Qwen2.5-Instruct (Ollama)
- Audio:
  - sounddevice / pyaudio
  - simpleaudio / pygame for playback
- Optional:
  - Tailscale (remote access)

---

## File Structure (Suggestion)
