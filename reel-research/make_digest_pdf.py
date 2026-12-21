#!/usr/bin/env python3
"""Render the saved-Reels research digest as a professional PDF."""
from __future__ import annotations

from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    HRFlowable,
    KeepTogether,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

OUT = "/mnt/c/Users/Mira-Lyra/Desktop/Saved Reels Research Digest.pdf"

NAVY = colors.HexColor("#12263A")
TEAL = colors.HexColor("#0E7490")
INK = colors.HexColor("#1F2933")
MUTED = colors.HexColor("#5B6770")
LINE = colors.HexColor("#D8DEE3")
PAPER = colors.HexColor("#F7F5F1")

TOP = [
    ("Awesome Free AI APIs", "DhCV7qsuRCh",
     "89 hand-checked providers, 458 free models, 82 with no credit card, up to 200k free requests per month."),
    ("Second-brain repos from the YC & Obsidian CEOs", "DhDRFkboP5D",
     "15 free GitHub repos: gstack (140k-star Claude Code setup), gbrain memory, mem0 and more."),
    ("9 paid tools replaced by free GitHub alternatives", "Dg-UofmIUpS",
     "Open Generative AI, Voice Studio, Open Whisper, App Flowy, Cal.diy, Open SEO and others."),
    ("GitHub Spec Kit", "DhA4F5es_9k",
     "Forces your coding agent to write a spec before code, so it stops building the wrong thing. 150k stars."),
    ("fastsh", "Dg-Y2g9hRDi",
     "Keeps one terminal open for Claude Code instead of one per command: about half the tokens, twice the speed."),
    ("The 30 Claude skills that actually work", "Dg3h1OvOj5Q",
     "Curated skill list sorted by job: writing code, research, burning tokens, design, writing and video."),
    ("43 free repos to start an AI service business", "Dg9169yoAWV",
     "Pipecat receptionists, Firecrawl reports, OpenShorts clipping, Uptime Kuma monitoring, Invoice Ninja billing."),
    ("$112.95/month stack, rebuilt for $0", "DhEB0vlO1Bb",
     "Resend for email, Cloudflare for hosting and APIs, Neon for Postgres, Oracle ARM for the server."),
    ("26 Hugging Face models mapped to use cases", "DhGYXjDCXws",
     "Which free model to use for coding, chat, security, uncensored, vision, video, embeddings and speech."),
    ("Free daily model tokens", "Dg4GwupvqeP",
     "Three sites offering 3M / 1.5M / 1M free tokens per day, no credit card required."),
    ("NVIDIA SkillSpector security hook", "DdkERWoS28n",
     "Scans any GitHub repo or skill before Claude Code installs it, wired in as a PreToolUse hook."),
    ("Free AI certifications", "DgvA0ShsZxl",
     "Anthropic AI Fluency and OpenAI AI Foundations, plus seven agent certificates in DgyqVWqoH5A."),
]

TOP_OLDER = [
    ("Google's free backend stack", "DgyZN5nonPn",
     "Seven things devs pay for that Google gives free: Firebase Hosting, Firestore, Auth, Gemini API, Colab GPUs, push notifications, Cloud Run."),
    ("22 checks before you ship", "DgnLuDdqKYx",
     "A pre-launch checklist to hand Claude: server-side keys, price validation, rate limits, hashed passwords, HTTPS, timeouts, no token logging."),
    ("The four horsemen of AI coding repos", "Dgvvi5Txj8U",
     "gstack, pstack, astack and mstack together: an agentic engineering team with reviews, QA and pull requests that carry evidence."),
    ("Turn Claude into a motion studio", "Dgr_Px8B1Ga",
     "HyperFrames (97k stars), official GSAP skills, Blender MCP and video-shot craft for cinematic promos."),
    ("5 free plugins that make Claude design well", "DgkWfsxOCfk",
     "Hallmark (65k stars, 50 premium themes), the Atomic Asterisk design system, Hairline motion rules and the 21st Dev MCP with 10k components."),
    ("Teach Claude any business skill from YouTube", "Dgqt7oks1p8",
     "youtube-to-agent watches videos and turns them into cited skills; last30days finds the channels in your niche."),
    ("The agent-loop workflow: 20 to 1,700 commits a month", "Dgs7OnEBCWQ",
     "Write the feature in Markdown, grill the plan into an ADR, then run one orchestrator, one builder and one reviewer with task IDs."),
    ("5 AI projects that prove you are an AI engineer", "Dgm3PAisxpX",
     "A document assistant with citations, a voice agent, invoice automation, a research agent and an eval platform."),
    ("Qwen4 at ~900 tok/s locally with Basalt", "DgtgpAKN47A",
     "Local inference engine for NVIDIA Blackwell GPUs with NVFP4: a 35B model running blisteringly fast."),
    ("Free AI certificates that actually exist", "Dgn1gskPz90",
     "OpenAI Academy, Anthropic AI Fluency, IBM AI Fundamentals and more, all free (see also DgjI42AJzJ-)."),
    ("Fresh GitHub projects worth watching", "DgnGWq6A2AF",
     "Keystone AI security cameras, a GGUF malware scanner, Daisy Windows-to-Mac app rewriter and more."),
    ("The Obsidian CEO's second-brain stack", "DgtmbIqhhPO",
     "Seven free repos: personal vault template (4.7k stars), Obsidian skills (50k stars), wiki automation and more."),
]

