# Clip Cut by Sevorse — Free Public Hosting Guide (Option A)

Host **Clip Cut by Sevorse** publicly on the internet for **$0/month** from your RTX 4060 PC using **Cloudflare Tunnel** (free automatic HTTPS, hides your home IP, no router port-forwarding needed).

---

## 1. Go Live Right Now (Instant Free HTTPS Link — No Domain Needed Yet)

1. Close any local single-user Clip Cut window first (so port `8765` is free).
2. Double-click **`Start-ClipCut-Public.bat`** in `your Clip Cut folder`.
3. It automatically:
   - Starts **Ollama** (`mistral:latest`, 16k context on your RTX 4060 GPU)
   - Starts **Clip Cut** in **Public Safe Mode**:
     - `PEAKCUT_ACCOUNTS=1` (every public user gets their own private login & clips)
     - `PEAKCUT_UPDATE_CHECK=0` (keeps your **Clip Cut by Sevorse** branding intact)
     - `PEAKCUT_KEEP_SOURCE=0` & `PEAKCUT_TIDY=1` (auto-deletes big raw videos after clips render)
     - `PEAKCUT_MAX_UPLOAD_MB=500`, `PEAKCUT_MAX_VIDEO_HOURS=2`, `PEAKCUT_MAX_USER_GB=2`, `PEAKCUT_MAX_JOBS_PER_USER=2`
   - Opens a free **Cloudflare Quick Tunnel** and prints your live HTTPS link (`https://xxxx.trycloudflare.com`).
4. Sign up on your own site first, then make yourself Admin in PowerShell:
   ```powershell
   cd <your-clipcut-folder>
   .\.venv\Scripts\python.exe -m studio.admin grant your@email.com
   ```
   *(Your admin dashboard lives at `/admin`.)*

---

## 2. Connect Your Custom Domain Later (Takes 2 Minutes)

Whenever you pick your domain (for example `clipcut.sevorse.com`):

1. Log in to **Cloudflare Dashboard → Zero Trust → Networks → Tunnels → Create a tunnel** (free).
2. Copy the **Tunnel Token** and map Public Hostname `clipcut.sevorse.com` → `http://127.0.0.1:8765`.
3. Create a file named `.env` in `.env (in your Clip Cut folder)` with:
   ```ini
   PEAKCUT_PUBLIC_URL=https://clipcut.sevorse.com
   CF_TUNNEL_TOKEN=paste-your-cloudflare-tunnel-token-here
   PEAKCUT_CONTACT_EMAIL=support@sevorse.com
   PEAKCUT_LEGAL_NAME=Sevorse
   ```
4. Double-click **`Start-ClipCut-Public.bat`** again — it automatically runs your permanent domain tunnel AND updates every canonical tag, `/sitemap.xml`, `/robots.txt`, and `/llms.txt` to your custom domain!

---

## 3. Instant Telegram Alerts & CSV User Export

Every public signup collects and validates:
- **Name**, **Real Working Email** (blocks disposable/fake/test domains, `+` aliases, Gmail dot duplicates, and checks live DNS MX records), **Unique WhatsApp Number**, **Country**, **Why (Purpose)**, plus **Source Page / UTM**, **IP**, and **Device**.
- **Anti-Spam IP & Device Guard (`PEAKCUT_MAX_SIGNUPS_PER_IP=1`):** Strictly limits public signups to **1 account per IP and per browser device**. (Note: because shared Wi-Fi routers give everyone behind them the same public IP, change `PEAKCUT_MAX_SIGNUPS_PER_IP=2` or `3` in `.env` if you explicitly want multiple separate people on a shared Wi-Fi to sign up — duplicate browsers, duplicate WhatsApp numbers, and duplicate emails stay blocked.)
- **Download CSV:** Open `/admin` → **Users** → click **Download CSV** to export the full user table into Excel or Google Sheets.
- **Instant Telegram Pings on New Signups:**
  1. Create a bot via `@BotFather` on Telegram and get your Bot Token.
  2. Get your numeric Chat ID via `@userinfobot`.
  3. Add these two lines to `.env` (already git-ignored):
     ```ini
     PEAKCUT_ADMIN_TELEGRAM_TOKEN=123456:ABC-your-bot-token
     PEAKCUT_ADMIN_TELEGRAM_CHAT=123456789
     ```
  4. Restart `Start-ClipCut-Public.bat` — every new signup immediately pings your Telegram!

---

## 4. Built-In Google & AI Discovery SEO Pages

All 6 dedicated public landing pages + AI crawler feeds are live automatically:

- `/free-ai-video-clipper` — Free AI Video Clipper (No Watermark, No Subscription)
- `/free-youtube-clip-maker` — Free YouTube to Shorts AI Clip Maker
- `/free-twitch-clip-maker` — Free AI Twitch Live Stream & VOD Clip Maker
- `/free-kick-clip-maker` — Free AI Kick Stream & VOD Clip Maker
- `/free-podcast-clip-maker` — Free AI Podcast & Interview Clip Maker
- `/free-video-caption-generator` — Free AI Word-by-Word Video Caption Generator
- `/llms.txt` — Structured AI-crawler guide (ChatGPT, Perplexity, Gemini, Claude)
- `/sitemap.xml` — Dynamic XML sitemap for Google Search Console
- `/robots.txt` — Explicitly welcomes Googlebot & AI search crawlers on public pages while keeping `/app`, `/admin`, and `/api/` private

*(After connecting your domain, submit `https://your-domain/sitemap.xml` in Google Search Console for fast indexing.)*
