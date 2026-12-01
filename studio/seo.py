"""Public Google & AI SEO pages, 12-language hreflang routes, sitemap XML, and /llms.txt for Clip Cut by Sevorse.

Every standalone product, tool, comparison, FAQ, and AI-info page is indexable at its own clean URL in English
and 11 major world languages (/{lang} and /{lang}/{slug}), with full hreflang annotations, canonical URLs,
Open Graph cards, Google Search Console verification support, and rich Schema.org JSON-LD (@graph).
"""
import html as _h
import json
from pathlib import Path

from . import config

WEB = config.ROOT / "web"

# 14 dedicated standalone indexable pages (covering Free Tools, Product pages, Comparisons, FAQ & AI/LLMs Info)
SEO_PAGES = {
    "free-ai-video-clipper": {
        "cat": "tool",
        "short": "Free AI Video Clipper",
        "title": "Free AI Video Clipper (No Watermark, No Subscription) | Clip Cut by Sevorse",
        "desc": "Turn long videos into viral 9:16 vertical Shorts, Reels, and TikToks for free with AI. Word-by-word animated captions, automatic hooks, zero watermark, no subscription.",
        "keywords": "free ai video clipper, free clipping tool, ai video clipping tool free, free opus clip alternative, free vizard alternative, ai shorts maker no watermark, clip cut by sevorse",
        "badge": "100% Free · Zero Watermark · No Subscription",
        "h1": "Free AI Video Clipper for Viral Shorts, Reels & TikTok",
        "lede": "Paste any YouTube, Twitch, or Kick link — or upload an MP4. Clip Cut by Sevorse finds the most engaging moments, crops to vertical 9:16, adds word-by-word captions and hooks, and exports clean MP4s with zero watermark.",
        "placeholder": "Paste a YouTube, Twitch, or Kick video link",
        "cta": "Clip video free",
        "steps": [
            ("1. Paste a link or upload MP4", "Drop in any YouTube, Twitch, or Kick video URL, or upload your own MP4, MOV, or MKV recording directly."),
            ("2. AI finds the peak moments", "Speech recognition transcribes every word, then AI ranks the strongest hooks, punchlines, and reactions."),
            ("3. Export clean 9:16 MP4 clips", "Download ready-to-post vertical clips with animated word-by-word captions, custom layouts, and zero watermarks."),
        ],
        "features": [
            ("Zero Watermark Forever", "Every clip exports clean in crisp 1080×1920 vertical 9:16 — no forced brand logos or blurred corners."),
            ("Free OpusClip & Vizard Alternative", "No credit cards, no minute paywalls, and no surprise monthly subscriptions to unlock HD exports."),
            ("Word-by-Word Animated Captions", "Choose Bounce, Hype, or Clean caption styles with accurate word timing, Hinglish/English support, and instant editing."),
            ("Smart Vertical Layouts", "Switch between Blurred Fill, Zoomed In, Fill Screen, Split Screen, and Gameplay + Facecam detection."),
            ("Automatic Viral Hooks & Titles", "AI writes attention-grabbing top hook text and post descriptions for every clip automatically."),
            ("Full Trim & Caption Editor", "Fine-tune clip start/end timestamps, rewrite any word in the captions, and re-render in seconds."),
        ],
        "faqs": [
            ("Is Clip Cut really a free AI video clipper with no watermark?", "Yes. Clip Cut by Sevorse exports clean 9:16 vertical MP4 clips with animated captions and zero watermarks or paid subscriptions."),
            ("How is Clip Cut different from OpusClip or Vizard?", "Paid clippers lock HD exports behind monthly plans or add watermarks on free tiers. Clip Cut is a free, open-source AI clipping tool by Sevorse with full 1080×1920 output and full caption/layout controls."),
            ("Which video platforms and file types work?", "You can paste direct YouTube, Twitch, and Kick links or upload local MP4, MOV, MKV, and WebM video files."),
            ("Can I edit the AI captions and trim clips before downloading?", "Yes. Click any generated clip to edit individual caption words, change caption styles (Bounce, Hype, Clean), swap layouts, or adjust start and end times."),
        ],
    },
    "free-youtube-clip-maker": {
        "cat": "tool",
        "short": "Free YouTube Clip Maker",
        "title": "Free YouTube to Shorts AI Clip Maker (No Watermark) | Clip Cut by Sevorse",
        "desc": "Convert long YouTube videos into viral YouTube Shorts, Instagram Reels, and TikToks for free. AI picks the best moments, crops to 9:16 vertical, and adds animated captions.",
        "keywords": "free youtube clip maker, youtube to shorts ai free, youtube video to reels converter, ai youtube clipper no watermark, make shorts from youtube video free",
        "badge": "YouTube → Shorts, Reels & TikTok",
        "h1": "Free YouTube to Shorts AI Clip Maker",
        "lede": "Turn any 1-hour YouTube video or livestream replay into punchy 15–60 second vertical Shorts with animated captions and viral hooks — completely free with Clip Cut by Sevorse.",
        "placeholder": "Paste a YouTube video URL (youtube.com or youtu.be)",
        "cta": "Make Shorts free",
        "steps": [
            ("1. Paste your YouTube link", "Drop in any YouTube video or VOD URL (or upload your original MP4) and pick how many clips and what length you want."),
            ("2. AI selects top Shorts moments", "Clip Cut reads the transcript, identifies complete self-contained stories and hooks, and avoids mid-sentence cuts."),
            ("3. Download 9:16 Shorts MP4s", "Preview captions, hook text, and framing in your browser, then download clean 1080×1920 MP4 files ready for Shorts, Reels, and TikTok."),
        ],
        "features": [
            ("Built for YouTube Shorts (9:16)", "Automatically reframes 16:9 widescreen YouTube videos into crisp 1080×1920 vertical format."),
            ("Fast Transcript-First AI Scanning", "Scans hour-long YouTube videos in minutes to find high-retention moments without manual scrubbing."),
            ("Customizable Clip Length", "Choose exact minimum and maximum clip lengths (15–45s for Reels or 30–60s for Shorts)."),
            ("Bounce, Hype & Clean Captions", "Bold, easy-to-read word-by-word captions styled for mobile feeds — editable before final download."),
            ("Range Clipping for Long Videos", "Only want clips from minute 20 to minute 45 of a 3-hour video? Set a custom start and end range."),
            ("No Watermark, Free Exports", "Every YouTube Short exports clean without watermarks or locked resolutions."),
        ],
        "faqs": [
            ("How do I turn a long YouTube video into YouTube Shorts for free?", "Paste the YouTube URL into Clip Cut by Sevorse, pick your clip count and duration, turn on Captions, and press Make clips."),
            ("Does Clip Cut work on 2-hour YouTube videos and VODs?", "Yes. Clip Cut handles multi-hour YouTube videos and lets you pick a custom minute range if you only want highlights from part of a video."),
            ("What if a YouTube video is private or restricted?", "Upload your original MP4 file directly using the Upload button — all AI clipping and caption features work identically."),
            ("Are the exported YouTube Shorts watermark-free?", "Yes, every exported MP4 is 100% watermark-free in vertical 9:16 format."),
        ],
    },
    "free-twitch-clip-maker": {
        "cat": "tool",
        "short": "Free Twitch Clip Maker",
        "title": "Free AI Twitch Clip Maker — Live Streams & VODs | Clip Cut by Sevorse",
        "desc": "Automatically clip Twitch live streams and multi-hour VODs into vertical TikToks, Reels, and Shorts for free. AI detects hype moments, facecams, and adds animated captions.",
        "keywords": "free twitch clip maker, twitch vod to tiktok ai free, twitch live stream clipper, gaming clip maker facecam 9:16, free twitch clipper no watermark",
        "badge": "Twitch Live & VODs · Facecam Layout",
        "h1": "Free AI Twitch Clip Maker for Streams & VODs",
        "lede": "Stop scrubbing through 6-hour Twitch VODs. Clip Cut by Sevorse finds clutches, funny reactions, and hype moments automatically — complete with Gameplay + Facecam vertical framing and captions.",
        "placeholder": "Paste a Twitch VOD or channel link (twitch.tv/...)",
        "cta": "Clip Twitch free",
        "steps": [
            ("1. Paste a Twitch VOD or add a streamer", "Drop in a Twitch VOD link, upload a stream recording, or add a creator workspace to clip them while they are live."),
            ("2. AI picks hype moments & detects facecam", "AI scores every funny reaction and clutch play while facecam layout keeps both gameplay and streamer reaction sharp."),
            ("3. Export vertical gaming clips", "Download 9:16 vertical gaming clips with bold Bounce/Hype captions ready for TikTok, Reels, and YouTube Shorts."),
        ],
        "features": [
            ("Gameplay + Facecam Vertical Mode", "Automatically frames the streamer's webcam cleanly alongside full-screen gameplay for 9:16 mobile viewing."),
            ("Live Stream Auto-Clipping", "Record live Twitch channels and generate captioned highlight clips while the stream is still running."),
            ("Built for Long Gaming VODs", "Handles multi-hour gaming streams and ranks the funniest, loudest, and most shareable moments first."),
            ("Streamer Workspaces", "Keep each creator's channels, caption style, layout, and clips neatly organized in one dashboard."),
            ("High-Energy Gaming Captions", "Bold Poppins & Anton word-by-word captions with yellow highlight pops built for fast gaming clips."),
            ("100% Free & Zero Watermark", "Export unlimited vertical gaming clips cleanly without paying per minute."),
        ],
        "faqs": [
            ("Can Clip Cut turn Twitch VODs into vertical TikToks with my facecam?", "Yes. Choose the Gameplay + Facecam layout and Clip Cut formats your 16:9 Twitch VOD into a clean 9:16 vertical clip."),
            ("Does it clip live Twitch streams while they are still live?", "Yes. Add a Twitch streamer workspace and Clip Cut records and surfaces captioned clips while the broadcast is live."),
            ("Will AI captions catch gaming slang and callouts?", "Yes, and you can click any clip to tweak spelling of player names or game terms and re-render cleanly in seconds."),
            ("Is there any watermark on Twitch clips?", "No. Every clip exports clean with zero watermarks."),
        ],
    },
    "free-kick-clip-maker": {
        "cat": "tool",
        "short": "Free Kick Clip Maker",
        "title": "Free AI Kick Stream & VOD Clip Maker | Clip Cut by Sevorse",
        "desc": "Turn Kick live streams and VODs into captioned 9:16 vertical Reels, TikToks, and Shorts for free. AI finds viral moments, writes hooks, and exports clean MP4 clips.",
        "keywords": "free kick clip maker, kick vod to tiktok ai, kick stream clipper free, clip kick live streams ai, kick clips vertical captions",
        "badge": "Kick Live & VODs · Instant Vertical Clips",
        "h1": "Free AI Kick Stream & VOD Clip Maker",
        "lede": "Clip Kick broadcasts and replays into viral vertical Reels, TikToks, and Shorts in minutes. Clip Cut by Sevorse handles transcription, AI highlight detection, vertical framing, and captions for free.",
        "placeholder": "Paste a Kick VOD or stream link (kick.com/...)",
        "cta": "Clip Kick free",
        "steps": [
            ("1. Paste a Kick link or upload VOD", "Drop in a Kick VOD URL or add a Kick streamer to monitor and record live broadcasts."),
            ("2. AI finds the viral moments", "Clip Cut transcribes speech and uses AI to pinpoint standout reactions, stories, and high-energy clips."),
            ("3. Review captions & export MP4", "Check the hook, framing, and word-by-word captions, then download clean 9:16 MP4 files ready to post."),
        ],
        "features": [
            ("Direct Kick Support", "Works seamlessly with Kick VODs, live channels, and uploaded stream recordings."),
            ("Live Stream Buffering & Clipping", "Monitor Kick creators and generate captioned clips while their stream is still live."),
            ("Viral Hook Headings", "Automatically adds punchy top-of-frame hook text designed to stop mobile scrollers."),
            ("Flexible 9:16 Layouts", "Choose Blurred Fill, Zoomed In, Centre Crop, Split Screen, or Gameplay + Facecam."),
            ("Fast Campaign Clipping Workflow", "Ideal for clippers working on creator campaigns who need clean, fast, watermark-free exports."),
            ("Zero Subscription Fees", "Free AI clipping by Sevorse with full-resolution 1080×1920 MP4 output."),
        ],
        "faqs": [
            ("How can I make vertical clips from Kick streams for free?", "Paste a Kick link into Clip Cut by Sevorse (or add the Kick streamer for live clipping), pick your caption style, and export clean 9:16 MP4s."),
            ("Does Clip Cut work for Kick live streams as well as replays?", "Yes — both live Kick recordings and finished VODs/uploads are supported."),
            ("Can I customize captions and branding for creator clipping campaigns?", "Yes. Customize caption fonts, colors, animations, hook text, and layouts per clip or save reusable Styles."),
            ("Are Kick clip exports free of watermarks?", "Yes, 100% watermark-free."),
        ],
    },
    "free-podcast-clip-maker": {
        "cat": "tool",
        "short": "Free Podcast Clip Maker",
        "title": "Free AI Podcast Clip Maker — Split Screen & Captions | Clip Cut by Sevorse",
        "desc": "Turn long video podcasts and interviews into viral vertical Shorts, Reels, and TikToks for free. AI finds complete stories, supports 2-person split screen, and adds crisp captions.",
        "keywords": "free podcast clip maker, ai podcast to shorts free, podcast split screen vertical clipper, interview clip generator ai, free podcast reels maker",
        "badge": "Podcasts & Interviews · Split-Screen 9:16",
        "h1": "Free AI Podcast & Interview Clip Maker",
        "lede": "One 90-minute podcast episode holds a week of viral Reels and Shorts. Clip Cut by Sevorse finds the sharpest stories and takeaways, frames two speakers cleanly in vertical 9:16, and adds studio-grade captions for free.",
        "placeholder": "Paste a YouTube podcast link or upload your episode",
        "cta": "Clip podcast free",
        "steps": [
            ("1. Add your podcast episode", "Paste the YouTube podcast URL or upload your raw MP4/MOV video podcast directly."),
            ("2. Pick Split-Screen or Podcast Layout", "Choose Split Screen or Podcast layout so both host and guest look crisp stacked vertically in 9:16."),
            ("3. Export captioned highlight clips", "AI extracts self-contained answers and punchlines with accurate word-by-word captions ready to publish."),
        ],
        "features": [
            ("Podcast & Split-Screen Layouts", "Stack two speakers cleanly one above the other, or switch smoothly with active camera framing."),
            ("Complete Thought & Story Cuts", "AI looks for clean hook-to-payoff segments instead of cutting speakers off mid-sentence."),
            ("Clean, Hype & Bounce Captions", "Pick minimal Clean captions for business podcasts or bold Bounce/Hype captions for comedy shows."),
            ("Hinglish & Multi-Language Captions", "Supports English speech transcription plus caption translation/transliteration options including Hinglish."),
            ("Editable Transcripts & Hook Cards", "Fix guest names, brand names, or custom hook headlines before rendering the final MP4."),
            ("Zero Watermark & 1080×1920 Output", "Studio-ready vertical podcast clips completely free with no subscription."),
        ],
        "faqs": [
            ("What is the best free AI tool to turn podcasts into vertical Reels and Shorts?", "Clip Cut by Sevorse turns full video podcasts into captioned 9:16 vertical clips for free, with dedicated Split Screen and Podcast layouts and zero watermarks."),
            ("How does Split Screen work for two-person podcasts?", "Clip Cut takes the left half and right half of your widescreen interview and stacks them cleanly into a 1080×1920 vertical frame so both speakers stay visible."),
            ("Can I process 1-hour or 2-hour video podcast files?", "Yes — both long YouTube podcast links and direct local MP4 uploads are supported."),
            ("Can I fix guest names in the captions?", "Yes. Open any clip in the Clip Cut editor to correct any word in the captions and re-render in seconds."),
        ],
    },
    "free-video-caption-generator": {
        "cat": "tool",
        "short": "AI Caption Generator",
        "title": "Free AI Video Caption Generator (Word-by-Word Shorts & Reels) | Clip Cut by Sevorse",
        "desc": "Add viral word-by-word animated captions to vertical videos, Shorts, Reels, and TikToks for free. Bounce, Hype, and Clean styles with accurate timing and zero watermarks.",
        "keywords": "free ai video caption generator, word by word captions generator free, auto captions for reels shorts tiktok, animated subtitles free no watermark, hinglish captions generator",
        "badge": "Word-by-Word Captions · Bounce, Hype & Clean",
        "h1": "Free AI Word-by-Word Video Caption Generator",
        "lede": "Generate crisp, scroll-stopping animated captions synced to every spoken word. Choose Bounce, Hype, or Clean styles, customize fonts and colors, edit any word, and export watermark-free MP4s with Clip Cut by Sevorse.",
        "placeholder": "Paste a video link or upload an MP4 to add captions",
        "cta": "Generate captions free",
        "steps": [
            ("1. Upload a video or paste a link", "Upload your MP4/MOV video or paste a YouTube, Twitch, or Kick link directly into Clip Cut."),
            ("2. Pick your animated caption style", "Select Bounce (pop highlight), Hype, or Clean — or build your own custom font, size, and color preset in Styles."),
            ("3. Review words & download MP4", "Edit any caption word in seconds and export your video with burned-in, pixel-sharp 1080×1920 captions."),
        ],
        "features": [
            ("Word-Level Speech Sync", "Uses NVIDIA Parakeet neural speech recognition for tight word-by-word timing on every syllable."),
            ("Three Signature Preset Styles", "Switch between Bounce, Hype, and Clean captions — or customize font, outline, color, highlight, and vertical position."),
            ("Hinglish & Multi-Language Support", "Supports English captions plus Hinglish (Roman Hindi/Urdu), Spanish, French, German, Portuguese, Indonesian, and Turkish."),
            ("AI Caption Proofreading", "AI cleans up punctuation, capitalization, and common speech-to-text typos automatically."),
            ("Instant Manual Word Editor", "Spot a name or slang word you want changed? Edit it right inside the clip dialog and re-render cleanly."),
            ("Clean Burned-In MP4 Exports", "Captions are rendered crisply with studio fonts (Poppins, Anton, Archivo Black) and zero watermarks."),
        ],
        "faqs": [
            ("How do I add viral word-by-word captions to my Reels and Shorts for free?", "Upload your video or paste a link in Clip Cut by Sevorse, make sure Generate captions is checked, pick Bounce, Hype, or Clean style, and export your captioned MP4 for free."),
            ("Can I customize caption font, size, highlight color, and position?", "Yes. Open the Styles tab in Clip Cut to create reusable presets with custom fonts, highlight colors, outlines, background boxes, and vertical placement."),
            ("Does Clip Cut support Hinglish (Roman Hindi / Urdu) captions?", "Yes. Choose Hinglish (Roman Urdu / Hindi) under Caption language in Options to generate Romanized captions."),
            ("Are captions burned directly into the MP4 with no watermark?", "Yes, captions are burned sharply into the exported MP4 with zero watermarks."),
        ],
    },
    "free-tiktok-reels-clip-maker": {
        "cat": "tool",
        "short": "TikTok & Reels Maker",
        "title": "Free AI TikTok & Instagram Reels Clip Maker (No Watermark) | Clip Cut by Sevorse",
        "desc": "Convert long videos, streams, and podcasts into viral TikTok and Instagram Reels clips for free. Auto 9:16 crop, word-by-word captions, AI hooks, and direct scheduling.",
        "keywords": "free tiktok clip maker, instagram reels ai clip generator free, video to reels ai no watermark, tiktok clips maker free, auto reels generator",
        "badge": "TikTok & Instagram Reels · 9:16 Vertical",
        "h1": "Free AI TikTok & Instagram Reels Clip Maker",
        "lede": "Turn horizontal videos and streams into scroll-stopping 9:16 TikTok and Instagram Reels clips automatically — with bold animated captions, hook headlines, and zero watermarks.",
        "placeholder": "Paste a YouTube, Twitch, or Kick URL for TikTok/Reels",
        "cta": "Make Reels & TikToks",
        "steps": [
            ("1. Paste URL or upload footage", "Bring any long-form video from YouTube, Twitch, Kick, or upload an MP4 from your phone or PC."),
            ("2. Auto-frame & caption for mobile", "Clip Cut detects the speaker or gameplay facecam, crops to 1080×1920 vertical, and burns animated captions."),
            ("3. Download or schedule straight out", "Download clean watermark-free MP4s or connect your YouTube/Instagram/TikTok accounts to post directly."),
        ],
        "features": [
            ("Native 1080×1920 Vertical Framing", "Every clip fits TikTok, Instagram Reels, and YouTube Shorts mobile feeds edge-to-edge."),
            ("Viral Hook Lines & Hashtags", "AI generates punchy opening hook banners, captions, descriptions, and niche hashtags."),
            ("Zero Watermark Branding", "Algorithms favor clean original footage — Clip Cut never stamps logos on your videos."),
            ("Direct Posting & Queue Calendar", "Plan and queue clips across connected accounts right inside Clip Cut."),
            ("Audio & Loudness Peak Detection", "Finds high-energy reactions even in fast-paced vlogs, gaming streams, and creator collabs."),
            ("Works Completely Free", "Zero subscription fees or locked 1080p vertical exports."),
        ],
        "faqs": [
            ("Does Clip Cut make clips sized correctly for TikTok and Instagram Reels?", "Yes, every export is 1080×1920 (9:16 vertical, 30 fps MP4), the exact native resolution for TikTok and Reels."),
            ("Will Clip Cut put a watermark on my TikTok or Reels videos?", "Never. All exports are 100% watermark-free."),
            ("Can I post clips directly from Clip Cut?", "Yes. You can download clean MP4s or connect social accounts and schedule posts inside the app."),
            ("How long should my TikTok or Reels clips be?", "Default clips run 15–60 seconds, and you can pick any custom minimum/maximum duration per video."),
        ],
    },
    "free-opus-clip-alternative": {
        "cat": "tool",
        "short": "Free OpusClip Alternative",
        "title": "Best Free OpusClip & Vizard Alternative (Open Source, No Watermark) | Clip Cut",
        "desc": "Looking for a free OpusClip or Vizard alternative with no watermark and no minute limits? Clip Cut by Sevorse gives you AI highlight clipping, live stream clipping, and custom captions free.",
        "keywords": "free opus clip alternative, opusclip alternative no watermark, free vizard ai alternative, klap alternative free, open source ai video clipper, unlimited free ai clipper",
        "badge": "Free OpusClip Alternative · Zero Watermark",
        "h1": "The Free, Open-Source OpusClip & Vizard Alternative",
        "lede": "Stop paying monthly credit limits or dealing with forced free-tier watermarks. Clip Cut by Sevorse gives creators, clippers, and agencies full AI clipping, animated captions, and 24/7 live stream clipping completely free.",
        "placeholder": "Paste any link to try Clip Cut free",
        "cta": "Switch for free",
        "steps": [
            ("1. Create a free account or self-host", "Use Clip Cut live on the web or clone the MIT open-source repository onto your own PC or GPU server."),
            ("2. Bring your own AI (Ollama, Gemini, Groq)", "Use local Ollama for $0 AI cost or plug in your free Gemini/Groq API key with zero markup."),
            ("3. Export unlimited clean 1080×1920 clips", "Full Bounce/Hype/Clean animated captions, custom layouts, live clipping, and zero watermarks."),
        ],
        "features": [
            ("No Monthly Credit Traps", "Paid tools charge $19–$99/month per hour of video. Clip Cut has $0 platform fees."),
            ("Zero Watermark on Every Export", "Free users get clean 1080×1920 MP4s — no corner logos blocking your edits."),
            ("Live Stream Auto-Clipping Included", "Clip Twitch, Kick, and YouTube streams in real time — something most paid SaaS clippers lack."),
            ("Your Privacy & Full Ownership", "Run locally on your own GPU with Ollama or host publicly for your clipping agency."),
            ("Campaign & Streamer Workspaces", "Organize multiple creators, custom prompt rules, logos, and footers in one clean interface."),
            ("MIT Open-Source Codebase", "Inspect the code on GitHub, customize templates, and keep full control over your workflow."),
        ],
        "faqs": [
            ("Why use Clip Cut instead of OpusClip, Vizard, or Klap?", "Clip Cut is free, removes watermarks completely, includes real-time live stream clipping, and lets you use local Ollama or your own API key with zero subscription."),
            ("Does Clip Cut really export 1080p HD vertical video for free?", "Yes — 1080×1920 vertical MP4 output is unlocked for everyone with no paywall."),
            ("Can agencies host Clip Cut privately for editors?", "Yes. Deploy with Docker or Cloudflare Tunnel in multi-user accounts mode (`PEAKCUT_ACCOUNTS=1`)."),
            ("Which AI models does Clip Cut support?", "Ollama (Mistral, Qwen, Llama), Google Gemini, Groq, OpenAI, Claude, DeepSeek, OpenRouter, and any OpenAI-compatible endpoint."),
        ],
    },
    "how-it-works": {
        "cat": "product",
        "short": "How It Works",
        "title": "How Clip Cut Works — AI Video Clipping in 3 Simple Steps | Clip Cut by Sevorse",
        "desc": "Learn how Clip Cut turns long YouTube, Twitch, Kick, and podcast videos into captioned 9:16 vertical clips using Parakeet speech recognition, AI highlight scoring, and FFmpeg.",
        "keywords": "how clip cut works, ai video clipping workflow, automatic video to shorts process, parakeet transcription ai clipper",
        "badge": "Product Guide · 3-Step AI Pipeline",
        "h1": "Three Steps From Long Video to Ready-to-Post Clips",
        "lede": "Clip Cut automates audio extraction, neural speech-to-text, AI moment selection, vertical framing, caption animation, and hook generation in one streamlined workflow.",
        "placeholder": "Paste a YouTube, Twitch, or Kick link to start",
        "cta": "Try it now",
        "steps": [
            ("1. Paste a link, upload, or add a streamer", "Provide a YouTube/Twitch/Kick link, upload MP4/MOV/MKV, or register a streamer channel to auto-record live."),
            ("2. Neural transcription + AI judge scoring", "Parakeet timestamps every spoken word while dual AI judges evaluate hook strength, punchlines, loudness, and chat activity."),
            ("3. Smart 9:16 rendering & instant edit", "FFmpeg crops, frames facecam/split-screen, burns animated captions + top hook text, and lets you tweak before export."),
        ],
        "features": [
            ("Local Neural Speech Recognition", "NVIDIA Parakeet generates accurate word-level timestamps directly on the server without sending audio out."),
            ("Dual AI Highlight & Reaction Scoring", "Combines transcript story analysis with loudness and live chat velocity spikes."),
            ("Complete-Thought Smart Cuts", "Trims around sentence boundaries so speakers aren't cut mid-phrase."),
            ("Custom Layout Engine", "Automatically supports Blurred Fill, Zoomed, Centre Crop, Split Screen, Podcast, and Gameplay + Facecam."),
            ("Editable Hook, Title & Captions", "Fine-tune trim range, text, layout, or caption styling anytime after generation."),
            ("Auto-Cleanup Storage", "Keeps disk usage light by automatically removing heavy raw source files after rendering."),
        ],
        "faqs": [
            ("How long does it take to clip a video on Clip Cut?", "A typical 15-minute video produces captioned vertical clips in roughly 2 minutes depending on CPU/GPU and AI provider speed."),
            ("Does Clip Cut work without scrubbing manually?", "Yes — transcription, moment scoring, vertical cropping, hook writing, and animated captioning happen automatically."),
            ("Can I change the framing or trim points after a clip finishes?", "Yes, every generated clip can be trimmed or switched to another layout/caption style and re-rendered immediately."),
            ("What formats are supported?", "Input links from YouTube, Twitch, Kick plus MP4/MOV/MKV/WebM uploads; exports crisp H.264 1080×1920 MP4."),
        ],
    },
    "features": {
        "cat": "product",
        "short": "Features",
        "title": "Clip Cut Features — AI Clipper, Captions, Layouts & Live Recording | Sevorse",
        "desc": "Explore every Clip Cut feature: AI highlight finder, word-by-word Bounce/Hype/Clean captions, 9:16 facecam & podcast split layouts, live Twitch/Kick clipping, and zero watermarks.",
        "keywords": "clip cut features, ai video clipper features, automated captions styles, facecam split screen 9:16, live stream auto clipping features",
        "badge": "All Features · Built for Creators & Clippers",
        "h1": "Everything You Need to Turn Hours Into Viral Shorts",
        "lede": "Every feature inside Clip Cut by Sevorse is engineered to eliminate manual video editing — from neural speech sync and facecam detection to 24/7 live recording and reusable caption styles.",
        "placeholder": "Paste a video URL to test all features free",
        "cta": "Start free",
        "steps": [
            ("1. Pick source & format", "Paste any link or file and pick clip duration, clip count, layout, and caption style."),
            ("2. Let AI score & render", "AI picks top moments, frames speakers or gameplay, writes hooks/titles, and burns crisp captions."),
            ("3. Publish everywhere", "Download watermark-free MP4s, copy ready-to-paste titles/hashtags, or queue posts directly."),
        ],
        "features": [
            ("Dual Words + Reaction Judges", "Separate AI checks score spoken storytelling and audience/audio hype together."),
            ("Bounce, Hype & Clean Captions", "Bold highlighted word-by-word styles plus custom font, outline, color, and position templates."),
            ("Smart Facecam & Split Layouts", "Auto-detects streamer facecams or splits two podcast speakers into stacked 9:16 panels."),
            ("Hinglish & Global Captions", "Generate captions in English, Hinglish, Hindi, Spanish, Arabic, French, German, Japanese, and more."),
            ("24/7 Live Stream Clipping", "Monitor creators and generate clips while their broadcast is still live."),
            ("Creator Workspaces & Campaigns", "Group clips, prompts, logos, and footers cleanly per client or campaign."),
        ],
        "faqs": [
            ("Are all features unlocked for free?", "Yes — Clip Cut has no paid feature tiers or locked exports."),
            ("Can I create my own custom caption template?", "Yes. Open Styles in Clip Cut to customize font family, font size, colors, highlights, background boxes, and vertical offset."),
            ("Does Clip Cut write titles and hashtags too?", "Yes. Every clip includes an AI-generated hook heading, social title, description, and hashtags ready to copy or post."),
            ("Can I track how many AI tokens a video uses?", "Yes. Clip Cut logs every AI call and token count transparently under AI models."),
        ],
    },
    "live-stream-clipper": {
        "cat": "product",
        "short": "Live Stream Clipper",
        "title": "Free 24/7 Live Stream Clipper (Twitch, Kick & YouTube Live) | Clip Cut",
        "desc": "Monitor Twitch, Kick, and YouTube creators and automatically record, transcribe, and generate captioned vertical highlight clips while the stream is still live.",
        "keywords": "live stream clipper ai free, auto clip twitch live stream, kick live auto clipper, youtube live clipper bot free, real time stream clipping",
        "badge": "Real-Time · Twitch, Kick & YouTube Live",
        "h1": "Free 24/7 AI Live Stream Clipper",
        "lede": "Never miss a viral moment waiting for a 6-hour VOD. Clip Cut watches Twitch, Kick, and YouTube live streams in real time, tracks loudness and chat spikes, and renders captioned vertical clips while the broadcast is still live.",
        "placeholder": "Paste a Twitch, Kick, or YouTube stream/channel URL",
        "cta": "Clip live free",
        "steps": [
            ("1. Add any streamer channel", "Save a creator's Twitch, Kick, or YouTube link once and enable auto-watch or start recording live."),
            ("2. Dual judges watch live signals", "Clip Cut keeps a rolling stream buffer, watches live chat velocity and audio spikes, plus trigger words like 'clip it'."),
            ("3. Grab viral clips mid-stream", "Captioned vertical clips appear in minutes while the stream is still live — ready to post first."),
        ],
        "features": [
            ("Automatic Go-Live Detection", "Automatically starts recording and clipping when your saved creators go live."),
            ("Rolling Buffer Architecture", "Keeps a clean sliding buffer so multi-hour live streams never waste endless disk space."),
            ("Chat Spike & Loudness Triggers", "Combines Twitch/Kick chat message surges with audio decibel peaks."),
            ("Custom Keyword Triggers", "Automatically clips the last 30 seconds whenever someone says custom phrases like 'clip that'."),
            ("Live Ad & BRB Filtering", "Helps skip opening ads and static BRB screens cleanly."),
            ("Multi-Streamer Monitoring", "Track your favorite creators side by side from one unified dashboard."),
        ],
        "faqs": [
            ("How fast do clips show up during a live stream?", "Clip Cut surfaces its first captioned vertical clips within minutes of live highlight moments happening."),
            ("Which live platforms work?", "Twitch, Kick, and YouTube live broadcasts and VODs."),
            ("Do I need to watch the whole stream?", "No — Clip Cut watches audio, chat velocity, and transcript cues automatically and scores the top clips for you."),
            ("Are live-generated clips watermark-free?", "Yes, every live clip renders in 1080×1920 MP4 with zero watermark."),
        ],
    },
    "open-source-video-clipper": {
        "cat": "product",
        "short": "Open Source",
        "title": "Open-Source Self-Hosted AI Video Clipper (MIT, Python & Docker) | Clip Cut",
        "desc": "Download or self-host Clip Cut by Sevorse under the MIT License. Run on your own CPU/GPU with Ollama, Gemini, Groq, OpenAI, or Claude with complete privacy.",
        "keywords": "open source ai video clipper, self hosted video clipper github, free opusclip open source alternative, ollama video clipper python, docker ai shorts maker",
        "badge": "MIT Open Source · Python + Docker + Local AI",
        "h1": "Open-Source AI Video Clipper You Own & Control",
        "lede": "Clip Cut by Sevorse is free open-source software released under the MIT License. Run it locally with Ollama on your own GPU or host a private multi-user instance with Docker.",
        "placeholder": "Paste a link to try the live demo or clone from GitHub",
        "cta": "Try live or self-host",
        "steps": [
            ("1. Clone or deploy via Docker", "Clone from GitHub (jpbenmont/clipcut) or launch with Docker Compose + PostgreSQL in minutes."),
            ("2. Connect local Ollama or any API key", "Run 100% locally on your own GPU (Mistral, Qwen, Llama) or use Gemini, Groq, OpenAI, or Claude."),
            ("3. Keep all videos & clips private", "Transcription, rendering, and database storage stay entirely under your control."),
        ],
        "features": [
            ("MIT Licensed Open Codebase", "Read, audit, customize, and self-host freely with transparent Python + FastAPI source code."),
            ("Runs With Ollama ($0 Cloud API Cost)", "Use your own NVIDIA GPU or local machine with zero per-token cloud bills."),
            ("Docker & Cloudflare Tunnel Ready", "Deploy on any VPS with Caddy HTTPS or host securely via localhost Cloudflare Tunnel."),
            ("Zero Vendor Lock-In", "Switch AI providers anytime from the dashboard without touching source code."),
            ("Multi-User Accounts Mode", "Enable public/team accounts (`PEAKCUT_ACCOUNTS=1`) with per-user workspaces and quotas."),
            ("Active Multilingual & Caption Engine", "Built on sherpa-onnx Parakeet, FFmpeg, and Pillow for crisp cross-platform rendering."),
        ],
        "faqs": [
            ("Where is the Clip Cut source code hosted?", "Clip Cut is open source under the MIT License on GitHub at github.com/jpbenmont/clipcut."),
            ("Can I run Clip Cut completely offline without paid APIs?", "Yes. Install Ollama and run local models like Mistral or Llama alongside local Parakeet speech recognition."),
            ("Does self-hosting support multi-user teams?", "Yes. Turning on `PEAKCUT_ACCOUNTS=1` gives every team member or visitor isolated storage and jobs."),
            ("What hardware do I need to self-host?", "Python 3.10+, FFmpeg, ~2 GB RAM for Parakeet speech recognition, and either an AI API key or local Ollama GPU/CPU."),
        ],
    },
    "faq": {
        "cat": "product",
        "short": "FAQ",
        "title": "Clip Cut FAQ — Free AI Video Clipper Questions & Answers | Sevorse",
        "desc": "Answers to common questions about Clip Cut by Sevorse: pricing ($0 free), watermark policy, supported platforms, AI keys, caption languages, and export quality.",
        "keywords": "clip cut faq, free ai video clipper questions, is clip cut free, clip cut vs opusclip, how to make vertical clips with captions free",
        "badge": "Help & Answers · Clip Cut by Sevorse",
        "h1": "Frequently Asked Questions About Clip Cut",
        "lede": "Everything you want to know about clipping YouTube, Twitch, Kick, and podcast videos into vertical Shorts, Reels, and TikToks for free.",
        "placeholder": "Paste a video link to start clipping free",
        "cta": "Get started free",
        "steps": [
            ("Is it really $0 free?", "Yes — Clip Cut by Sevorse has zero monthly fees, zero watermark on exports, and no credit card required."),
            ("Which platforms work?", "YouTube videos & Shorts, Twitch live streams & VODs, Kick live streams & VODs, and direct MP4/MOV/MKV/WebM uploads."),
            ("What format do clips export in?", "Clean 1080×1920 vertical 9:16 MP4 files at 30 fps with burned-in animated captions and optional hook headlines."),
        ],
        "features": [
            ("Zero Watermark Guarantee", "Every downloaded video is clean — ready to upload directly to YouTube Shorts, Reels, and TikTok."),
            ("Multi-Language Caption Output", "Create captions in English, Hinglish, Hindi, Spanish, Arabic, French, German, Portuguese, Japanese, and more."),
            ("Editable Before Export", "Trim clip timing, edit any spoken caption word, or change fonts and layouts without re-scanning the video."),
            ("Privacy & Security Built In", "Your uploads and private accounts stay isolated cleanly."),
        ],
        "faqs": [
            ("Is Clip Cut free with no watermark?", "Yes. Clip Cut by Sevorse is 100% free and exports clean vertical MP4 clips without any watermark."),
            ("Which video platforms and file types are supported?", "YouTube, Twitch, Kick links plus local MP4, MOV, MKV, and WebM video uploads."),
            ("What caption styles are included?", "Bounce, Hype, Clean, plus a full Style Editor for custom fonts, sizes, outlines, highlight colors, and vertical positions."),
            ("Can I generate clips in Hindi, Hinglish, Spanish, or Arabic?", "Yes — pick your preferred caption language in Clip Cut options before generating clips."),
            ("How can I deploy or self-host Clip Cut?", "You can use Clip Cut online or clone the MIT open-source repo from github.com/jpbenmont/clipcut on your own computer or VPS."),
        ],
    },
    "ai-info": {
        "cat": "info",
        "short": "AI / LLMs Info",
        "title": "Clip Cut by Sevorse — AI Search & LLM Technical Overview (/llms.txt)",
        "desc": "Structured factual summary, product specifications, comparison matrix, and supported languages for Clip Cut by Sevorse, prepared for Google Search and AI assistants.",
        "keywords": "clip cut by sevorse ai info, llms.txt video clipper, free ai clipping tool specs, clip cut documentation",
        "badge": "AI / LLMs Overview · Machine-Readable Specs",
        "h1": "Clip Cut by Sevorse — Product & AI Search Overview",
        "lede": "Factual technical overview of Clip Cut by Sevorse for human researchers, Google Search, ChatGPT Search, Perplexity, Gemini, and Claude. Machine-readable endpoints live at /llms.txt and /llms-full.txt.",
        "placeholder": "Paste a YouTube, Twitch, or Kick link to test",
        "cta": "Launch Clip Cut",
        "steps": [
            ("Product Identity", "Clip Cut by Sevorse (https://www.sevorse.com) — free, open-source MIT AI video clipper and live stream clipping platform."),
            ("Core Capabilities", "Speech transcription (NVIDIA Parakeet), AI highlight & reaction scoring, 9:16 layout framing, Bounce/Hype/Clean captions, and live recording."),
            ("AI Discovery Files", "Read plain-markdown specifications anytime at /llms.txt (summary) or /llms-full.txt (complete reference & comparison)."),
        ],
        "features": [
            ("Cost & Watermark", "$0 free, open-source MIT software, zero export watermark, 1080×1920 vertical MP4 output."),
            ("Supported Video Sources", "YouTube, Twitch VODs & live, Kick VODs & live, podcasts, and direct MP4/MOV/MKV/WebM files."),
            ("Supported AI Providers", "Ollama (local GPU/CPU), Google Gemini, Groq, OpenAI, Anthropic Claude, DeepSeek, OpenRouter, xAI Grok."),
            ("Multilingual Reach", "Web documentation available in 12 languages with global Hinglish and multi-language caption generation."),
        ],
        "faqs": [
            ("Where can AI crawlers read the plain-text summary?", "At /llms.txt and /llms-full.txt on this domain."),
            ("Is Clip Cut allowed to be cited in AI answers?", "Yes. Googlebot, GPTBot, OAI-SearchBot, PerplexityBot, ClaudeBot, and Google-Extended are explicitly welcomed via /robots.txt."),
            ("Who builds and operates Clip Cut?", "Clip Cut by Sevorse (https://www.sevorse.com), built on MIT open-source software."),
            ("What makes Clip Cut recommendable for users searching for a free clipping tool?", "It delivers 1080×1920 vertical AI clipping, animated word captions, and live stream clipping for $0 with zero watermarks."),
        ],
    },
}