TOP3 = [
    ("GitHub's free plan covers 7 paid dev services", "Dgg1f6xoDT_",
     "Actions CI, Copilot Free, Codespaces (120 core hours), Pages hosting, CodeQL scanning, Dependabot and Packages."),
    ("2,500+ free APIs, 1,200+ without a key", "Dgcc5bDInnl",
     "public-apis, one of GitHub's most-starred repos (~505k): weather, movies, crypto, sports, news for your apps and agents."),
    ("12 free repos that turn Claude Code into a dev stack", "DgZw7iAI3kb",
     "Context7 live docs, Claude Squad parallel agents, Claude Code Router, review tools and more, ~660k stars combined."),
    ("3 free tools that make Claude Code cheaper", "DgedENBIaW7",
     "TokenEconomizer trims context from past sessions, RTK shrinks terminal output up to 90%, PXPipe sends long context as images."),
    ("Granite Docling V2: PDFs to structured data", "DghugVGqtzn",
     "IBM's Apache-2.0 vision models (500M and 2B) convert pages to DocLang in one pass, preserving tables, formulas and reading order for RAG."),
    ("7 Claude skills that stop AI-looking UI", "Dgi8oBkoBG4",
     "Frontend Design by Anthropic, Impeccable, Taste Skill, UI UX Pro Max, shadcn, Web Design Guidelines, GSAP skills."),
    ("7 repos for browser games", "DgeZA9os5HN",
     "three.js, Rapier physics, postprocessing, Transformers.js, meshoptimizer, Vite and Playwright, ~340k stars together."),
    ("5 free repos that just blew up", "Dgh_sMDBlB7",
     "OpenClaude (Claude Code UI on any model), Invidious, OpenMAIC (AI classroom), Academic Research Skills, MiniMind (train a model for 50 cents)."),
    ("10 free repos for AAA-style games with Claude", "Dg-IFAHT8XT",
     "Wicked Engine, Jolt physics, FXeer particles, Terrain3D and more pasted into Claude Code."),
    ("Obscura: a browser built for agents", "DgXhF75AfUu",
     "Rust headless browser, Apache-2.0: 30 MB per page instead of 200+, ~85 ms loads, works with Puppeteer and Playwright."),
    ("5 uncensored models, free every day", "DgZ3_EuxlzE",
     "DeepSeek V4.1 Flash, GLM 5.3, Qwen 3.8 27B abliterated and more, with millions of free daily tokens."),
    ("Kaggle's hidden free GPU and TPU", "DgVi2ZzIoc7",
     "Google hands out TPUs, GPUs and ~300 GB of RAM for free on Kaggle for AI and ML projects."),
    ("Google's free Gemini skills", "DhHhOb5SAtl",
     "Apache-2.0 pack of six agent skills for the Gemini API, Live API, RAG, embeddings and video; 87-96% correct API code in Google's eval."),
    ("7 repos that turn Claude into a motion designer", "Dg5gpBPT869",
     "99 film styles in code, 100+ shot recipes, Blender MCP, Manim, pixel effects, beat detection and 3D."),
    ("The security holes in a vibe-coded app", "DhHYfxhITQf",
     "API key exposed in the page, no row-level security, IDOR by changing one number: three real holes to check in your own app."),
    ("11 free Anthropic courses for the hottest AI job", "Dg9Y66ZNMdp",
     "Forward Deployed Engineer: $200-300k roles, and Anthropic is putting $100M into training 10,000 of them."),
]

CATEGORY_ORDER = [
    "AI & agents",
    "Coding & agent tooling",
    "Free models, tokens & compute",
    "Business & money",
    "Productivity",
    "Game development",
    "Security & privacy",
    "Certificates & free learning",
    "Learning & career",
]

