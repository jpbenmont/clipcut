# Clip Cut by Sevorse

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="web/brand/logo-github-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="web/brand/logo-email.png">
    <img src="web/brand/logo-github-dark.png" alt="Clip Cut by Sevorse" width="300">
  </picture>
</p>

**Clip Cut** is a free, open-source AI video clipping platform by **[Sevorse](https://www.sevorse.com)** that turns long YouTube, Twitch, and Kick videos, podcasts, and live streams into captioned 9:16 vertical Shorts, Reels, and TikToks — with **zero watermark** and **no subscription**.

---

## Highlights

- **AI Highlight Selection:** Transcribes audio locally with NVIDIA Parakeet (`sherpa-onnx`), then uses your local Ollama model or any cloud AI provider (Gemini, Groq, OpenAI, Claude, DeepSeek, OpenRouter, etc.) to pick the highest-retention moments, hooks, and titles.
- **Word-by-Word Animated Captions:** Crisp **Bounce**, **Hype**, and **Clean** styles with custom fonts, colors, highlight animations, Hinglish/multi-language captions, and an interactive clip editor.
- **Smart 9:16 Vertical Layouts:** Blurred Fill, Zoomed In, Centre Crop, Split Screen, Podcast Split, and Gameplay + Facecam auto-detection.
- **Live Stream Clipping:** Record live Twitch, Kick, and YouTube broadcasts and generate captioned clips while the stream is still running.
- **Sky Glass UI:** Clean daylight-sky frosted glass interface with rounded-box cards, dark obsidian CTAs, and hidden scrollbars across desktop and mobile.
- **Built-In Google & AI Discovery SEO:** Includes 6 dedicated free-tool landing pages (`/free-ai-video-clipper`, `/free-youtube-clip-maker`, `/free-twitch-clip-maker`, `/free-kick-clip-maker`, `/free-podcast-clip-maker`, `/free-video-caption-generator`), dynamic `/sitemap.xml`, `/robots.txt`, JSON-LD Schema markup, and `/llms.txt`.
- **Hardened Public Hosting:** Multi-user accounts (`PEAKCUT_ACCOUNTS=1`), strict host OS lockdown (`PEAKCUT_LOCK_HOST=1`), `Secure + HttpOnly` cookies (`PEAKCUT_SECURE_COOKIES=1`), SSRF protection, and per-user disk/upload/video limits.

---

## Quick Start (Local Computer)

Requirements: **Python 3.11+**, **FFmpeg**, and either **Ollama** (free local AI) or an API key (Gemini, Groq, OpenAI, etc.).

```bash
git clone https://github.com/jpbenmont/clipcut.git clipcut
cd clipcut
python -m venv .venv
# Windows: .venv\Scripts\python -m pip install -r requirements.txt
# Mac/Linux: .venv/bin/python -m pip install -r requirements.txt
```

Download the English speech model once (~480 MB):

```bash
python -m studio.fetch_model
```

Start the server:

```bash
python -m studio.server
```

Open **http://127.0.0.1:8765**, click the **AI** card in the sidebar, pick your AI provider (e.g., local **Ollama** with `mistral:latest` or `qwen2.5:7b`, or free **Gemini** / **Groq**), and press **Save and test**.

---

## Hosting Publicly for Free

### Option A: Cloudflare Tunnel (From Your Own PC / GPU)
See [PUBLIC-HOSTING-GUIDE.md](PUBLIC-HOSTING-GUIDE.md) for the complete zero-cost setup using Cloudflare Tunnel (free HTTPS, zero open router/firewall ports, strict localhost binding, and `PEAKCUT_LOCK_HOST=1` host OS protection).

### Option B: Cloud VPS with Docker
See [DEPLOY.md](DEPLOY.md) for single-server deployment with PostgreSQL and automatic HTTPS via Caddy:

```bash
cp .env.example .env
# Edit .env with your domain, Postgres password, and AI settings
docker compose up -d --build
```

Create your admin account after signing up on your site:

```bash
python -m studio.admin grant you@example.com
```

---

## Customizing Branding & Background

- Replace the sky background image at `web/brand/sky-bg.jpg`
- Replace logos & icons in `web/brand/` (`logo.svg`, `logo-light.svg`, `favicon.svg`, `logo-email.png`, `clipcut.ico`)

---

## Security & Configuration

All runtime settings are configured via environment variables (see [.env.example](.env.example); internal `PEAKCUT_*` variable names are preserved for drop-in compatibility):

- `PEAKCUT_ACCOUNTS=1` — Enable public multi-user sign-up & isolated workspaces
- `PEAKCUT_LOCK_HOST=1` — Strictly disable remote host OS/filesystem/update/shutdown routes
- `PEAKCUT_SECURE_COOKIES=1` — Enforce `Secure; HttpOnly; SameSite=Lax` cookies behind HTTPS proxies/tunnels
- `PEAKCUT_PUBLIC_URL=https://your-domain.com` — Automatically updates all SEO canonical tags, `/sitemap.xml`, `/robots.txt`, and `/llms.txt`
- `PEAKCUT_KEEP_SOURCE=0` & `PEAKCUT_TIDY=1` — Automatically remove raw source videos after clips render

---

## Tests

```bash
python tests/run.py
```

---

## License & Attribution

- Code is released under the [MIT License](LICENSE). Built by **[Sevorse](https://www.sevorse.com)**, based on MIT-licensed open-source clipping software.
- Speech models: NVIDIA Parakeet TDT 0.6b v2 (CC-BY-4.0). Caption fonts in `studio/fonts/` are under the SIL Open Font License.
- See [TRADEMARKS.md](TRADEMARKS.md) regarding the **Clip Cut** name, **Sevorse** brand, and mascot artwork.