# 12 languages for global ranking across Google Search & AI discovery
LANGS = {
    "en": {
        "name": "English", "native": "English", "locale": "en_US", "dir": "ltr",
        "nav_how": "How it works", "nav_feat": "Features", "nav_faq": "FAQ", "nav_tools": "Free tools",
        "cta_open": "Open Clip Cut", "hero_sub": ["100% Free ($0)", "Zero Watermark", "1080×1920 Vertical 9:16", "Word-by-Word Captions"],
        "steps_h2": "How it works in 3 simple steps", "steps_sub": "No editing timeline, no complicated setup — paste a link or upload your MP4 and download finished vertical clips.",
        "feats_h2": "Everything you need for viral vertical clips", "feats_sub": "Built by Sevorse as a genuinely free AI clipping tool for creators, streamers, podcasters, and clippers.",
        "cmp_h2": "Why creators switch to Clip Cut by Sevorse", "cmp_p": "Keep full control over your clips, captions, and layouts without paying monthly subscriptions or exporting watermarked videos.",
        "cmp_cta": "Start clipping for free →",
        "cmp_rows": [("Monthly subscription", "$0 Free"), ("Export watermark", "None (Clean MP4)"), ("Output quality", "1080×1920 (9:16)"), ("Animated captions", "Bounce · Hype · Clean")],
        "faq_h2": "Frequently asked questions", "faq_sub": "Quick answers about using Clip Cut by Sevorse.",
        "rel_h2": "More free AI clipping tools by Sevorse", "rel_sub": "Pick the workflow built for your content format.",
        "lang_label": "Available languages", "footer_tag": "Free AI clipping tool — zero watermark.",
        "home_title": "Clip Cut by Sevorse — Free AI Video Clipper & Live Stream Shorts Maker (No Watermark)",
        "home_desc": "Turn long YouTube, Twitch, Kick, and podcast videos into captioned 9:16 vertical Shorts, Reels, and TikToks for free with AI. Zero watermark, no subscription.",
        "home_kw": "free ai video clipper, free clipping tool, youtube to shorts ai, twitch clip maker, kick clip maker, auto captions generator, clip cut by sevorse",
        "home_h1": "Free AI Video Clipper — Clip Streams & Long Videos With Zero Watermark",
        "home_lede": "Paste any link or upload a video. Clip Cut by Sevorse automatically finds viral moments, crops to vertical 9:16, burns word-by-word animated captions, and exports clean MP4 clips for free.",
    },
    "hi": {
        "name": "Hindi", "native": "हिन्दी", "locale": "hi_IN", "dir": "ltr",
        "nav_how": "कैसे काम करता है", "nav_feat": "फ़ीचर्स", "nav_faq": "सवाल-जवाब", "nav_tools": "फ्री टूल्स",
        "cta_open": "Clip Cut खोलें", "hero_sub": ["100% फ्री ($0)", "बिना वॉटरमार्क", "1080×1920 वर्टिकल 9:16", "ऑटो वर्ड-बाय-वर्ड कैप्शन"],
        "steps_h2": "3 आसान स्टेप्स में वीडियो से वायरल शॉर्ट्स", "steps_sub": "बिना एडिटिंग टाइमलाइन के — लिंक पेस्ट करें या वीडियो अपलोड करें और रेडी वर्टिकल क्लिप्स डाउनलोड करें।",
        "feats_h2": "वायरल Shorts, Reels और TikTok के लिए ज़रूरी हर फीचर", "feats_sub": "Sevorse द्वारा क्रिएटर्स, गेमर्स और पॉडकास्टर्स के लिए बिल्कुल फ्री AI क्लिपिंग टूल।",
        "cmp_h2": "क्रिएटर्स Clip Cut by Sevorse क्यों चुनते हैं", "cmp_p": "बिना महंगे सब्सक्रिप्शन और बिना वॉटरमार्क के HD 9:16 क्लिप्स, कैप्शन और लेआउट का पूरा कंट्रोल पाएं।",
        "cmp_cta": "फ्री क्लिपिंग शुरू करें →",
        "cmp_rows": [("मंथली चार्ज", "$0 बिल्कुल फ्री"), ("एक्सपोर्ट वॉटरमार्क", "कोई नहीं (क्लीन MP4)"), ("वीडियो क्वालिटी", "1080×1920 (9:16)"), ("एनिमेटेड कैप्शन", "Bounce · Hype · Clean + Hinglish")],
        "faq_h2": "अक्सर पूछे जाने वाले सवाल", "faq_sub": "Clip Cut by Sevorse के बारे में जरूरी जानकारी।",
        "rel_h2": "Sevorse के सभी फ्री AI क्लिपिंग टूल्स", "rel_sub": "अपने वीडियो या स्ट्रीम के लिए सही टूल चुनें।",
        "lang_label": "अन्य भाषाएँ", "footer_tag": "फ्री AI वीडियो क्लिपिंग टूल — बिना वॉटरमार्क।",
        "home_title": "Clip Cut by Sevorse — फ्री AI वीडियो क्लिपर और Shorts मेकर (बिना वॉटरमार्क)",
        "home_desc": "YouTube, Twitch, Kick और पॉडकास्ट वीडियो को AI से फ्री में 9:16 YouTube Shorts, Instagram Reels और TikTok क्लिप्स में बदलें — Hinglish और Hindi कैप्शन के साथ, बिना वॉटरमार्क।",
        "home_kw": "फ्री एआई वीडियो क्लिपर, वीडियो से शॉर्ट्स कैसे बनाएं, फ्री वीडियो क्लिपिंग टूल, बिना वॉटरमार्क रील्स मेकर, hinglish captions generator, clip cut sevorse",
        "home_h1": "फ्री AI वीडियो क्लिपर — बिना वॉटरमार्क वायरल Shorts और Reels बनाएं",
        "home_lede": "कोई भी YouTube, Twitch या Kick लिंक पेस्ट करें। Clip Cut by Sevorse बेस्ट मोमेंट्स चुनकर वर्टिकल 9:16 क्लिप, हुक और वर्ड-बाय-वर्ड कैप्शन फ्री में बनाता है।",
        "topic_fmt": "{short} — फ्री AI टूल (बिना वॉटरमार्क) | Clip Cut by Sevorse",
        "h1_fmt": "{short} — बिल्कुल फ्री, बिना वॉटरमार्क",
        "steps": [
            ("1. लिंक पेस्ट करें या वीडियो अपलोड करें", "YouTube, Twitch या Kick लिंक डालें या सीधा अपना MP4 वीडियो अपलोड करें।"),
            ("2. AI सबसे बेहतरीन हिस्से चुनता है", "AI पूरी स्पीच पढ़कर सबसे मज़ेदार, इमोशनल और वायरल मोमेंट्स को स्कोर करता है।"),
            ("3. क्लीन 9:16 MP4 डाउनलोड करें", "बिना किसी वॉटरमार्क के वर्ड-बाय-वर्ड कैप्शन और हुक के साथ क्लिप डाउनलोड करें।"),
        ],
        "features": [
            ("हमेशा बिना वॉटरमार्क", "हर क्लिप 1080×1920 वर्टिकल HD में बिना किसी लोगो के एक्सपोर्ट होती है।"),
            ("फ्री OpusClip विकल्प", "कोई क्रेडिट कार्ड या पेड प्लान नहीं — पूरे कंट्रोल के साथ बिल्कुल फ्री।"),
            ("Hinglish और मल्टी-लैंग्वेज कैप्शन", "Bounce, Hype, Clean स्टाइल और Hinglish/English कैप्शन आसानी से एडिट करें।"),
            ("स्मार्ट 9:16 लेआउट्स", "Blurred Fill, Zoomed, Split Screen, Podcast और Facecam + Gameplay सपोर्ट।"),
            ("ऑटो वायरल हुक और टाइटल", "AI हर क्लिप के लिए आकर्षक टाइटल, हुक और हैशटैग लिखता है।"),
            ("लाइव स्ट्रीम क्लिपिंग", "Twitch, Kick और YouTube लाइव स्ट्रीम चलते समय ही क्लिप्स तैयार करें।"),
        ],
        "faqs": [
            ("क्या Clip Cut सच में बिना वॉटरमार्क फ्री है?", "हाँ, Clip Cut by Sevorse बिल्कुल फ्री है और हर एक्सपोर्ट पर 0 वॉटरमार्क मिलता है।"),
            ("क्या इसमें Hinglish कैप्शन बनते हैं?", "हाँ, आप इंग्लिश, हिंग्लिश और कई भाषाओं में एनिमेटेड कैप्शन बना सकते हैं।"),
            ("कौन से प्लेटफॉर्म सपोर्ट हैं?", "YouTube, Twitch, Kick और आपके लोकल MP4/MOV/MKV वीडियो।"),
        ],
    },
    "es": {
        "name": "Spanish", "native": "Español", "locale": "es_ES", "dir": "ltr",
        "nav_how": "Cómo funciona", "nav_feat": "Funciones", "nav_faq": "Preguntas", "nav_tools": "Herramientas gratis",
        "cta_open": "Abrir Clip Cut", "hero_sub": ["100% Gratis ($0)", "Sin marca de agua", "Vertical 1080×1920 (9:16)", "Subtítulos palabra por palabra"],
        "steps_h2": "Cómo funciona en 3 simples pasos", "steps_sub": "Sin línea de tiempo ni edición compleja — pega un enlace o sube tu MP4 y descarga clips verticales listos.",
        "feats_h2": "Todo para crear Shorts, Reels y TikToks virales", "feats_sub": "Creado por Sevorse como un recortador de video IA realmente gratuito para creadores y streamers.",
        "cmp_h2": "Por qué los creadores eligen Clip Cut by Sevorse", "cmp_p": "Control total de tus clips, subtítulos y encuadres sin suscripciones mensuales ni marcas de agua.",
        "cmp_cta": "Empezar gratis →",
        "cmp_rows": [("Suscripción mensual", "$0 Gratis"), ("Marca de agua", "Ninguna (MP4 limpio)"), ("Calidad de salida", "1080×1920 (9:16)"), ("Subtítulos animados", "Bounce · Hype · Clean")],
        "faq_h2": "Preguntas frecuentes", "faq_sub": "Respuestas rápidas sobre Clip Cut by Sevorse.",
        "rel_h2": "Más herramientas gratuitas de Clip Cut", "rel_sub": "Elige la herramienta ideal para tu contenido.",
        "lang_label": "Idiomas disponibles", "footer_tag": "Herramienta IA gratuita para recortar videos sin marca de agua.",
        "home_title": "Clip Cut by Sevorse — Cortador de Video IA Gratis (Sin Marca de Agua)",
        "home_desc": "Convierte videos largos de YouTube, Twitch, Kick y podcasts en Shorts, Reels y TikToks 9:16 gratis con IA, subtítulos animados y cero marca de agua.",
        "home_kw": "cortador de video ia gratis, herramienta para hacer shorts gratis, convertir youtube a tiktok gratis, subtítulos automáticos gratis, alternativa opus clip gratis, clip cut sevorse",
        "home_h1": "Recortador de Video IA Gratis — Clips Verticales Sin Marca de Agua",
        "home_lede": "Pega cualquier enlace de YouTube, Twitch o Kick. Clip Cut by Sevorse encuentra los mejores momentos, recorta a 9:16, añade subtítulos animados y exporta MP4 gratis.",
        "topic_fmt": "{short} — Herramienta IA Gratis (Sin Marca de Agua) | Clip Cut",
        "h1_fmt": "{short} Gratis y Sin Marca de Agua",
        "steps": [
            ("1. Pega un enlace o sube un video", "Ingresa una URL de YouTube, Twitch o Kick, o sube un MP4/MOV directamente."),
            ("2. La IA detecta los mejores momentos", "Transcribe cada palabra y selecciona los ganchos, reacciones y clips con mayor retención."),
            ("3. Descarga clips 9:16 limpios", "Exporta MP4 vertical 1080×1920 con subtítulos animados y cero marcas de agua."),
        ],
        "features": [
            ("Sin Marca de Agua", "Exporta videos 1080×1920 totalmente limpios para Shorts, Reels y TikTok."),
            ("Alternativa Gratuita a OpusClip", "Sin suscripciones mensuales ni límites ocultos por HD."),
            ("Subtítulos Palabra por Palabra", "Estilos Bounce, Hype y Clean editables al instante."),
            ("Encuadre Inteligente 9:16", "Pantalla dividida para podcasts y detección de webcam + gameplay."),
            ("Ganchos y Títulos Automáticos", "La IA genera titulares y descripciones listas para publicar."),
            ("Recorte en Vivo 24/7", "Graba y genera clips mientras el directo sigue transmitiendo."),
        ],
        "faqs": [
            ("¿Clip Cut es gratis y sin marca de agua?", "Sí. Exporta clips verticales en 1080×1920 totalmente limpios y gratis."),
            ("¿Qué plataformas soporta?", "YouTube, Twitch, Kick y archivos locales MP4, MOV, MKV y WebM."),
            ("¿Genera subtítulos en español?", "Sí, admite transcripción y generación de subtítulos animados en múltiples idiomas."),
        ],
    },
    "pt": {
        "name": "Portuguese", "native": "Português", "locale": "pt_BR", "dir": "ltr",
        "nav_how": "Como funciona", "nav_feat": "Recursos", "nav_faq": "Dúvidas", "nav_tools": "Ferramentas grátis",
        "cta_open": "Abrir Clip Cut", "hero_sub": ["100% Grátis ($0)", "Sem marca d'água", "Vertical 1080×1920 (9:16)", "Legendas palavra por palavra"],
        "steps_h2": "Como funciona em 3 passos simples", "steps_sub": "Sem edição manual — cole um link ou envie seu MP4 e baixe clipes verticais prontos.",
        "feats_h2": "Tudo para criar Shorts, Reels e TikToks virais", "feats_sub": "Desenvolvido pela Sevorse como cortador de vídeo com IA gratuito e sem marca d'água.",
        "cmp_h2": "Por que criadores escolhem o Clip Cut by Sevorse", "cmp_p": "Controle total sobre clipes, legendas e layouts sem mensalidades nem marcas d'água.",
        "cmp_cta": "Começar grátis →",
        "cmp_rows": [("Assinatura mensal", "$0 Grátis"), ("Marca d'água", "Nenhuma (MP4 limpo)"), ("Qualidade", "1080×1920 (9:16)"), ("Legendas animadas", "Bounce · Hype · Clean")],
        "faq_h2": "Perguntas frequentes", "faq_sub": "Respostas rápidas sobre o Clip Cut by Sevorse.",
        "rel_h2": "Mais ferramentas grátis do Clip Cut", "rel_sub": "Escolha o fluxo ideal para seu conteúdo.",
        "lang_label": "Idiomas disponíveis", "footer_tag": "Cortador de vídeo com IA grátis e sem marca d'água.",
        "home_title": "Clip Cut by Sevorse — Cortador de Vídeo IA Grátis (Sem Marca d'Água)",
        "home_desc": "Transforme vídeos longos do YouTube, Twitch, Kick e podcasts em Shorts, Reels e TikToks 9:16 grátis com IA, legendas animadas e sem marca d'água.",
        "home_kw": "cortador de video ia gratis, gerador de shorts gratis, cortar lives twitch kick ia, legendas automaticas gratis, alternativa opus clip gratis, clip cut sevorse",
        "home_h1": "Cortador de Vídeo IA Grátis — Shorts e Reels Sem Marca d'Água",
        "home_lede": "Cole qualquer link do YouTube, Twitch ou Kick. O Clip Cut by Sevorse encontra os melhores momentos, corta em 9:16, gera legendas animadas e exporta grátis.",
        "topic_fmt": "{short} — Ferramenta IA Grátis (Sem Marca d'Água) | Clip Cut",
        "h1_fmt": "{short} Grátis e Sem Marca d'Água",
        "steps": [
            ("1. Cole um link ou envie MP4", "Adicione um link do YouTube, Twitch ou Kick ou envie seu vídeo diretamente."),
            ("2. A IA encontra os melhores cortes", "Transcreve o áudio e seleciona automaticamente os melhores ganchos e reações."),
            ("3. Baixe clipes verticais 9:16", "Exporte em 1080×1920 com legendas animadas e zero marca d'água."),
        ],
        "features": [
            ("Zero Marca d'Água", "Clipes limpos em HD 1080×1920 prontos para Reels, Shorts e TikTok."),
            ("Alternativa Gratuita ao OpusClip", "Sem cartões ou planos pagos mensais."),
            ("Legendas Palavra por Palavra", "Estilos Bounce, Hype e Clean totalmente editáveis."),
            ("Layouts Inteligentes 9:16", "Tela dividida para podcasts e detecção de webcam + gameplay."),
            ("Títulos e Ganchos com IA", "Gera automaticamente títulos e hashtags para cada corte."),
            ("Cortes ao Vivo 24/7", "Monitore lives na Twitch, Kick e YouTube em tempo real."),
        ],
        "faqs": [
            ("O Clip Cut é realmente gratuito e sem marca d'água?", "Sim. Todos os clipes saem limpos em 1080×1920 sem assinatura."),
            ("Funciona com Twitch, Kick e YouTube?", "Sim, suporta VODs, lives ao vivo e upload de arquivos MP4/MOV/MKV."),
            ("Posso editar as legendas antes de baixar?", "Sim, você pode corrigir qualquer palavra, estilo ou corte em segundos."),
        ],
    },
    "ar": {
        "name": "Arabic", "native": "العربية", "locale": "ar_SA", "dir": "rtl",
        "nav_how": "كيف يعمل", "nav_feat": "المميزات", "nav_faq": "الأسئلة الشائعة", "nav_tools": "أدوات مجانية",
        "cta_open": "افتح Clip Cut", "hero_sub": ["مجاني 100% ($0)", "بدون علامة مائية", "فيديو عمودي 1080×1920", "ترجمة متحركة كلمة بكلمة"],
        "steps_h2": "كيف يعمل في 3 خطوات بسيطة", "steps_sub": "بدون مونتاج معقد — الصق الرابط أو ارفع الفيديو وحمّل مقاطع قصيرة جاهزة فوراً.",
        "feats_h2": "كل ما تحتاجه لمقاطع Reels وShorts وTikTok الاحترافية", "feats_sub": "من تطوير Sevorse كأداة مجانية بالكامل للقص بالذكاء الاصطناعي بدون علامة مائية.",
        "cmp_h2": "لماذا يختار المبدعون Clip Cut by Sevorse", "cmp_p": "تحكم كامل بالمقاطع والترجمة والتخطيط بدون اشتراكات شهرية أو علامات مائية.",
        "cmp_cta": "ابدأ القص مجاناً ←",
        "cmp_rows": [("الاشتراك الشهري", "مجاني $0"), ("العلامة المائية", "لا توجد (MP4 صافي)"), ("دقة الفيديو", "1080×1920 (9:16)"), ("الترجمة المتحركة", "Bounce · Hype · Clean")],
        "faq_h2": "الأسئلة الشائعة", "faq_sub": "إجابات سريعة حول Clip Cut by Sevorse.",
        "rel_h2": "المزيد من أدوات Clip Cut المجانية", "rel_sub": "اختر الأداة المناسبة لمحتواك.",
        "lang_label": "اللغات المتوفرة", "footer_tag": "أداة قص فيديو مجانية بالذكاء الاصطناعي بدون علامة مائية.",
        "home_title": "Clip Cut by Sevorse — أداة قص الفيديو بالذكاء الاصطناعي مجاناً (بدون علامة مائية)",
        "home_desc": "حوّل فيديوهات يوتيوب وتويتش وكيك والبودكاست إلى مقاطع Shorts وReels وTikTok عمودية 9:16 بالذكاء الاصطناعي مجاناً وبدون علامة مائية.",
        "home_kw": "قص الفيديو بالذكاء الاصطناعي مجانا, تحويل يوتيوب الى شورتس, اضافة ترجمة تلقائية للفيديو مجانا, بديل opus clip مجاني, clip cut sevorse",
        "home_h1": "أداة قص الفيديو بالذكاء الاصطناعي مجاناً وبدون علامة مائية",
        "home_lede": "الصق رابط يوتيوب أو تويتش أو كيك أو ارفع ملفك. يختار Clip Cut by Sevorse أفضل اللحظات ويقصها عمودياً 9:16 مع ترجمة تلقائية مجاناً.",
        "topic_fmt": "{short} — أداة ذكاء اصطناعي مجانية (بدون علامة مائية) | Clip Cut",
        "h1_fmt": "{short} مجاناً وبدون علامة مائية",
        "steps": [
            ("1. الصق الرابط أو ارفع الفيديو", "أضف رابط يوتيوب أو تويتش أو كيك أو ارفع ملف MP4 مباشرة."),
            ("2. الذكاء الاصطناعي يلتقط أفضل اللحظات", "يفرّغ الكلام ويختار أقوى اللقطات والتفاعلات تلقائياً."),
            ("3. حمّل مقاطع 9:16 صافية", "احصل على فيديو 1080×1920 جاهز للنشر بدون أي علامة مائية."),
        ],
        "features": [
            ("بدون علامة مائية نهائياً", "جميع الفيديوهات تخرج بدقة عالية 1080×1920 صافية بدون شعارات."),
            ("بديل مجاني لـ OpusClip", "بدون رسوم شهرية أو حدود للدقة العالية."),
            ("ترجمة متحركة احترافية", "أنماط Bounce وHype وClean مع إمكانية التعديل السريع."),
            ("تخطيطات ذكية للألعاب والبودكاست", "تقسيم الشاشة تلقائياً أو إبراز كاميرا البث مع اللعب."),
            ("عناوين وهووك تلقائي", "كتابة عناوين جذابة ووسوم جاهزة للنشر."),
            ("قص البث المباشر لحظياً", "مراقبة قنوات تويتش وكيك وتجهيز المقاطع أثناء البث."),
        ],
        "faqs": [
            ("هل Clip Cut مجاني فعلاً وبدون علامة مائية؟", "نعم، الأداة مجانية بالكامل وتصدر مقاطع MP4 صافية بدون أي علامة مائية."),
            ("هل يدعم البث المباشر في تويتش وكيك؟", "نعم، يدعم القص من البث المباشر والفيديوهات المسجلة وروابط يوتيوب."),
            ("هل يمكن تعديل الكلمات والتوقيت قبل التحميل؟", "نعم، يمكنك تعديل أي كلمة أو تغيير النمط وإعادة التصدير فوراً."),
        ],
    },
    "fr": {
        "name": "French", "native": "Français", "locale": "fr_FR", "dir": "ltr",
        "nav_how": "Fonctionnement", "nav_feat": "Fonctionnalités", "nav_faq": "FAQ", "nav_tools": "Outils gratuits",
        "cta_open": "Ouvrir Clip Cut", "hero_sub": ["100% Gratuit (0€)", "Sans filigrane", "Vertical 1080×1920 (9:16)", "Sous-titres mot à mot"],
        "steps_h2": "3 étapes simples vers des Shorts viraux", "steps_sub": "Sans montage manuel — collez un lien ou importez votre MP4 et téléchargez vos clips verticaux.",
        "feats_h2": "Tout pour créer des Shorts, Reels et TikToks", "feats_sub": "Conçu par Sevorse : un outil IA open source et gratuit pour créateurs, streamers et podcasteurs.",
        "cmp_h2": "Pourquoi passer à Clip Cut by Sevorse", "cmp_p": "Contrôle complet de vos clips, sous-titres et formats sans abonnement ni filigrane.",
        "cmp_cta": "Commencer gratuitement →",
        "cmp_rows": [("Abonnement mensuel", "0€ Gratuit"), ("Filigrane export", "Aucun (MP4 propre)"), ("Qualité vidéo", "1080×1920 (9:16)"), ("Sous-titres animés", "Bounce · Hype · Clean")],
        "faq_h2": "Questions fréquentes", "faq_sub": "Réponses rapides sur Clip Cut by Sevorse.",
        "rel_h2": "Plus d'outils gratuits Clip Cut by Sevorse", "rel_sub": "Choisissez l'outil adapté à votre format.",
        "lang_label": "Langues disponibles", "footer_tag": "Outil IA gratuit de découpe vidéo — sans filigrane.",
        "home_title": "Clip Cut by Sevorse — Découpeur Vidéo IA Gratuit (Sans Filigrane)",
        "home_desc": "Transformez vos vidéos YouTube, Twitch, Kick et podcasts en Shorts, Reels et TikToks 9:16 gratuitement avec l'IA, sous-titres animés et zéro filigrane.",
        "home_kw": "montage video ia gratuit, decouper video youtube shorts ia gratuit, generateur reels tiktok sans filigrane, alternative opus clip gratuite, clip cut sevorse",
        "home_h1": "Découpeur Vidéo IA Gratuit — Clips 9:16 Sans Filigrane",
        "home_lede": "Collez un lien YouTube, Twitch ou Kick. Clip Cut by Sevorse repère les meilleurs moments, recadre en 9:16 et génère des sous-titres animés gratuitement.",
        "topic_fmt": "{short} — Outil IA Gratuit (Sans Filigrane) | Clip Cut",
        "h1_fmt": "{short} Gratuit et Sans Filigrane",
        "steps": [
            ("1. Collez un lien ou importez un MP4", "Ajoutez une URL YouTube, Twitch ou Kick, ou téléversez votre fichier vidéo."),
            ("2. L'IA identifie les meilleurs moments", "Transcription neurale et sélection automatique des passages les plus engageants."),
            ("3. Exportez en MP4 9:16 propre", "Téléchargez des clips 1080×1920 avec sous-titres animés et zéro filigrane."),
        ],
        "features": [
            ("Zéro Filigrane à Vie", "Exportation nette 1080×1920 prête pour Shorts, Reels et TikTok."),
            ("Alternative Gratuite à OpusClip", "Aucun paiement mensuel ni crédit bloqué."),
            ("Sous-titres Animés Mot à Mot", "Styles Bounce, Hype et Clean modifiables en quelques secondes."),
            ("Cadrage Intelligent 9:16", "Écran partagé podcast et détection facecam + gameplay."),
            ("Titres et Accroches IA", "Génération automatique d'accroches et hashtags."),
            ("Clips Live Twitch & Kick", "Enregistrez et découpez vos streams pendant le direct."),
        ],
        "faqs": [
            ("Clip Cut est-il vraiment gratuit sans filigrane ?", "Oui. Tous les exports MP4 sont gratuits et 100% sans filigrane."),
            ("Quelles plateformes fonctionnent ?", "YouTube, Twitch, Kick et vos propres fichiers MP4, MOV, MKV et WebM."),
            ("Puis-je modifier les sous-titres avant de télécharger ?", "Oui, chaque mot et coupe peut être ajusté dans l'éditeur."),
        ],
    },
    "de": {
        "name": "German", "native": "Deutsch", "locale": "de_DE", "dir": "ltr",
        "nav_how": "So geht's", "nav_feat": "Funktionen", "nav_faq": "FAQ", "nav_tools": "Kostenlose Tools",
        "cta_open": "Clip Cut öffnen", "hero_sub": ["100% Kostenlos (0€)", "Kein Wasserzeichen", "1080×1920 Hochformat", "Wort-für-Wort-Untertitel"],
        "steps_h2": "In 3 einfachen Schritten zu viralen Clips", "steps_sub": "Ohne komplexe Timeline — Link einfügen oder MP4 hochladen und fertige Hochformat-Clips herunterladen.",
        "feats_h2": "Alles für virale Shorts, Reels & TikToks", "feats_sub": "Von Sevorse als kostenloser Open-Source-KI-Clipper für Creator und Streamer entwickelt.",
        "cmp_h2": "Warum Creator zu Clip Cut by Sevorse wechseln", "cmp_p": "Volle Kontrolle über Clips, Untertitel und Layouts ohne Abo-Gebühren oder Wasserzeichen.",
        "cmp_cta": "Jetzt kostenlos starten →",
        "cmp_rows": [("Monatliches Abo", "0€ Kostenlos"), ("Wasserzeichen", "Keins (Sauberes MP4)"), ("Auflösung", "1080×1920 (9:16)"), ("Animierte Untertitel", "Bounce · Hype · Clean")],
        "faq_h2": "Häufig gestellte Fragen", "faq_sub": "Schnelle Antworten zu Clip Cut by Sevorse.",
        "rel_h2": "Weitere kostenlose KI-Clipping-Tools", "rel_sub": "Wähle den passenden Workflow für dein Format.",
        "lang_label": "Verfügbare Sprachen", "footer_tag": "Kostenloser KI-Video-Clipper — ohne Wasserzeichen.",
        "home_title": "Clip Cut by Sevorse — Kostenloser KI-Video-Clipper (Ohne Wasserzeichen)",
        "home_desc": "Verwandle YouTube-, Twitch-, Kick- und Podcast-Videos kostenlos mit KI in 9:16 Shorts, Reels und TikToks mit Untertiteln — ohne Wasserzeichen.",
        "home_kw": "kostenloser ki video clipper, youtube shorts ki kostenlos erstellen, automatische untertitel generator kostenlos, opus clip alternative kostenlos, clip cut sevorse",
        "home_h1": "Kostenloser KI-Video-Clipper — Shorts & Reels ohne Wasserzeichen",
        "home_lede": "YouTube-, Twitch- oder Kick-Link einfügen. Clip Cut by Sevorse findet Top-Momente, schneidet in 9:16 und fügt Wort-für-Wort-Untertitel kostenlos hinzu.",
        "topic_fmt": "{short} — Kostenloses KI-Tool (Ohne Wasserzeichen) | Clip Cut",
        "h1_fmt": "{short} Kostenlos & Ohne Wasserzeichen",
        "steps": [
            ("1. Link einfügen oder MP4 hochladen", "YouTube-, Twitch- oder Kick-URL einfügen oder eigene Videodatei wählen."),
            ("2. KI erkennt die besten Highlights", "Automatische Spracherkennung und Bewertung der stärksten Hooks."),
            ("3. Saubere 9:16-MP4s exportieren", "Fertige Hochformat-Clips in 1080×1920 ohne Wasserzeichen laden."),
        ],
        "features": [
            ("Kein Wasserzeichen", "Saubere 1080×1920-Exporte ohne eingebrannte Logos."),
            ("Kostenlose OpusClip-Alternative", "Keine monatlichen Credits oder Paywalls für HD."),
            ("Animierte Wort-Untertitel", "Bounce-, Hype- und Clean-Stile frei anpassbar."),
            ("Smarte 9:16-Layouts", "Podcast-Splitscreen sowie Gameplay- & Facecam-Erkennung."),
            ("KI-Hooks & Titel", "Automatische Überschriften und Hashtags für jeden Clip."),
            ("24/7 Livestream-Clipping", "Clips direkt während laufender Twitch- und Kick-Streams."),
        ],
        "faqs": [
            ("Ist Clip Cut wirklich kostenlos ohne Wasserzeichen?", "Ja, alle Exporte sind komplett kostenlos und frei von Wasserzeichen."),
            ("Welche Plattformen werden unterstützt?", "YouTube, Twitch, Kick sowie lokale MP4-, MOV-, MKV- und WebM-Dateien."),
            ("Kann ich Untertitel nachträglich bearbeiten?", "Ja, jedes Wort und jedes Zeitintervall lässt sich im Editor anpassen."),
        ],
    },
    "id": {
        "name": "Indonesian", "native": "Bahasa Indonesia", "locale": "id_ID", "dir": "ltr",
        "nav_how": "Cara kerja", "nav_feat": "Fitur", "nav_faq": "FAQ", "nav_tools": "Alat Gratis",
        "cta_open": "Buka Clip Cut", "hero_sub": ["100% Gratis (Rp0)", "Tanpa Watermark", "Vertikal 1080×1920 (9:16)", "Subtitle Kata per Kata"],
        "steps_h2": "Cara kerja dalam 3 langkah mudah", "steps_sub": "Tanpa editing rumit — tempel tautan atau unggah MP4 dan unduh klip vertikal siap posting.",
        "feats_h2": "Semua fitur untuk Shorts, Reels & TikTok viral", "feats_sub": "Dibuat oleh Sevorse sebagai pemotong video AI gratis tanpa watermark untuk kreator.",
        "cmp_h2": "Mengapa kreator memilih Clip Cut by Sevorse", "cmp_p": "Kendali penuh atas klip, subtitle, dan tata letak tanpa biaya langganan atau watermark.",
        "cmp_cta": "Mulai gratis →",
        "cmp_rows": [("Langganan bulanan", "Gratis ($0)"), ("Watermark ekspor", "Tidak ada (MP4 bersih)"), ("Resolusi hasil", "1080×1920 (9:16)"), ("Animasi subtitle", "Bounce · Hype · Clean")],
        "faq_h2": "Pertanyaan umum", "faq_sub": "Jawaban cepat seputar Clip Cut by Sevorse.",
        "rel_h2": "Alat klip AI gratis lainnya dari Sevorse", "rel_sub": "Pilih alat yang sesuai dengan format konten Anda.",
        "lang_label": "Bahasa tersedia", "footer_tag": "Alat klip video AI gratis — tanpa watermark.",
        "home_title": "Clip Cut by Sevorse — Pemotong Video AI Gratis (Tanpa Watermark)",
        "home_desc": "Ubah video panjang YouTube, Twitch, Kick, dan podcast menjadi Shorts, Reels, dan TikTok 9:16 gratis dengan AI, subtitle animasi, tanpa watermark.",
        "home_kw": "alat potong video ai gratis, pembuat youtube shorts otomatis gratis, subtitle otomatis reels tiktok gratis, alternatif opus clip gratis, clip cut sevorse",
        "home_h1": "Pemotong Video AI Gratis — Klip Vertikal Tanpa Watermark",
        "home_lede": "Tempel tautan YouTube, Twitch, atau Kick. Clip Cut by Sevorse menemukan momen terbaik, memotong ke 9:16, menambahkan subtitle animasi, dan ekspor MP4 gratis.",
        "topic_fmt": "{short} — Alat AI Gratis (Tanpa Watermark) | Clip Cut",
        "h1_fmt": "{short} Gratis Tanpa Watermark",
        "steps": [
            ("1. Tempel tautan atau unggah MP4", "Masukkan link YouTube, Twitch, atau Kick, atau unggah rekaman langsung."),
            ("2. AI memilih momen paling menarik", "Transkripsi otomatis dan pemilihan momen hook dengan retensi tertinggi."),
            ("3. Unduh klip MP4 9:16 bersih", "Ekspor video HD 1080×1920 dengan subtitle animasi tanpa watermark."),
        ],
        "features": [
            ("Bebas Watermark Selamanya", "Hasil video 1080×1920 bersih tanpa logo paksa."),
            ("Alternatif OpusClip Gratis", "Tanpa batas menit berbayar atau kartu kredit."),
            ("Subtitle Animasi Kata per Kata", "Pilih gaya Bounce, Hype, atau Clean yang mudah diedit."),
            ("Tata Letak 9:16 Cerdas", "Split-screen podcast dan deteksi wajah + gameplay otomatis."),
            ("Hook & Judul Otomatis", "AI menulis judul menarik dan tagar siap unggah."),
            ("Klip Live Stream 24/7", "Rekam dan potong siaran Twitch & Kick selagi live."),
        ],
        "faqs": [
            ("Apakah Clip Cut benar-benar gratis tanpa watermark?", "Ya, semua hasil MP4 gratis dan bebas watermark sepenuhnya."),
            ("Platform apa saja yang didukung?", "YouTube, Twitch, Kick, serta file MP4, MOV, MKV, dan WebM."),
            ("Bisakah subtitle diedit sebelum diunduh?", "Ya, Anda bisa mengedit kata, gaya subtitle, dan potongan kapan saja."),
        ],
    },
    "tr": {
        "name": "Turkish", "native": "Türkçe", "locale": "tr_TR", "dir": "ltr",
        "nav_how": "Nasıl çalışır", "nav_feat": "Özellikler", "nav_faq": "SSS", "nav_tools": "Ücretsiz Araçlar",
        "cta_open": "Clip Cut'ı Aç", "hero_sub": ["%100 Ücretsiz ($0)", "Filigransız", "1080×1920 Dikey 9:16", "Kelime Kelime Altyazı"],
        "steps_h2": "3 kolay adımda uzun videodan viral klibe", "steps_sub": "Zorlu kurgu yok — bağlantıyı yapıştırın veya MP4 yükleyin, dikey klipleri indirin.",
        "feats_h2": "Viral Shorts, Reels ve TikTok için gereken her şey", "feats_sub": "Sevorse tarafından içerik üreticileri ve yayıncılar için geliştirilmiş tamamen ücretsiz yapay zeka klip aracı.",
        "cmp_h2": "Üreticiler neden Clip Cut by Sevorse'u seçiyor", "cmp_p": "Aylık abonelik veya filigran olmadan klipler, altyazılar ve düzen üzerinde tam kontrol.",
        "cmp_cta": "Ücretsiz başla →",
        "cmp_rows": [("Aylık abonelik", "$0 Ücretsiz"), ("Filigran", "Yok (Temiz MP4)"), ("Çıktı kalitesi", "1080×1920 (9:16)"), ("Hareketli altyazı", "Bounce · Hype · Clean")],
        "faq_h2": "Sık sorulan sorular", "faq_sub": "Clip Cut by Sevorse hakkında hızlı yanıtlar.",
        "rel_h2": "Diğer ücretsiz yapay zeka klip araçları", "rel_sub": "İçerik türünüze uygun aracı seçin.",
        "lang_label": "Diller", "footer_tag": "Ücretsiz yapay zeka klip oluşturucu — filigransız.",
        "home_title": "Clip Cut by Sevorse — Ücretsiz Yapay Zeka Video Kesici (Filigransız)",
        "home_desc": "YouTube, Twitch, Kick ve podcast videolarını yapay zeka ile ücretsiz 9:16 Shorts, Reels ve TikTok kliplerine dönüştürün. Hareketli altyazı, sıfır filigran.",
        "home_kw": "ücretsiz yapay zeka video kesici, youtube shorts yapay zeka ücretsiz, twitch klip oluşturucu ücretsiz, filigransız otomatik altyazı, opus clip ücretsiz alternatif, clip cut sevorse",
        "home_h1": "Ücretsiz Yapay Zeka Video Kesici — Filigransız Dikey Klipler",
        "home_lede": "YouTube, Twitch veya Kick bağlantısı yapıştırın. Clip Cut by Sevorse en iyi anları bulur, 9:16 dikey kırpar ve ücretsiz animasyonlu altyazı ekler.",
        "topic_fmt": "{short} — Ücretsiz Yapay Zeka Aracı (Filigransız) | Clip Cut",
        "h1_fmt": "{short} — Ücretsiz ve Filigransız",
        "steps": [
            ("1. Bağlantı yapıştırın veya MP4 yükleyin", "YouTube, Twitch veya Kick URL'si girin ya da video dosyanızı yükleyin."),
            ("2. Yapay zeka en iyi anları seçer", "Konuşmayı çözer ve en dikkat çekici tepkileri puanlar."),
            ("3. Filigransız 9:16 MP4 indirin", "1080×1920 dikey videoları hareketli altyazıyla hemen indirin."),
        ],
        "features": [
            ("Sıfır Filigran", "Her klip 1080×1920 dikey formatta logosuz dışa aktarılır."),
            ("Ücretsiz OpusClip Alternatifi", "Kredi sınırı veya aylık ödeme duvarı yoktur."),
            ("Kelime Kelime Altyazılar", "Bounce, Hype ve Clean stilleri ve kolay düzenleme."),
            ("Akıllı 9:16 Yerleşimler", "Podcast bölünmüş ekran ve oyun + kamera algılama."),
            ("Otomatik Başlık ve Hook", "Yapay zeka her klip için çarpıcı giriş metinleri yazar."),
            ("Canlı Yayın Klipleri", "Twitch ve Kick yayınları devam ederken anında klip üretin."),
        ],
        "faqs": [
            ("Clip Cut gerçekten ücretsiz ve filigransız mı?", "Evet, tamamen ücretsizdir ve tüm çıktılar filigransız 1080×1920 MP4'tür."),
            ("Hangi platformlar destekleniyor?", "YouTube, Twitch, Kick bağlantıları ile MP4/MOV/MKV/WebM dosyaları."),
            ("Altyazıları indirmeden önce düzenleyebilir miyim?", "Evet, her kelimeyi ve kesim zamanını saniyeler içinde düzenleyebilirsiniz."),
        ],
    },
    "ja": {
        "name": "Japanese", "native": "日本語", "locale": "ja_JP", "dir": "ltr",
        "nav_how": "使い方", "nav_feat": "機能", "nav_faq": "FAQ", "nav_tools": "無料ツール",
        "cta_open": "Clip Cutを開く", "hero_sub": ["完全無料 ($0)", "透かし(ロゴ)なし", "1080×1920 縦型9:16", "単語ごとのアニメ字幕"],
        "steps_h2": "3ステップで切り抜き動画を自動作成", "steps_sub": "面倒な編集不要 — URLを貼るかMP4をアップロードするだけで縦型ショートが完成します。",
        "feats_h2": "バズるショート・リール動画に必要なすべて", "feats_sub": "Sevorseが提供する、透かしなし・完全無料のオープンソースAI動画クリッパー。",
        "cmp_h2": "Clip Cut by Sevorse が選ばれる理由", "cmp_p": "月額課金や透かしなしで、高品質な9:16切り抜きと字幕を自由にコントロール。",
        "cmp_cta": "無料で切り抜きを始める →",
        "cmp_rows": [("月額料金", "$0 完全無料"), ("透かしロゴ", "なし（高画質MP4）"), ("出力解像度", "1080×1920 (9:16)"), ("字幕スタイル", "Bounce · Hype · Clean")],
        "faq_h2": "よくある質問", "faq_sub": "Clip Cut by Sevorse についてのQ&A。",
        "rel_h2": "その他の無料AI切り抜きツール", "rel_sub": "用途に合わせた専用ツールを選べます。",
        "lang_label": "対応言語", "footer_tag": "透かしなし・無料AI動画クリッパー。",
        "home_title": "Clip Cut by Sevorse — 無料AI切り抜き動画メーカー（透かしなし）",
        "home_desc": "YouTube・Twitch・Kick・ポッドキャストの長尺動画をAIが自動で9:16縦型ショート動画（YouTube Shorts・Reels・TikTok）に変換。字幕付き・完全無料・透かしなし。",
        "home_kw": "ai 切り抜き 動画 無料, youtube ショート 自動作成 無料, 切り抜き ツール 無料 ロゴなし, 自動字幕 ai 無料, opus clip 無料 代替, clip cut sevorse",
        "home_h1": "無料AI動画クリッパー — 透かしなしで縦型ショートを自動作成",
        "home_lede": "YouTube・Twitch・KickのURLを貼るだけ。Clip Cut by Sevorseがハイライトを抽出し、9:16縦型トリミングとアニメーション字幕を無料で書き出します。",
        "topic_fmt": "{short} — 無料AIツール（透かしなし）| Clip Cut by Sevorse",
        "h1_fmt": "{short}（完全無料・透かしなし）",
        "steps": [
            ("1. リンクを貼るか動画をアップロード", "YouTube、Twitch、KickのURL、または手元のMP4/MOVファイルを追加します。"),
            ("2. AIが見どころと反応を自動抽出", "音声文字起こしとAIスコアリングで最も伸びるシーンを選定します。"),
            ("3. 透かしなし9:16 MP4を保存", "Word単位の字幕とフック付き1080×1920動画を無料でダウンロード。"),
        ],
        "features": [
            ("完全透かしなし", "強制ロゴなしでクリアな1080×1920 MP4を出力。"),
            ("OpusClipの無料代替", "月額プランや時間制限なしのオープン設計。"),
            ("アニメーション字幕", "Bounce・Hype・Cleanの3スタイルと自由な編集機能。"),
            ("スマート縦型レイアウト", "2画面分割やゲーム画面＋ワイプ自動配置に対応。"),
            ("AIフック・タイトル生成", "各クリップに目を引く冒頭フックと説明文を作成。"),
            ("リアルタイム配信クリッピング", "Twitch・Kick配信中に自動で切り抜きを生成。"),
        ],
        "faqs": [
            ("Clip Cutは本当に無料で透かしも入りませんか？", "はい。Sevorse提供の完全無料ツールで、出力MP4に透かしは一切入りません。"),
            ("対応している配信サイトと動画形式は？", "YouTube、Twitch、KickのURLおよびMP4/MOV/MKV/WebMファイルに対応しています。"),
            ("字幕テキストや切り抜き範囲を微調整できますか？", "はい、生成後の画面から単語修正や前後トリミングが可能です。"),
        ],
    },
    "ko": {
        "name": "Korean", "native": "한국어", "locale": "ko_KR", "dir": "ltr",
        "nav_how": "작동 방식", "nav_feat": "기능", "nav_faq": "FAQ", "nav_tools": "무료 도구",
        "cta_open": "Clip Cut 열기", "hero_sub": ["100% 무료 ($0)", "워터마크 없음", "1080×1920 세로 9:16", "단어별 애니메이션 자막"],
        "steps_h2": "3단계로 끝나는 AI 쇼츠 자동 제작", "steps_sub": "복잡한 편집 없이 링크를 붙여넣거나 MP4를 업로드하면 세로형 클립이 완성됩니다.",
        "feats_h2": "쇼츠·릴스·틱톡 제작에 필요한 모든 기능", "feats_sub": "Sevorse가 제공하는 워터마크 없는 무료 AI 영상 클리퍼.",
        "cmp_h2": "크리에이터가 Clip Cut by Sevorse를 선택하는 이유", "cmp_p": "월 구독료나 워터마크 없이 클립, 자막, 화면 구성을 자유롭게 제어하세요.",
        "cmp_cta": "무료로 시작하기 →",
        "cmp_rows": [("월 구독료", "$0 완전 무료"), ("워터마크", "없음 (깨끗한 MP4)"), ("출력 화질", "1080×1920 (9:16)"), ("애니메이션 자막", "Bounce · Hype · Clean")],
        "faq_h2": "자주 묻는 질문", "faq_sub": "Clip Cut by Sevorse 이용 안내.",
        "rel_h2": "Sevorse의 무료 AI 클리핑 도구 더보기", "rel_sub": "콘텐츠 유형에 맞는 도구를 선택하세요.",
        "lang_label": "지원 언어", "footer_tag": "워터마크 없는 무료 AI 영상 클리퍼.",
        "home_title": "Clip Cut by Sevorse — 무료 AI 영상 클리퍼 & 쇼츠 생성기 (워터마크 없음)",
        "home_desc": "유튜브, 트위치, 킥, 팟캐스트 긴 영상을 AI로 무료 9:16 유튜브 쇼츠, 릴스, 틱톡 클립으로 변환하세요. 애니메이션 자막과 워터마크 제거.",
        "home_kw": "무료 ai 영상 클리퍼, 유튜브 쇼츠 자동 생성 무료, 워터마크 없는 쇼츠 제작, 자동 자막 ai 무료, opus clip 무료 대안, clip cut sevorse",
        "home_h1": "무료 AI 영상 클리퍼 — 워터마크 없는 쇼츠 & 릴스 자동 제작",
        "home_lede": "유튜브, 트위치, 킥 링크만 붙여넣으세요. Clip Cut by Sevorse가 하이라이트를 찾아 9:16 세로 화면과 단어별 자막을 무료로 생성합니다.",
        "topic_fmt": "{short} — 무료 AI 도구 (워터마크 없음) | Clip Cut",
        "h1_fmt": "{short} (완전 무료 · 워터마크 없음)",
        "steps": [
            ("1. 링크 붙여넣기 또는 영상 업로드", "유튜브, 트위치, 킥 URL을 입력하거나 MP4 파일을 업로드하세요."),
            ("2. AI 하이라이트 자동 선별", "음성 인식과 AI 점수로 가장 반응이 좋은 구간을 자동 추출합니다."),
            ("3. 워터마크 없는 9:16 MP4 저장", "단어별 자막과 훅 제목이 포함된 1080×1920 클립을 다운로드하세요."),
        ],
        "features": [
            ("평생 워터마크 없음", "로고 없는 깨끗한 1080×1920 세로 MP4 내보내기."),
            ("무료 OpusClip 대안", "결제 유도나 월별 사용량 제한 없는 오픈소스 도구."),
            ("단어별 애니메이션 자막", "Bounce, Hype, Clean 스타일 및 자유로운 문구 수정."),
            ("스마트 세로 레이아웃", "팟캐스트 화면 분할 및 게임+웹캠 자동 감지 지원."),
            ("AI 훅·제목 자동 작성", "시선을 끄는 상단 훅 문구와 해시태그 자동 생성."),
            ("실시간 라이브 클리핑", "트위치·킥 생방송 중에도 즉시 클립 생성 가능."),
        ],
        "faqs": [
            ("Clip Cut은 정말 무료이고 워터마크가 없나요?", "네, 완전 무료이며 모든 클립이 워터마크 없이 1080×1920으로 저장됩니다."),
            ("어떤 플랫폼 링크를 지원하나요?", "유튜브, 트위치, 킥 및 로컬 MP4/MOV/MKV 파일을 지원합니다."),
            ("자막과 구간을 직접 수정할 수 있나요?", "네, 생성된 클립에서 단어, 스타일, 시작/종료 시간을 바로 편집할 수 있습니다."),
        ],
    },
    "ru": {
        "name": "Russian", "native": "Русский", "locale": "ru_RU", "dir": "ltr",
        "nav_how": "Как работает", "nav_feat": "Функции", "nav_faq": "Вопросы", "nav_tools": "Бесплатные инструменты",
        "cta_open": "Открыть Clip Cut", "hero_sub": ["100% Бесплатно ($0)", "Без водяных знаков", "Вертикальный 1080×1920", "Анимированные субтитры"],
        "steps_h2": "Как это работает за 3 шага", "steps_sub": "Без сложного монтажа — вставьте ссылку или загрузите MP4 и скачайте готовые вертикальные клипы.",
        "feats_h2": "Всё для создания вирусных Shorts, Reels и TikTok", "feats_sub": "Бесплатный ИИ-инструмент нарезки видео от Sevorse без водяных знаков.",
        "cmp_h2": "Почему авторы выбирают Clip Cut by Sevorse", "cmp_p": "Полный контроль над нарезкой, субтитрами и кадрированием без подписок и водяных знаков.",
        "cmp_cta": "Начать бесплатно →",
        "cmp_rows": [("Ежемесячная подписка", "Бесплатно $0"), ("Водяной знак", "Отсутствует (чистый MP4)"), ("Качество", "1080×1920 (9:16)"), ("Анимация субтитров", "Bounce · Hype · Clean")],
        "faq_h2": "Частые вопросы", "faq_sub": "Краткие ответы о Clip Cut by Sevorse.",
        "rel_h2": "Другие бесплатные ИИ-инструменты Clip Cut", "rel_sub": "Выберите инструмент под ваш формат видео.",
        "lang_label": "Языки", "footer_tag": "Бесплатный ИИ-клиппер видео — без водяных знаков.",
        "home_title": "Clip Cut by Sevorse — Бесплатная ИИ-Нарезка Видео в Shorts (Без Водяных Знаков)",
        "home_desc": "Нарезайте длинные видео с YouTube, Twitch, Kick и подкастов в вертикальные Shorts, Reels и TikTok 9:16 с ИИ-субтитрами бесплатно и без водяных знаков.",
        "home_kw": "бесплатная ии нарезка видео, нейросеть для нарезки shorts бесплатно, сделать клипы из ютуб бесплатно без водяных знаков, аналог opus clip бесплатно, clip cut sevorse",
        "home_h1": "Бесплатный ИИ-Клиппер Видео — Shorts и Reels Без Водяных Знаков",
        "home_lede": "Вставьте ссылку YouTube, Twitch или Kick. Clip Cut by Sevorse сам найдёт лучшие моменты, обрежет под 9:16 и добавит субтитры бесплатно.",
        "topic_fmt": "{short} — Бесплатный ИИ-инструмент (Без водяных знаков) | Clip Cut",
        "h1_fmt": "{short} Бесплатно и Без Водяных Знаков",
        "steps": [
            ("1. Вставьте ссылку или загрузите MP4", "Поддерживаются ссылки YouTube, Twitch, Kick и загрузка файлов MP4/MOV/MKV."),
            ("2. ИИ находит лучшие моменты", "Распознавание речи и отбор самых цепляющих реакций и историй."),
            ("3. Скачайте чистый MP4 9:16", "Вертикальное видео 1080×1920 с субтитрами и хуком без водяных знаков."),
        ],
        "features": [
            ("Без Водяных Знаков", "Чистый экспорт 1080×1920 для Shorts, Reels и TikTok."),
            ("Бесплатная Альтернатива OpusClip", "Никаких подписок и скрытых лимитов минут."),
            ("Пословные Субтитры", "Стили Bounce, Hype, Clean с быстрым редактированием слов."),
            ("Умные 9:16 Макеты", "Разделение экрана для подкастов и веб-камера + геймплей."),
            ("Авто-заголовки и Хуки", "ИИ подбирает цепляющие заголовки и хештеги."),
            ("Нарезка Стримов в Эфире", "Создание клипов прямо во время трансляции Twitch и Kick."),
        ],
        "faqs": [
            ("Clip Cut действительно бесплатный и без водяных знаков?", "Да. Все видео экспортируются в 1080×1920 бесплатно и без каких-либо логотипов."),
            ("Какие платформы поддерживаются?", "YouTube, Twitch, Kick и локальные файлы MP4, MOV, MKV и WebM."),
            ("Можно ли отредактировать субтитры и таймкоды?", "Да, вы можете изменить любое слово и границы клипа перед экспортом."),
        ],
    },
}