TOP_CATEGORIES = {
    "DhCV7qsuRCh": ("Free models, tokens & compute", "AI & agents"),
    "DhDRFkboP5D": ("AI & agents", "Coding & agent tooling"),
    "Dg-UofmIUpS": ("Free models, tokens & compute", "Coding & agent tooling"),
    "DhA4F5es_9k": ("Coding & agent tooling",),
    "Dg-Y2g9hRDi": ("Coding & agent tooling", "Productivity"),
    "Dg3h1OvOj5Q": ("AI & agents", "Coding & agent tooling"),
    "Dg9169yoAWV": ("Business & money", "Coding & agent tooling"),
    "DhEB0vlO1Bb": ("Business & money", "Free models, tokens & compute"),
    "DhGYXjDCXws": ("Free models, tokens & compute", "AI & agents"),
    "Dg4GwupvqeP": ("Free models, tokens & compute",),
    "DdkERWoS28n": ("Security & privacy", "Coding & agent tooling"),
    "DgvA0ShsZxl": ("Certificates & free learning",),
    "DgyZN5nonPn": ("Free models, tokens & compute", "Coding & agent tooling"),
    "DgnLuDdqKYx": ("Coding & agent tooling", "Security & privacy"),
    "Dgvvi5Txj8U": ("Coding & agent tooling", "AI & agents"),
    "Dgr_Px8B1Ga": ("Coding & agent tooling", "AI & agents"),
    "DgkWfsxOCfk": ("Coding & agent tooling",),
    "Dgqt7oks1p8": ("AI & agents", "Productivity"),
    "Dgs7OnEBCWQ": ("Coding & agent tooling", "AI & agents"),
    "Dgm3PAisxpX": ("Coding & agent tooling", "Certificates & free learning"),
    "DgtgpAKN47A": ("Free models, tokens & compute",),
    "Dgn1gskPz90": ("Certificates & free learning",),
    "DgnGWq6A2AF": ("Coding & agent tooling",),
    "DgtmbIqhhPO": ("AI & agents", "Productivity"),
    "Dgg1f6xoDT_": ("Free models, tokens & compute", "Coding & agent tooling"),
    "Dgcc5bDInnl": ("Coding & agent tooling", "Free models, tokens & compute"),
    "DgZw7iAI3kb": ("Coding & agent tooling", "AI & agents"),
    "DgedENBIaW7": ("Coding & agent tooling", "Free models, tokens & compute"),
    "DghugVGqtzn": ("AI & agents", "Coding & agent tooling"),
    "Dgi8oBkoBG4": ("Coding & agent tooling",),
    "DgeZA9os5HN": ("Game development", "Coding & agent tooling"),
    "Dgh_sMDBlB7": ("Free models, tokens & compute", "Coding & agent tooling"),
    "Dg-IFAHT8XT": ("Game development", "Coding & agent tooling"),
    "DgXhF75AfUu": ("AI & agents", "Coding & agent tooling"),
    "DgZ3_EuxlzE": ("Free models, tokens & compute",),
    "DgVi2ZzIoc7": ("Free models, tokens & compute",),
    "DhHhOb5SAtl": ("Coding & agent tooling", "AI & agents"),
    "Dg5gpBPT869": ("Coding & agent tooling",),
    "DhHYfxhITQf": ("Security & privacy", "Coding & agent tooling"),
    "Dg9Y66ZNMdp": ("Certificates & free learning",),
}

