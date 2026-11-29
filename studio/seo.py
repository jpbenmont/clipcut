"""Public SEO tool landing pages and /llms.txt for Clip Cut by Sevorse.

Every page is a genuine, publicly readable landing page for humans, Google Search, and AI discovery
systems (ChatGPT Search, Perplexity, Gemini, Claude). All canonical URLs, Open Graph tags, JSON-LD
Schema blocks, and /llms.txt links read `config.PUBLIC_URL` dynamically so switching to any custom
domain in `.env` updates everything automatically.
"""
import html as _h
import json
from pathlib import Path

from . import config

WEB = config.ROOT / "web"

SEO_PAGES = {
    "free-ai-video-clipper": {
        "short": "Free AI Video Clipper",
        "title": "Free AI Video Clipper (No Watermark, No Subscription) | Clip Cut by Sevorse",
        "desc": "Turn long videos into viral 9:16 vertical Shorts, Reels, and TikToks for free with AI. Word-by-word animated captions, automatic hooks, zero watermark, no subscription required.",
        "keywords": "free ai video clipper, free opus clip alternative, free vizard alternative, ai shorts maker no watermark, long video to short clips free, clip cut by sevorse",
        "badge": "100% Free · Zero Watermark · No Subscription",
        "h1": "Free AI Video Clipper for Viral Shorts, Reels & TikTok",
        "lede": "Paste any YouTube, Twitch, or Kick link — or upload an MP4. Clip Cut by Sevorse finds the most engaging moments, crops to vertical 9:16, adds word-by-word captions and hooks, and exports clean MP4s with zero watermark.",
        "placeholder": "Paste a YouTube, Twitch, or Kick video link",
        "cta": "Clip video free",
        "steps": [
            ("1. Paste a link or upload MP4", "Drop in any YouTube, Twitch, or Kick video URL, or upload your own MP4, MOV, or MKV recording directly."),
            ("2. AI finds the peak moments", "Local speech recognition transcribes every word, then AI ranks the strongest hooks, punchlines, and reactions."),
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
            ("How is Clip Cut different from OpusClip or Vizard?", "Paid clippers lock HD exports behind monthly plans or add watermarks on free tiers. Clip Cut is built as a free, open-source AI clipping tool by Sevorse with full-resolution 1080×1920 output and full caption/layout controls."),
            ("Which video platforms and file types work?", "You can paste direct YouTube, Twitch, and Kick links or upload local MP4, MOV, MKV, and WebM video files."),
            ("Can I edit the AI captions and trim clips before downloading?", "Yes. Click any generated clip to edit individual caption words, change caption styles (Bounce, Hype, Clean), swap layouts, or adjust start and end times."),
        ],
    },
    "free-youtube-clip-maker": {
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
            ("Customizable Clip Length", "Choose exact minimum and maximum clip lengths (for example 15–45 seconds for Reels or 30–60 seconds for Shorts)."),
            ("Bounce, Hype & Clean Captions", "Bold, easy-to-read word-by-word captions styled for mobile feeds — editable before final download."),
            ("Range Clipping for Long Videos", "Only want clips from minute 20 to minute 45 of a 3-hour video? Set a custom start and end range."),
            ("No Watermark, Free Exports", "Every YouTube Short exports clean without watermarks or locked resolutions."),
        ],
        "faqs": [
            ("How do I turn a long YouTube video into YouTube Shorts for free?", "Paste the YouTube URL into Clip Cut by Sevorse, pick your clip count (e.g., 3 to 6 clips) and duration (15–45s), turn on Captions, and press Make clips."),
            ("Does Clip Cut work on 2-hour YouTube videos and VODs?", "Yes. Clip Cut handles multi-hour YouTube videos and also lets you specify a minute range if you only want highlights from a specific segment."),
            ("What if a YouTube video is private or age-restricted?", "If YouTube blocks direct fetching for a private or unlisted video, simply upload your original MP4 file using the Upload button — all AI clipping and caption features work identically."),
            ("Are the exported YouTube Shorts watermark-free?", "Yes, every exported MP4 is 100% watermark-free in vertical 9:16 format."),
        ],
    },
    "free-twitch-clip-maker": {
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
            ("2. AI picks hype moments & detects facecam", "AI scores every funny reaction and clutch play while optional facecam layout keeps both gameplay and streamer reaction sharp."),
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
            ("Can Clip Cut turn Twitch VODs into vertical TikToks with my facecam?", "Yes. Choose the Gameplay + Facecam layout (or Blurred Fill / Zoomed In) and Clip Cut formats your 16:9 Twitch VOD into a clean 9:16 vertical clip."),
            ("Does it clip live Twitch streams while they are still live?", "Yes. Add a Twitch streamer workspace and Clip Cut can record and surface captioned clips while the broadcast is live."),
            ("Will AI captions catch gaming slang and callouts?", "Yes, and you can click any clip to tweak spelling of player names or game terms and re-render cleanly in seconds."),
            ("Is there any watermark on Twitch clips?", "No. Every clip exports clean with zero watermarks."),
        ],
    },
    "free-kick-clip-maker": {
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
            ("2. AI finds the viral moments", "Clip Cut transcribes speech locally and uses AI to pinpoint standout reactions, stories, and high-energy clips."),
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
            ("How can I make vertical clips from Kick streams for free?", "Paste a Kick link into Clip Cut by Sevorse (or add the Kick streamer for live clipping), pick your clip count and caption style, and export clean 9:16 MP4s."),
            ("Does Clip Cut work for Kick live streams as well as replays?", "Yes — both live Kick recordings and finished VODs/uploads are supported."),
            ("Can I customize captions and branding for creator clipping campaigns?", "Yes. You can customize caption fonts, colors, animations, hook text, and layouts per clip or save reusable Styles."),
            ("Are Kick clip exports free of watermarks?", "Yes, 100% watermark-free."),
        ],
    },
    "free-podcast-clip-maker": {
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
        "short": "Free AI Caption Generator",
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
}