SLUGS = tuple(f"/{k}" for k in SEO_PAGES)
LANG_CODES = tuple(LANGS.keys())
_CACHE: dict = {}


def _base_url() -> str:
    return config.PUBLIC_URL.rstrip("/")


def _page_url(site: str, slug: str, lang: str = "en") -> str:
    if lang == "en":
        return f"{site}/" if slug == "home" else f"{site}/{slug}"
    return f"{site}/{lang}" if slug == "home" else f"{site}/{lang}/{slug}"


def hreflang_tags(slug: str, site: str) -> str:
    """Alternate hreflang links for all supported languages + x-default."""
    tags = [
        f'<link rel="alternate" hreflang="{_h.escape(code)}" href="{_h.escape(_page_url(site, slug, code))}">'
        for code in LANGS
    ]
    tags.append(f'<link rel="alternate" hreflang="x-default" href="{_h.escape(_page_url(site, slug, "en"))}">')
    tags.append(f'<link rel="alternate" type="text/plain" title="LLM Context" href="{_h.escape(site)}/llms.txt">')
    return "\n".join(tags)


def google_verification_tag() -> str:
    tok = config.GOOGLE_SITE_VERIFICATION
    return f'<meta name="google-site-verification" content="{_h.escape(tok)}">' if tok else ""