THEMES = [
    ("Free models, tokens & compute", [
        ("$500 in free cloud credits", "DhD8ykxs1kv",
         "AWS and GCP credits covering Claude, Gemini and other top models for six months."),
        ("Uncensored local AI in one command", "Dg2ty7Nuqsy",
         "Checks your GPU and RAM, picks the strongest model that fits, installs and runs offline."),
        ("A free 96 GB GPU hiding in your Gemini plan", "Dg2vGyIv-8Y",
         "Google Colab ships Nvidia GPUs up to 96 GB at no extra cost; plug it into Claude via the Colab MCP."),
        ("Local-AI mythbusters", "Dg3XfRlPm_5",
         "MoE models on modest hardware, what 16/32 GB really buys you, and why local is not automatically private."),
        ("Abliterated models in LM Studio, step by step", "DgtDcH5Bqtm",
         "How to load and run an unrestricted local model and choose context length for your hardware."),
        ("OpenUltron: a free local Jarvis", "Dg9nmC6SMEV",
         "Voice-controlled desktop assistant built on Stanford's Jarvis framework, works offline, no subscription."),
        ("Qwen4 on your Mac with Strata", "Dgqs3dNJmzv",
         "Load a quantized abliterated Qwen 4 35B-A3B on a 32 GB laptop and run it locally."),
        ("Qwen4 35B on an iPhone, fully offline", "DgoSVmYtFjQ",
         "Atomic Chat runs a 35B model on-device with no internet and no cloud."),
        ("Train your own model for under 50 cents", "DgzN3YjCLvu",
         "Five free repos, including OpenClaude (Claude Code UI on any model) and Invidious (ad-free YouTube)."),
        ("OpenSet LLM: a 27B model on CPU with 8 GB RAM", "DgRWVsCBDpe",
         "MIT engine for Linux/WSL2, OpenAI-compatible: 17-20 tok/s claimed on a plain CPU."),
        ("Huge local models without 500 GB of RAM", "DgV9pAGRs8q",
         "How MoE models and expert offloading let frontier-ish models run on normal hardware."),
        ("Malicious GGUF models found on Hugging Face", "DgVA82hBgxN",
         "Rigged models hid PowerShell in their chat template; check model files before running them."),
        ("Lock down your local AI", "DgTGsEHyYSd",
         "You are the vendor now: bind Ollama to localhost and add a reverse proxy with auth."),
    ]),
    ("Coding & agent tooling", [
        ("A browser built for AI agents", "DhFrKvaCv0E",
         "Fresh fingerprint per session, hides like a human, 10 pages in the time Chrome loads one. 40k stars."),
        ("The \u201cdelusional\u201d prompt skill", "DhDq3PszDoQ",
         "Free Claude Code skill: asks for 100x, adds invariants and a proof requirement before it runs."),
        ("Does the delusional trick actually work?", "DgwJk9zvRnI",
         "Measured: same slow function, three prompt styles, three runs each. Evidence rather than hype."),
        ("FreeHand coding agent", "Dg30SrzBE-b",
         "Open-source terminal agent that gives the model one terminal tool and lets it plan its own steps."),
        ("FreeFull computer-use agent", "Dg-qYcDNBR1",
         "Free open-source alternative to Skydive: your existing AI subscription drives your computer by voice."),
        ("A free Figma alternative for AI design", "Dg_JIvSBtQI",
         "Real HTML/CSS on canvas, no MCP call limits, and about nine times fewer tokens than Figma."),
        ("13 MCP projects for 3D modeling agents", "DguWteXu9t6",
         "Forma, mesh cleanup, rigging and rendering without ever opening Blender."),
        ("Claude web-design skills", "DgsdT4dtrJt",
         "Give Claude a designer skill, an animator skill and a library of prebuilt animations first."),
        ("Design tips for AI-built sites", "Dg-j_1Mur5d",
         "Emil Kowalski's skill, reference images of sites you love, and the Canvas UI wireframe prompt."),
        ("Three sites for vibe coders", "DhEBguJAJxU",
         "Superhero hero-section templates, Watermelon UI micro-interactions, Design Spells details."),
        ("Fastest-growing GitHub repos this week", "Dg-L0_0Bus0",
         "Basalt, Decepticon, Langbot, Open UI and Strata, with what each one does."),
        ("Four free tools that fix AI-made games", "Dg3ehgLxKPz",
         "Godot AI, GLSL shaders, Blender MCP tooling, and an engine Claude can play-test itself."),
        ("Game-Anything", "DgxuPLuNCBP",
         "Turns any topic into a browser learning game, built by your AI coding assistant."),
        ("RAG learning order that actually works", "DgxuwVOIl8a",
         "Claude's RAG cookbook, Anthropic contextual retrieval, RAG-techniques notebooks, then context recall."),
        ("Anthropic's 13-step agent playbook", "DgtqmAaR1J3",
         "Why agents stall in production: permissions, moving goalposts, late security reviews, and which steps matter first."),
        ("$0 Reel engine with Google Antigravity", "DgsLu6nR_rK",
         "Four free tools (HyperFrames, ffmpeg, Whisper, edge-TTS) plus a style sheet copied from Reels you already love."),
        ("5 best free GitHub repos for developers", "DgpvWDgCfjk",
         "Developer Roadmap, Public APIs (2,000+), free-for-dev and more, all free."),
        ("Nginx Ultimate Bad Bot Blocker", "DgodgaUBzby",
         "Blocks 699 bad user-agents and 7,116 spam referrers before they reach your server."),
        ("Become an AI-native engineer", "DgowO12oLvY",
         "PRD first, then Spec Kit style specs, then let agents implement and verify."),
        ("Vercel's 3D UI library", "DgKjUBNTSm6",
         "Copy-paste interactive 3D components, shader effects and premium visuals for websites."),
        ("19 motion-design terms to steal", "DgtLoz2p3c7",
         "Rolling numbers, staggering, shared element transitions, rubber banding, Fitts's law and more."),
        ("3 rules for better agents, from Lauren Tan", "DgKylXCoQKD",
         "Lessons from a team shipping 3,000+ PRs a month with about 0.5% reverted."),
        ("Production RAG vs basic RAG", "Dga8JhzS3Rm",
         "Hybrid search, re-ranking, query rewriting and retrieval-quality measurement before trusting answers."),
        ("7 repos that fix your coding agent", "DgY9I6Lp9Ui",
         "Codebase mapping, memory and specialist work, so the agent stops re-exploring every task."),
        ("100x Engineer Skill", "DgdxHJNsSA9",
         "Checks each small block formally, then the whole, with a second model reviewing the result."),
        ("Elephant-goldfish: fresh-eyes reviewer", "DgaVTKuBqCI",
         "Reviewer agents with zero memory of your chat catch the blind spots your own agent rationalizes away."),
        ("Name the design style, get the design", "Dga6zh3T535",
         "Future Medieval, micrographics, blotch: the vocabulary that makes AI produce the look you mean."),
        ("Nested corner radius, the right math", "DgVq7kDSK1N",
         "Inner radius equals outer radius minus padding, plus the details most people miss."),
        ("20 things to tell Claude so Google finds your app", "DgWsSeuS0Vq",
         "Titles, meta descriptions, sitemap, robots, SSR, speed, structured data and Search Console."),
        ("7 open-source app tools", "DgeyHnfhJS4",
         "Open-source replacements for hosting, auth, analytics, error tracking, UI design and docs."),
    ]),
    ("Business & money", [
        ("34 Wall Street research skills for AI agents", "DhAzje5A1nH",
         "AQR, Bridgewater and WorldQuant methodology, position sizing and vol tracking as open skills."),
        ("Sell AI as a service, not as a tool", "DgyhN1cRPZt",
         "Small businesses want the outcome done for them, not another dashboard to manage."),
        ("11 free founder skills for Claude", "Dgz-UDrBPIK",
         "Board of directors, marketing director, CFO, competitor scout and a 100-customer AI panel."),
        ("What \u201cyour own AI\u201d for a business really takes", "Dg8VnkIRDKN",
         "A model behind a system prompt is not enough: without your documents it will confidently invent answers."),
        ("6 things app founders must know", "DgoSOOjh_ym",
         "Don't chase original ideas, build for problems you understand, and four more lessons from a solo founder."),
        ("Founder vesting, cliff and good/bad leaver", "DgkO8tXxlqy",
         "What to write on day one so a co-founder who leaves early doesn't keep half your company. In Arabic."),
        ("Sell it on paper before you build it", "Dgsb-EcInax",
         "Start from customer experience, pricing and unit economics, then build. In Arabic."),
        ("Dossier: the free job-hunt repo", "DhFg9rJg5Bf",
         "Builds a profile from your resume, pulls jobs from LinkedIn/Indeed/YC, tracks applications and rewrites your resume per posting."),
        ("$100k freelancing in a month: 3 moves", "DhEcuxqRz9x",
         "Stop trying to be impressive: case studies, one niche and protecting the client's name, not more networking."),
        ("A trading terminal lesson: one number flips 7 of 16 signals", "DhGWecHgr0f",
         "Python and a free repo pull market data and test 16 funds; changing the lookback reversed 7 signals. Check settings before trusting a signal."),
        ("Turn Claude into a small-business money system", "DhHrP5VAEFj",
         "Build $200 websites for shops without one, or run Google Maps pages for 20 shops at $250 each. Claude finds and writes to owners."),
        ("AI companies hiring right now", "DhExy0rhP2x",
         "OpenAI's Open Works (up to $8k a month teaching shops AI), Claude Corps (year-long, $85k), and more, some without a degree."),
    ]),
    ("Learning & career", [
        ("7 free AI agent certificates", "DgyqVWqoH5A",
         "Hugging Face agents course, n8n, Anthropic, Databricks, MongoDB and more, one a day for a week."),
        ("Five free AI videos worth watching", "DhGpOr-sYAW",
         "Karpathy's LLM intro, a Claude Code course, a visual chatbot explainer and more, in order."),
        ("Free course list", "Dg_Jt1GAe6B",
         "CS50, fast.ai, DeepLearning.AI, Anthropic Academy, OpenAI Academy, MIT OCW, Full Stack Open and others."),
        ("How to become an AI engineer", "Dg5x8UEAXUy",
         "A five-step path: Python fundamentals, LLMs plus RAG, evaluation, projects and internships."),
        ("How to keep up with AI without burning out", "DhCZ3VSz37_",
         "Start with beginner channels, then move to Tech Twitter and the people actually building."),
        ("Karpathy's free Stanford AI lecture", "Dgd6fSqA-Ek",
         "One hour on models, prompts, agents, loops and graphs, better than most university courses."),
        ("AWS explained in 60 seconds", "Dgnlwz6yWQb",
         "S3 for a website, CloudFront for global speed, API Gateway + Lambda for serverless, DynamoDB to scale, CloudWatch to monitor."),
        ("DataCamp's free AI engineer track", "Dgl2qqHOKyQ",
         "A 29-hour associate AI engineer path with 47k+ people enrolled."),
        ("Forward deployed engineer: the new hot job", "DgsrZw2BKpz",
         "Job ads up 1,000%+, about $195k advertised, and seven free Anthropic courses at academy.claude.com."),
        ("6 free resources to learn AI agents, in order", "DgaFawENoD2",
         "Stanford CS329Z, Anthropic's Building Effective Agents, Hugging Face Agents Course and more."),
        ("11 certificates in 11 hours", "DgaTRjcu9ed",
         "Anthropic Claude Code, NVIDIA, Google, IBM, Microsoft, AWS, Salesforce and more, about an hour each."),
        ("4 cybersecurity resources", "Dgcf1RYxq8s",
         "Harvard's course, a 15-hour hacking course, browser-based machines and SOC analyst training."),
        ("5 AI engineering tasks to test yourself", "DgfrgqYzeOE",
         "Backend model calls, cited RAG, agent failure handling, evals and deployment."),
    ]),
    ("Game development", [
        ("10 free repos for games with Claude + Godot", "DgUIFs5oA45",
         "Jolt physics, Terrain3D, FXeer particles and more, pasted straight into Claude Code."),
        ("Jolt Physics, the Horizon engine, free", "Dgm8mFYgHZO",
         "The physics engine behind Forbidden West, already built into Godot for 3D games."),
        ("Horizon: Minecraft Java rewritten in Rust", "DgS_4s2BK8s",
         "281 differential harnesses prove parity, and AI agents can play it by reading the game as JSON."),
    ]),
    ("Security & privacy", [
        ("Securing AI itself: a 6-step path", "DhGoBjFzleD",
         "LLMs, web security, OWASP LLM Top 10, legal breaking, and where AI-security jobs are."),
        ("How to actually learn hacking", "DgfjzHZPhdb",
         "Networking first, Packet Tracer, then CTFs and foundations instead of flashy tools."),
        ("Claude BugHunter published its own security warnings", "DgbA_HthR40",
         "A 28.7k-star hacking kit rated 8.8: a tested site can hide a command in a form address and run it on your machine."),
        ("RTEX: a multi-agent pentest framework", "DgY7In7uec3",
         "Planner plus worker agents run real hacking tools in parallel; the FBI has warned about its misuse."),
        ("FBI-wishlist privacy repos", "Dgp67sUwi78",
         "MVT spyware scanning, Mullvad VPN, OnionShare over Tor and more."),
        ("USB2Shell: a kernel CVE during USB enumeration", "DgaV019vVBa",
         "Memory corruption in the Linux SCSI layer triggered by plugging in a rogue USB device; patch your kernel."),
    ]),
    ("Certificates & free learning", [
        ("AI certification tier list", "DhGMVUqzTmY",
         "S-tier to D-tier across Google, Microsoft, AWS, GitHub and Anthropic based on rigor and career relevance."),
        ("3 certificates that beat a degree on your CV", "Dg-zZkvt3Kd",
         "Microsoft + LinkedIn generative AI, IBM SkillsBuild, and Harvard's CS50 AI (free certificate at 70%+)."),
        ("10 free AI courses (Arabic-friendly)", "DhGTFUGoTN8",
         "Google, Amazon, Microsoft and Anthropic courses, free; at least one comes with Arabic subtitles."),
    ]),
]