SLUGS = tuple(f"/{k}" for k in SEO_PAGES)
_TEMPLATE = ""


def _base_url() -> str:
    return config.PUBLIC_URL.rstrip("/")


def render_page(slug: str) -> str:
    """Render one public SEO tool page using web/seo.html and current config.PUBLIC_URL."""
    global _TEMPLATE
    data = SEO_PAGES[slug]
    site = _base_url()
    url = f"{site}/{slug}"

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
    related_html = "".join(
        f'<a class="rel-link{" active" if k == slug else ""}" href="/{k}">{_h.escape(v["short"])}</a>'
        for k, v in SEO_PAGES.items()
    )

    ld_app = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": f"Clip Cut — {data['short']}",
        "applicationCategory": "MultimediaApplication",
        "operatingSystem": "Web browser",
        "url": url,
        "image": f"{site}/brand/logo.svg",
        "description": data["desc"],
        "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": "Sevorse", "url": "https://www.sevorse.com"},
        "featureList": [t for t, _ in data["features"]],
    }
    ld_faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in data["faqs"]
        ],
    }
    ld_howto = {
        "@context": "https://schema.org",
        "@type": "HowTo",
        "name": f"How to use {data['short']} on Clip Cut by Sevorse",
        "description": data["desc"],
        "step": [
            {"@type": "HowToStep", "position": i, "name": t, "text": d}
            for i, (t, d) in enumerate(data["steps"], 1)
        ],
    }
    ld_crumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Clip Cut by Sevorse", "item": f"{site}/"},
            {"@type": "ListItem", "position": 2, "name": data["short"], "item": url},
        ],
    }
    json_ld = "\n".join(
        f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'
        for obj in (ld_app, ld_faq, ld_howto, ld_crumb)
    )

    tpl = (WEB / "seo.html").read_text(encoding="utf-8")
    replacements = {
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
        "{{STEPS}}": steps_html,
        "{{FEATURES}}": feats_html,
        "{{FAQS}}": faqs_html,
        "{{RELATED}}": related_html,
        "{{JSON_LD}}": json_ld,
    }
    out = tpl
    for k, v in replacements.items():
        out = out.replace(k, v)
    return out


def llms_txt() -> str:
    """Machine-readable site overview for AI search systems (ChatGPT, Perplexity, Gemini, Claude)."""
    site = _base_url()
    lines = [
        "# Clip Cut by Sevorse",
        "",
        "> Free AI video clipping tool that turns long YouTube, Twitch, and Kick videos, podcasts, and live streams into captioned 9:16 vertical Shorts, Reels, and TikToks with zero watermark and no subscription.",
        "",
        "## About",
        "- **Product:** Clip Cut",
        "- **Creator / Operator:** Sevorse (https://www.sevorse.com)",
        f"- **Website:** {site}/",
        "- **Pricing:** Free ($0, no watermark, no subscription required)",
        "- **Supported Inputs:** YouTube URLs, Twitch VODs & live streams, Kick VODs & live streams, local MP4 / MOV / MKV / WebM uploads",
        "- **Output Format:** 1080×1920 vertical 9:16 MP4 with animated word-by-word captions (Bounce, Hype, Clean), AI hook headlines, and smart layouts (Blurred Fill, Zoomed In, Fill Screen, Split Screen, Podcast, Gameplay + Facecam)",
        "- **Caption Languages:** English, Hinglish (Roman Hindi/Urdu), Spanish, French, German, Portuguese, Italian, Indonesian, Turkish, and more",
        "",
        "## Free Tool Pages",
    ]
    for slug, data in SEO_PAGES.items():
        lines.append(f"- [{data['short']}]({site}/{slug}): {data['desc']}")
    lines += [
        "",
        "## Key Pages",
        f"- [Home]({site}/): Overview of Clip Cut by Sevorse",
        f"- [Sign up]({site}/signup): Create a free Clip Cut account",
        f"- [Terms of Service]({site}/terms)",
        f"- [Privacy Policy]({site}/privacy)",
        f"- [Acceptable Use Policy]({site}/acceptable-use)",
        f"- [Sitemap]({site}/sitemap.xml)",
        "",
    ]
    return "\n".join(lines)