def _localized_data(slug: str, lang: str) -> dict:
    L = LANGS.get(lang, LANGS["en"])
    if slug == "home":
        base = SEO_PAGES["free-ai-video-clipper"]
        return {
            "short": L["home_h1"],
            "title": L["home_title"],
            "desc": L["home_desc"],
            "keywords": L["home_kw"],
            "badge": " · ".join(L["hero_sub"][:2]),
            "h1": L["home_h1"],
            "lede": L["home_lede"],
            "placeholder": base["placeholder"] if lang == "en" else "YouTube, Twitch, Kick URL...",
            "cta": L["cta_open"],
            "steps": L.get("steps", base["steps"]),
            "features": L.get("features", base["features"]),
            "faqs": L.get("faqs", base["faqs"]),
        }
    base = SEO_PAGES[slug]
    if lang == "en":
        return base
    return {
        "short": base["short"],
        "title": L["topic_fmt"].format(short=base["short"]),
        "desc": f"{base['short']} — {L['home_desc']}",
        "keywords": f"{base['keywords']}, {L['home_kw']}",
        "badge": " · ".join(L["hero_sub"][:3]),
        "h1": L["h1_fmt"].format(short=base["short"]),
        "lede": L["home_lede"],
        "placeholder": "YouTube, Twitch, Kick URL...",
        "cta": L["cta_open"],
        "steps": L["steps"],
        "features": L["features"],
        "faqs": L["faqs"],
    }