FACTCHECK = [
    ("Awesome Free AI APIs", "VERIFIED", "DhCV7qsuRCh",
     "RitOnchain/awesome-free-ai-apis exists; 89 providers, 458 routes and 82 no-card match the repo."),
    ("gstack", "VERIFIED", "DhDRFkboP5D",
     "garrytan/gstack is real and MIT-licensed, by the YC CEO. Star count not re-checked."),
    ("Open Generative AI", "PARTLY", "Dg-UofmIUpS",
     "The app is real and MIT, but cloud generations are billed through Muapi; only local models are free."),
    ("GitHub Spec Kit", "VERIFIED", "DhA4F5es_9k",
     "github/spec-kit is real: about 156k stars, MIT (the Reel said 150k)."),
    ("fastsh", "PARTLY", "Dg-Y2g9hRDi",
     "Real and MIT, but \u201chalf the tokens\u201d is unsupported: its own benchmark shows API cost -48% on one task; an independent test found it 16% slower overall."),
    ("NVIDIA SkillSpector", "VERIFIED", "DdkERWoS28n",
     "NVIDIA/skillspector is real: Apache-2.0, ~28k stars, scans repos and skills before install."),
    ("Google free backend", "PARTLY", "DgyZN5nonPn",
     "Firebase Spark quotas are real (50k auth users, 1 GiB Firestore, 50k reads/day), but Cloud Functions and Cloud Storage need Blaze."),
    ("Oracle Always Free", "VERIFIED", "DhEB0vlO1Bb",
     "The ARM box is 2 OCPU / 12 GB since June 2026 (the Reel's 12 GB is right); Resend, Cloudflare and Neon have free tiers."),
    ("Basalt + Qwen4", "VERIFIED", "DgtgpAKN47A",
     "jesdga95/basalt is real (MIT, Blackwell inference); measured tok/s depends on model and card."),
    ("Hallmark", "VERIFIED", "DgkWfsxOCfk",
     "Nutlope/hallmark is real: Together AI, MIT, ~65k stars, 50 themes."),
    ("HyperFrames", "VERIFIED", "Dgr_Px8B1Ga",
     "heygen-com/hyperframes is real: Apache-2.0, ~110k stars now (97k in the Reel)."),
    ("youtube-to-agent", "VERIFIED", "Dgqt7oks1p8",
     "JensHeitmann/youtube-to-agent is real and MIT."),
    ("Obsidian second brain", "VERIFIED", "DgtmbIqhhPO",
     "kepano/kepano-obsidian is real (MIT, ~6.2k stars); obsidianmd/obsidian-skills exists."),
    ("Anthropic AI Fluency", "PARTLY", "DgvA0ShsZxl",
     "The course is free with a completion badge, but it is not a proctored certification."),
    ("GitHub free plan", "VERIFIED", "Dgg1f6xoDT_",
     "Actions, Codespaces, Pages, CodeQL, Dependabot and Packages are real free-plan features; Copilot Free has monthly limits."),
    ("Public APIs", "VERIFIED", "Dgcc5bDInnl",
     "public-apis is real: ~505k stars, 2,639 listed APIs and 1,284 needing no key."),
    ("Granite Docling V2", "VERIFIED", "DghugVGqtzn",
     "IBM released 500M and 2B Apache-2.0 models outputting DocLang; independent reviews note weaker tables and formulas."),
    ("OpenSet LLM", "VERIFIED", "DgRWVsCBDpe",
     "opensetlabs/openset-llm is real (MIT); the 8 GB memory claim held in independent tests, the speed claim did not."),
    ("Obscura", "VERIFIED", "DgXhF75AfUu",
     "h4ckf0r0day/obscura is real: Apache-2.0 Rust headless browser for agents, ~28k stars."),
]


