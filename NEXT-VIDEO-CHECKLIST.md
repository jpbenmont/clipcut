# Clip Cut by Sevorse — Next-Video Checklist

Quick routine for clipping every new video on this computer.

## 1. Start Clip Cut
- Double-click **`Start-ClipCut.bat`** in `your Clip Cut folder`.
- It automatically checks that **Ollama** is running, starts the Clip Cut server if needed, and opens **http://127.0.0.1:8765** in your browser.
- Keep the terminal window open while videos are processing or rendering.

## 2. Check AI Status (First Time / After Model Changes)
- Open **Settings → AI** in the left sidebar and confirm your AI service shows **Ready** (local Ollama `mistral:latest`, or Gemini / Groq if you switch to a free cloud key).

## 3. Add a Video
- Paste a permitted creator link (YouTube, Twitch, or Kick), **or** click **Upload video** to use a local MP4 file (useful if a link is private or blocked).
- Open **Options** before clicking **Make clips**:
  - **Clips:** e.g. `3`–`6`
  - **Length:** `15s`–`45s` (or up to `60s`)
  - **Quality:** `720p` for fast runs, `1080p` for final uploads
  - **Captions:** On (`Bounce`, `Hype`, or `Clean`)
  - **Layout:** `Blurred fill`, `Zoomed in`, `Fill screen`, or `Game + cam`

## 4. Review Before Downloading & Posting
Watch each finished clip all the way through and check:
- **Hook:** Strong first 2–3 seconds
- **Ending:** Clean cut, not mid-sentence
- **Captions:** Names, slang, and punctuation are accurate
- **Face / HUD:** Nothing important is cropped off
- **Audio:** Clear and in sync

## 5. Transfer to Phone & Post Manually
- Click **Download** to save the MP4 to your Downloads folder (original files are also saved inside `<your-clipcut-folder>/data`).
- Send to your phone via **USB cable**, **Google Drive**, or **WhatsApp as a Document** (avoid normal WhatsApp video send so quality isn't compressed).
- Publish manually and follow any campaign caption, tag, platform, and deadline rules.

## Troubleshooting Tips
- **Never delete the `data` folder** if a job stalls — it holds your database, AI settings, speech models, and clips.
- If a YouTube link fails or gets rate-limited, download/obtain the creator's original MP4 and use **Upload video**.
- Wait for rendering to finish before putting your laptop to sleep or closing the Clip Cut window.