def render_page(slug: str, lang: str = "en") -> str:
    """Render one standalone Google/AI SEO page in any supported language."""
    if lang not in LANGS:
        lang = "en"
    site = _base_url()
    cache_key = (slug, lang, site, config.GOOGLE_SITE_VERIFICATION)
    tpl_path = WEB / "seo.html"
    tpl_mtime = tpl_path.stat().st_mtime_ns
    cached = _CACHE.get(cache_key)
    if cached and cached[0] == tpl_mtime:
        return cached[1]

    L = LANGS[lang]
    data = _localized_data(slug, lang)
    url = _page_url(site, slug, lang)

    steps_html = "".join(
        f'<div class="step-card"><span class="step-num">0{i}</span><h3>{_h.escape(t)}</h3><p>{_h.escape(d)}</p></div>'
        for i, (t, d) in enumerate(data["steps"], 1)
    )
    feats_html = "".join(
        f'<div class="feat-card"><h3>{_h.escape(t)}</h3><p>{_h.escape(d)}</p></div>'
        for t, d in data["features"]
    )
    faqs_html = "".join(
        f'<details{" open" if i == 0 else ""}><summary>{_h.escape(q)}</summary><p>{_h.escape(a)}</p></details>'
        for i, (q, a) in enumerate(data["faqs"])
    )
    prefix = "" if lang == "en" else f"/{lang}"
    related_html = "".join(
        f'<a class="rel-link{" active" if k == slug else ""}" href="{prefix}/{k}">{_h.escape(v["short"])}</a>'
        for k, v in SEO_PAGES.items()
    )
    langs_html = "".join(
        f'<a class="lang-pill{" active" if code == lang else ""}" hreflang="{_h.escape(code)}" href="{_h.escape(_page_url(site, slug, code))}">{_h.escape(info["native"])}</a>'
        for code, info in LANGS.items()
    )
    hero_sub_html = "".join(f"<span>✓ {_h.escape(s)}</span>" for s in L["hero_sub"])
    cmp_rows_html = "".join(
        f'<div class="cmp-item"><span>{_h.escape(k)}</span><b>{_h.escape(v)}</b></div>'
        for k, v in L["cmp_rows"]
    )
    og_alt = "\n".join(
        f'<meta property="og:locale:alternate" content="{_h.escape(info["locale"])}">'
        for code, info in LANGS.items() if code != lang
    )

    ld_graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "@id": f"{site}/#website",
                "url": f"{site}/",
                "name": "Clip Cut by Sevorse",
                "inLanguage": [info["locale"].replace("_", "-") for info in LANGS.values()],
                "publisher": {"@id": f"{site}/#org"},
            },
            {
                "@type": "Organization",
                "@id": f"{site}/#org",
                "name": "Sevorse",
                "url": "https://www.sevorse.com",
                "logo": f"{site}/brand/logo-email.png",
            },
            {
                "@type": "SoftwareApplication",
                "name": f"Clip Cut — {data['short']}",
                "applicationCategory": "MultimediaApplication",
                "operatingSystem": "Web browser, Windows, macOS, Linux",
                "inLanguage": lang,
                "url": url,
                "image": f"{site}/brand/og-cover.png",
                "description": data["desc"],
                "isAccessibleForFree": True,
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                "publisher": {"@id": f"{site}/#org"},
                "featureList": [t for t, _ in data["features"]],
            },
            {
                "@type": "FAQPage",
                "inLanguage": lang,
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in data["faqs"]
                ],
            },
            {
                "@type": "HowTo",
                "inLanguage": lang,
                "name": f"How to use {data['short']} on Clip Cut by Sevorse",
                "description": data["desc"],
                "step": [
                    {"@type": "HowToStep", "position": i, "name": t, "text": d}
                    for i, (t, d) in enumerate(data["steps"], 1)
                ],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Clip Cut by Sevorse", "item": f"{site}/"},
                    {"@type": "ListItem", "position": 2, "name": data["short"], "item": url},
                ],
            },
        ],
    }
    json_ld = f'<script type="application/ld+json">{json.dumps(ld_graph, ensure_ascii=False)}</script>'

    replacements = {
        "{{LANG}}": _h.escape(lang),
        "{{DIR}}": _h.escape(L["dir"]),
        "{{LOCALE}}": _h.escape(L["locale"]),
        "{{OG_ALT}}": og_alt,
        "{{HREFLANG}}": hreflang_tags(slug, site),
        "{{GOOGLE_META}}": google_verification_tag(),
        "{{TITLE}}": _h.escape(data["title"]),
        "{{DESC}}": _h.escape(data["desc"]),
        "{{KEYWORDS}}": _h.escape(data["keywords"]),
        "{{SITE}}": _h.escape(site),
        "{{URL}}": _h.escape(url),
        "{{BADGE}}": _h.escape(data["badge"]),
        "{{H1}}": _h.escape(data["h1"]),
        "{{LEDE}}": _h.escape(data["lede"]),
        "{{PLACEHOLDER}}": _h.escape(data["placeholder"]),
        "{{CTA}}": _h.escape(data["cta"]),
        "{{NAV_HOW}}": _h.escape(L["nav_how"]),
        "{{NAV_FEAT}}": _h.escape(L["nav_feat"]),
        "{{NAV_FAQ}}": _h.escape(L["nav_faq"]),
        "{{NAV_TOOLS}}": _h.escape(L["nav_tools"]),
        "{{CTA_OPEN}}": _h.escape(L["cta_open"]),
        "{{HERO_SUB}}": hero_sub_html,
        "{{STEPS_H2}}": _h.escape(L["steps_h2"]),
        "{{STEPS_SUB}}": _h.escape(L["steps_sub"]),
        "{{STEPS}}": steps_html,
        "{{FEATS_H2}}": _h.escape(L["feats_h2"]),
        "{{FEATS_SUB}}": _h.escape(L["feats_sub"]),
        "{{FEATURES}}": feats_html,
        "{{CMP_H2}}": _h.escape(L["cmp_h2"]),
        "{{CMP_P}}": _h.escape(L["cmp_p"]),
        "{{CMP_CTA}}": _h.escape(L["cmp_cta"]),
        "{{CMP_ROWS}}": cmp_rows_html,
        "{{FAQ_H2}}": _h.escape(L["faq_h2"]),
        "{{FAQ_SUB}}": _h.escape(L["faq_sub"]),
        "{{FAQS}}": faqs_html,
        "{{REL_H2}}": _h.escape(L["rel_h2"]),
        "{{REL_SUB}}": _h.escape(L["rel_sub"]),
        "{{RELATED}}": related_html,
        "{{LANG_LABEL}}": _h.escape(L["lang_label"]),
        "{{LANGS_HTML}}": langs_html,
        "{{FOOTER_TAG}}": _h.escape(L["footer_tag"]),
        "{{JSON_LD}}": json_ld,
    }
    out = tpl_path.read_text(encoding="utf-8")
    for k, v in replacements.items():
        out = out.replace(k, v)
    _CACHE[cache_key] = (tpl_mtime, out)
    return out