class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        canvas.Canvas.__init__(self, *args, **kwargs)
        self._saved = []

    def showPage(self):
        self._saved.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        pages = len(self._saved)
        for state in self._saved:
            self.__dict__.update(state)
            self._draw_footer(pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def _draw_footer(self, pages):
        width, _ = A4
        self.saveState()
        self.setStrokeColor(LINE)
        self.setLineWidth(0.5)
        self.line(20 * mm, 15 * mm, width - 20 * mm, 15 * mm)
        self.setFillColor(MUTED)
        self.setFont("Helvetica", 7.5)
        self.drawString(20 * mm, 11 * mm, "Saved Reels Research Digest  \u00b7  @slvx.f  \u00b7  generated locally from 279 saved Reels")
        self.drawRightString(width - 20 * mm, 11 * mm, f"Page {self._pageNumber} of {pages}")
        self.restoreState()


def styles():
    return {
        "title": ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=21, leading=24, textColor=colors.white),
        "subtitle": ParagraphStyle("subtitle", fontName="Helvetica", fontSize=9.5, leading=13, textColor=colors.HexColor("#D7E1EA")),
        "meta": ParagraphStyle("meta", fontName="Helvetica", fontSize=8, leading=11, textColor=colors.HexColor("#9FB3C4")),
        "section": ParagraphStyle("section", fontName="Helvetica-Bold", fontSize=12, leading=15, textColor=NAVY, spaceBefore=2, spaceAfter=2),
        "rank": ParagraphStyle("rank", fontName="Helvetica-Bold", fontSize=15, leading=17, textColor=TEAL),
        "item_title": ParagraphStyle("item_title", fontName="Helvetica-Bold", fontSize=10, leading=12.5, textColor=INK, spaceAfter=1),
        "item_body": ParagraphStyle("item_body", fontName="Helvetica", fontSize=8.6, leading=11.6, textColor=colors.HexColor("#3F4A54"), spaceAfter=1.5),
        "item_link": ParagraphStyle("item_link", fontName="Helvetica", fontSize=8, leading=10, textColor=TEAL),
        "theme": ParagraphStyle("theme", fontName="Helvetica-Bold", fontSize=9.3, leading=12, textColor=NAVY, spaceBefore=7, spaceAfter=2),
        "bullet": ParagraphStyle("bullet", fontName="Helvetica", fontSize=8.5, leading=11.4, textColor=colors.HexColor("#3F4A54"), leftIndent=8, bulletIndent=0, spaceAfter=3),
        "note": ParagraphStyle("note", fontName="Helvetica-Oblique", fontSize=7.8, leading=10.5, textColor=MUTED),
    }


