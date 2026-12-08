# 🎙️ GameDub v4 PRO — Live Zero-Mod Game Translator & Neural Voice Dubber

Translate and **live-dub ANY PC game, RPG, JRPG, Visual Novel, or Console Emulator** into Italian, Portuguese (BR), Spanish, French, or English in real time — **100% Free, Zero Mods, Anti-Cheat Safe**.

## ✨ Key Features
- **⚡ ~6ms Native Windows OCR (WinRT)**: Reads subtitles directly from screen memory with near-zero CPU overhead (automatic RapidOCR fallback for Japanese).
- **🌐 High-Quality Google Translate + ⚡ 60ms Offline Mode**: Natural RPG translations by default with automatic offline `CTranslate2 int8` fallback if internet drops (or 1-click Offline Mode).
- **🔊 Local Neural Voice Dubbing (Kokoro-82M)**: Human-like voices running 100% locally on CPU with micro-clause streaming, parallel prefetch, silence trimming, and gapless playback.
- **🎮 Built for Real 3D Games**:
  - **3D Anti-Motion Filter**: Ignores moving 3D camera backgrounds behind static white/yellow subtitles.
  - **Auto-Start on Box Release**: Drag a rectangle over the subtitle box and dubbing starts immediately.
  - **Click-Through HUD Overlay (`F10`)**: Mouse clicks pass right through the translated subtitles into your game.
  - **Per-Game Auto-Profiles**: Remembers your subtitle box for each game automatically.
  - **Typewriter Debounce**: Handles letter-by-letter JRPG dialogue smoothly.
  - **Audio Ducking**: Gently lowers game volume while GameDub speaks.
  - **Multi-Voice RPG Auto-Speaker**: Automatically switches between Male & Female voices.
  - **Custom Glossary (`glossary.json`)**: Keeps proper nouns and lore terms consistent.

## 🚀 Quick Start (3 Steps)
1. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
2. Run `START_GAMEDUB.bat` (or `START_DEMO_AND_GAMEDUB.bat` to test with the built-in RPG demo).
3. Click **⛶ Select Box**, drag over your game's subtitles, and release — live dubbing starts immediately!

## ⌨️ Global Hotkeys (Work Inside Any Game)
- **`F8`** — Start / Stop Live Dub
- **`F9`** — Replay / Force Re-Read current dialogue
- **`F10`** — Lock / Unlock Click-Through Overlay

## 📦 Building Portable `.exe`
Run `BUILD_EXE.bat` to generate `dist\GameDub\GameDub.exe` (Kokoro models auto-download on first launch on any PC).