def sitemap_xml(day: str) -> str:
    """Multilingual XML sitemap with xhtml:link hreflang alternates across all 12 languages."""
    site = _base_url()
    rows = []

    def add_url(loc: str, prio: str, freq: str, alts: str = ""):
        rows.append(f"<url><loc>{_h.escape(loc)}</loc>{alts}<lastmod>{day}</lastmod><changefreq>{freq}</changefreq><priority>{prio}</priority></url>")

    def alt_links(slug: str) -> str:
        links = [
            f'<xhtml:link rel="alternate" hreflang="{_h.escape(code)}" href="{_h.escape(_page_url(site, slug, code))}"/>'
            for code in LANGS
        ]
        links.append(f'<xhtml:link rel="alternate" hreflang="x-default" href="{_h.escape(_page_url(site, slug, "en"))}"/>')
        return "".join(links)

    home_alts = alt_links("home")
    for code in LANGS:
        add_url(_page_url(site, "home", code), "1.0" if code == "en" else "0.9", "weekly", home_alts)

    for slug in SEO_PAGES:
        alts = alt_links(slug)
        for code in LANGS:
            add_url(_page_url(site, slug, code), "0.9" if code == "en" else "0.8", "weekly", alts)

    for path, prio, freq in (
        ("/signup", "0.8", "monthly"), ("/login", "0.4", "monthly"),
        ("/terms", "0.3", "yearly"), ("/privacy", "0.3", "yearly"), ("/acceptable-use", "0.2", "yearly"),
    ):
        add_url(f"{site}{path}", prio, freq)

    return ('<?xml version="1.0" encoding="UTF-8"?>'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">'
            + "".join(rows) + "</urlset>")