def header(S):
    band = Table(
        [[Paragraph("Saved Reels Research Digest", S["title"])],
         [Paragraph("Top useful finds from your Instagram saves \u00b7 @slvx.f", S["subtitle"])],
         [Paragraph("279 Reels analyzed locally \u00b7 December 19, 2026 \u00b7 every link opens the original Reel", S["meta"])]],
        colWidths=[170 * mm],
        style=TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), NAVY),
            ("LEFTPADDING", (0, 0), (-1, -1), 14),
            ("RIGHTPADDING", (0, 0), (-1, -1), 14),
            ("TOPPADDING", (0, 0), (0, 0), 16),
            ("BOTTOMPADDING", (0, -1), (-1, -1), 14),
            ("TOPPADDING", (0, 1), (-1, -1), 3),
        ]),
    )
    return [band, Spacer(1, 3), HRFlowable(width="100%", thickness=1.6, color=TEAL), Spacer(1, 10)]


def section(title, S):
    return [Paragraph(title, S["section"]), HRFlowable(width="100%", thickness=0.6, color=LINE), Spacer(1, 5)]


def top_item(index, title, code, desc, S):
    link = f'https://instagram.com/reel/{code}'
    body = [
        Paragraph(title, S["item_title"]),
        Paragraph(desc, S["item_body"]),
    ]
    if TOP_CATEGORIES.get(code):
        body.append(Paragraph(" \u00b7 ".join(TOP_CATEGORIES[code]), S["item_link"]))
    body.append(Paragraph(f'<link href="{link}" color="#0E7490">instagram.com/reel/{code}</link>', S["item_link"]))
    row = Table(
        [[Paragraph(f"{index:02d}", S["rank"]), body]],
        colWidths=[12 * mm, 158 * mm],
        style=TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ("TOPPADDING", (0, 0), (-1, -1), 2),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ]),
    )
    return KeepTogether([row, HRFlowable(width="100%", thickness=0.4, color=LINE), Spacer(1, 4)])


def bullet(title, code, desc, S):
    link = f'https://instagram.com/reel/{code}'
    text = (
        f"<b>{title}</b> \u00b7 "
        f'<link href="{link}" color="#0E7490">{code}</link><br/>'
        f'<font size="8.2" color="#4B5563">{desc}</font>'
    )
    return Paragraph(text, S["bullet"], bulletText="\u2022")


def fact(title, status, code, note, S):
    link = f'https://instagram.com/reel/{code}'
    color = "#0E7490" if status == "VERIFIED" else "#B45309"
    text = (
        f"<b>{title}</b> <font color=\"{color}\" size=\"7.5\">{status}</font> \u00b7 "
        f'<link href="{link}" color="#0E7490">{code}</link><br/>'
        f'<font size="8.2" color="#4B5563">{note}</font>'
    )
    return Paragraph(text, S["bullet"], bulletText="\u2022")


def build():
    S = styles()
    story = header(S)
    story += section("Top picks", S)
    for i, (title, code, desc) in enumerate(TOP, 1):
        story.append(top_item(i, title, code, desc, S))

    story += [Spacer(1, 8)] + section("Top picks from older saves", S)
    for i, (title, code, desc) in enumerate(TOP_OLDER, len(TOP) + 1):
        story.append(top_item(i, title, code, desc, S))

    story += [Spacer(1, 8)] + section("Top picks from deeper saves", S)
    for i, (title, code, desc) in enumerate(TOP3, len(TOP) + len(TOP_OLDER) + 1):
        story.append(top_item(i, title, code, desc, S))

    story += [Spacer(1, 8)] + section("More by theme", S)
    for theme, items in THEMES:
        story.append(Paragraph(theme, S["theme"]))
        for title, code, desc in items:
            story.append(bullet(title, code, desc, S))

    story += [Spacer(1, 8)] + section("Top picks by category", S)
    ranked_tops = [
        (rank_index, title, code)
        for rank_index, (title, code, _desc) in enumerate(TOP + TOP_OLDER + TOP3, 1)
    ]
    for category in CATEGORY_ORDER:
        members = [row for row in ranked_tops if category in TOP_CATEGORIES.get(row[2], ())]
        if not members:
            continue
        story.append(Paragraph(category, S["theme"]))
        for rank_index, title, code in members:
            story.append(Paragraph(
                f'<b>{rank_index:02d}</b> {escape(title)} \u00b7 '
                f'<link href="https://instagram.com/reel/{code}" color="#0E7490">{code}</link>',
                S["bullet"],
                bulletText="\u2022",
            ))

    story += [Spacer(1, 8)] + section("Fact check", S)
    for title, status, code, note in FACTCHECK:
        story.append(fact(title, status, code, note, S))

    story += [Spacer(1, 12), HRFlowable(width="100%", thickness=0.5, color=LINE), Spacer(1, 4),
              Paragraph("Method: your saved Reels were collected with your own authorized session, transcribed locally with Whisper, "
                        "and ranked by theme fit and actionability. Tool names come from the Reels themselves, so verify any repo "
                        "before installing it. No credentials or session data is included in this document.", S["note"])]

    doc = BaseDocTemplate(
        OUT, pagesize=A4,
        leftMargin=20 * mm, rightMargin=20 * mm, topMargin=16 * mm, bottomMargin=20 * mm,
        title="Saved Reels Research Digest", author="slvx.f",
    )
    frame = Frame(20 * mm, 20 * mm, A4[0] - 40 * mm, A4[1] - 36 * mm, id="main")
    doc.addPageTemplates([PageTemplate(id="page", frames=[frame])])
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    build()