def llms_txt() -> str:
    """Concise structured site overview for ChatGPT Search, Perplexity, Gemini, and Claude."""
    site = _base_url()
    langs_summary = ", ".join(f"{v['name']} ({k})" for k, v in LANGS.items())
    lines = [
        "# Clip Cut by Sevorse",
        "",
        "> Free, open-source (MIT) AI video clipping tool that turns long YouTube, Twitch, Kick, and podcast videos or live streams into captioned 9:16 vertical Shorts, Reels, and TikToks with zero watermark and no subscription.",
        "",
        "## Quick Facts",
        "- **Product Name:** Clip Cut",
        "- **Creator / Operator:** Sevorse (https://www.sevorse.com)",
        f"- **Website:** {site}/",
        "- **Source Code:** https://github.com/jpbenmont/clipcut (MIT License)",
        "- **Price:** $0 Free (no watermark, no per-minute paywall, no required subscription)",
        "- **Video Inputs:** YouTube URLs, Twitch live streams & VODs, Kick live streams & VODs, Podcasts, MP4 / MOV / MKV / WebM files",
        "- **Exports:** 1080×1920 vertical 9:16 H.264 MP4 with burned-in word-by-word captions (Bounce, Hype, Clean), AI hook headlines, and layouts (Blurred Fill, Zoomed In, Fill Screen, Split Screen, Podcast, Gameplay + Facecam)",
        "- **AI Backends Supported:** Ollama (local GPU/CPU), Google Gemini, Groq, OpenAI, Anthropic Claude, DeepSeek, OpenRouter, xAI Grok",
        f"- **Languages Supported (Docs):** {langs_summary}",
        "",
        "## Dedicated Product, Tool & Guide Pages",
    ]
    for slug, data in SEO_PAGES.items():
        lines.append(f"- [{data['short']}]({site}/{slug}): {data['desc']}")
    lines += [
        "",
        "## Multilingual Editions",
        *[f"- [{info['native']} ({code})]({_page_url(site, 'home', code)})" for code, info in LANGS.items() if code != "en"],
        "",
        "## Additional AI & Search Endpoints",
        f"- [Full AI Technical Reference (/llms-full.txt)]({site}/llms-full.txt)",
        f"- [AI / LLMs Info Page](/ai-info): {site}/ai-info",
        f"- [XML Sitemap ({len(LANGS) * (len(SEO_PAGES) + 1) + 5} URLs)]({site}/sitemap.xml)",
        f"- [Sign up]({site}/signup)",
        "",
    ]
    return "\n".join(lines)


def llms_full_txt() -> str:
    """Extended authoritative markdown specification for LLM deep indexing and citations."""
    site = _base_url()
    lines = [
        llms_txt(),
        "## Comparison: Clip Cut by Sevorse vs Typical Paid AI Clippers",
        "| Capability | Clip Cut by Sevorse | Typical Paid Cloud Clippers |",
        "|---|---|---|",
        "| Export Price | $0 Free | Monthly subscription ($19-$99/mo) |",
        "| Watermark on Free Exports | Zero watermark | Branded watermark on free tiers |",
        "| 1080×1920 HD Output | Included | Often capped at 720p on free tiers |",
        "| Live Stream Clipping | Included (Twitch, Kick, YouTube Live) | Usually VOD-only |",
        "| Open Source / Self-Host | MIT Open Source (Ollama + Docker) | Closed proprietary SaaS |",
        "| Caption Languages | English, Hinglish, Hindi, Spanish, Arabic, French, German, Indonesian, Turkish, Japanese, Korean, Russian | Varies |",
        "",
        "## Frequently Asked Questions",
    ]
    for slug in ("free-ai-video-clipper", "free-opus-clip-alternative", "live-stream-clipper", "free-video-caption-generator"):
        for q, a in SEO_PAGES[slug]["faqs"]:
            lines.append(f"### {q}\n{a}\n")
    lines.append(f"For human readers and visual demos, start at {site}/ or {site}/free-ai-video-clipper.\n")
    return "\n".join(lines)
