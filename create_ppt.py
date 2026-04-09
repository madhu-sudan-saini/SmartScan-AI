from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)

# ── Color Palette ──────────────────────────────────────────
BG_DARK    = RGBColor(0x0F, 0x17, 0x2A)   # deep navy
ACCENT     = RGBColor(0x38, 0xBD, 0xF8)   # sky blue
ACCENT2    = RGBColor(0x34, 0xD3, 0x99)   # emerald
ACCENT3    = RGBColor(0xFB, 0xBF, 0x24)   # amber
WHITE      = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xCB, 0xD5, 0xE1)
CARD_BG    = RGBColor(0x1E, 0x29, 0x3B)   # slate-800
CARD2_BG   = RGBColor(0x0E, 0x7A, 0x90)   # teal card

def blank_slide(prs):
    blank_layout = prs.slide_layouts[6]
    return prs.slides.add_slide(blank_layout)

def set_bg(slide, color=BG_DARK):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_rect(slide, l, t, w, h, color, alpha=None):
    shape = slide.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape

def add_text(slide, text, l, t, w, h, size=18, bold=False, color=WHITE,
             align=PP_ALIGN.LEFT, wrap=True, italic=False):
    txBox = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = txBox.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return txBox

def add_bullet_box(slide, title, bullets, l, t, w, h,
                   title_color=ACCENT, bullet_color=LIGHT_GRAY,
                   bg_color=CARD_BG, icon="▸"):
    add_rect(slide, l, t, w, h, bg_color)
    add_text(slide, title, l+0.15, t+0.12, w-0.3, 0.4,
             size=14, bold=True, color=title_color)
    for i, b in enumerate(bullets):
        add_text(slide, f"{icon} {b}", l+0.15, t+0.55+i*0.38, w-0.3, 0.38,
                 size=11, color=bullet_color)

# ══════════════════════════════════════════════════════════════════
# SLIDE 1 — Title
# ══════════════════════════════════════════════════════════════════
sl = blank_slide(prs)
set_bg(sl)

# top accent bar
add_rect(sl, 0, 0, 13.33, 0.08, ACCENT)

# big gradient-feel side panel
add_rect(sl, 0, 0.08, 4.5, 7.42, CARD_BG)

# decorative circles (fake)
add_rect(sl, 0.3, 1.2, 3.5, 3.5, RGBColor(0x1C,0x35,0x50))

add_text(sl, "📷", 1.4, 1.8, 1.8, 1.8, size=72, align=PP_ALIGN.CENTER)

add_text(sl, "VisionScan AI", 4.8, 1.5, 8.0, 1.2,
         size=44, bold=True, color=WHITE)
add_text(sl, "Smart Object & Food Scanner", 4.8, 2.7, 8.0, 0.6,
         size=22, color=ACCENT, italic=True)

add_rect(sl, 4.8, 3.45, 8.0, 0.04, ACCENT2)

add_text(sl, "Point your camera at anything — get instant AI-powered\n"
             "identification, nutrition info, product details & pricing.",
         4.8, 3.6, 8.0, 1.0, size=16, color=LIGHT_GRAY)

add_text(sl, "Platform: Native Android  |  Language: Kotlin  |  AI: GPT-4o Vision",
         4.8, 5.0, 8.0, 0.5, size=13, color=ACCENT2)

add_text(sl, "B.Tech Final Year Project  —  2024-25",
         4.8, 5.6, 8.0, 0.4, size=12, color=LIGHT_GRAY, italic=True)

add_rect(sl, 0, 7.42, 13.33, 0.08, ACCENT2)

# ══════════════════════════════════════════════════════════════════
# SLIDE 2 — Project Overview
# ══════════════════════════════════════════════════════════════════
sl = blank_slide(prs)
set_bg(sl)
add_rect(sl, 0, 0, 13.33, 0.08, ACCENT)
add_text(sl, "Project Overview", 0.4, 0.15, 12, 0.6, size=28, bold=True, color=WHITE)
add_rect(sl, 0.4, 0.82, 3.0, 0.04, ACCENT)

# 3 overview cards
cards = [
    ("🎯  What It Does", [
        "Scan any real-world object with camera",
        "AI identifies object instantly",
        "Shows nutrition for food items",
        "Shows features & price for other objects",
        "Works on any Android phone (API 26+)"
    ], ACCENT),
    ("🔄  How It Works", [
        "User opens app → taps Scan",
        "CameraX captures live preview",
        "User taps capture button",
        "Image sent to OpenAI GPT-4o Vision",
        "Result shown with details & emoji"
    ], ACCENT2),
    ("🌍  Scope", [
        "Fruits & Vegetables → Nutrition",
        "Electronics → Specs & Price",
        "Tools, Books, Vehicles, Footwear",
        "Any object AI can recognize",
        "Prices shown in Indian Rupees (INR)"
    ], ACCENT3),
]
for i, (title, bullets, col) in enumerate(cards):
    add_bullet_box(sl, title, bullets, 0.35+i*4.32, 1.1, 4.1, 5.8,
                   title_color=col)

# ══════════════════════════════════════════════════════════════════
# SLIDE 3 — Tech Stack
# ══════════════════════════════════════════════════════════════════
sl = blank_slide(prs)
set_bg(sl)
add_rect(sl, 0, 0, 13.33, 0.08, ACCENT2)
add_text(sl, "Tech Stack", 0.4, 0.15, 12, 0.6, size=28, bold=True, color=WHITE)
add_rect(sl, 0.4, 0.82, 2.5, 0.04, ACCENT2)

stack = [
    ("Kotlin 1.9", "Primary programming language for Android", "🔵"),
    ("Android SDK 34", "Target platform (Android 14, min API 26)", "🤖"),
    ("CameraX", "Camera preview, capture, flash & flip", "📷"),
    ("OkHttp 4.12", "HTTP client to call OpenAI REST API", "🌐"),
    ("Gson 2.10", "Serialize requests & parse JSON responses", "📦"),
    ("Coroutines 1.7", "Non-blocking async API calls on background thread", "⚡"),
    ("Glide 4.16", "Efficient image loading & caching in UI", "🖼️"),
    ("ViewBinding", "Type-safe access to all XML layout views", "🔗"),
    ("Material Design", "Cards, buttons, bottom sheets, typography", "🎨"),
    ("GPT-4o Vision API", "AI model that identifies objects from images", "🧠"),
]

cols = [stack[:5], stack[5:]]
for ci, col_items in enumerate(cols):
    for ri, (name, desc, icon) in enumerate(col_items):
        lx = 0.3 + ci * 6.5
        ty = 1.1 + ri * 1.2
        add_rect(sl, lx, ty, 6.2, 1.05, CARD_BG)
        add_text(sl, f"{icon}  {name}", lx+0.15, ty+0.08, 2.8, 0.4,
                 size=13, bold=True, color=ACCENT)
        add_text(sl, desc, lx+0.15, ty+0.52, 5.9, 0.45, size=11, color=LIGHT_GRAY)

# ══════════════════════════════════════════════════════════════════
# SLIDE 4 — App Flow (How Tools Work Together)
# ══════════════════════════════════════════════════════════════════
sl = blank_slide(prs)
set_bg(sl)
add_rect(sl, 0, 0, 13.33, 0.08, ACCENT3)
add_text(sl, "App Flow — How Everything Works Together", 0.4, 0.15, 12.5, 0.6,
         size=26, bold=True, color=WHITE)
add_rect(sl, 0.4, 0.82, 5.0, 0.04, ACCENT3)

steps = [
    ("1", "MainActivity", "User taps SCAN button.\nEntry animation plays (ViewBinding + Animator).", ACCENT),
    ("2", "CameraActivity", "CameraX starts live preview.\nFlash, flip camera controls available.", ACCENT2),
    ("3", "Capture Photo", "User taps capture → CameraX saves JPEG.\nShutter flash animation shown.", ACCENT3),
    ("4", "AIService", "Image converted to Base64.\nOkHttp sends POST to OpenAI GPT-4o API.", RGBColor(0xA7,0x8B,0xFA)),
    ("5", "GPT-4o Vision", "AI returns JSON: name, emoji,\nisFood flag, confidence, category.", RGBColor(0xFB,0x92,0x3C)),
    ("6", "ResultActivity", "Food → Nutrition + Price shown.\nObject → Features, Uses, Price shown.", ACCENT2),
]

for i, (num, title, desc, col) in enumerate(steps):
    row = i // 3
    col_i = i % 3
    lx = 0.3 + col_i * 4.32
    ty = 1.1 + row * 2.9

    add_rect(sl, lx, ty, 4.1, 2.6, CARD_BG)
    # number circle (fake with small rect)
    add_rect(sl, lx+0.15, ty+0.12, 0.5, 0.5, col)
    add_text(sl, num, lx+0.18, ty+0.1, 0.45, 0.5,
             size=16, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_text(sl, title, lx+0.75, ty+0.14, 3.2, 0.45, size=14, bold=True, color=col)
    add_text(sl, desc, lx+0.15, ty+0.72, 3.8, 1.6, size=11, color=LIGHT_GRAY)

    # arrow between steps in same row
    if col_i < 2 and i < 5:
        add_text(sl, "→", lx+4.1, ty+1.05, 0.3, 0.5, size=18, bold=True, color=ACCENT3)

# ══════════════════════════════════════════════════════════════════
# SLIDE 5 — Tool Deep-Dive: CameraX
# ══════════════════════════════════════════════════════════════════
sl = blank_slide(prs)
set_bg(sl)
add_rect(sl, 0, 0, 13.33, 0.08, ACCENT)
add_text(sl, "Tool Deep-Dive: CameraX", 0.4, 0.15, 12, 0.6, size=28, bold=True, color=WHITE)
add_rect(sl, 0.4, 0.82, 3.0, 0.04, ACCENT)

add_text(sl, "📷", 0.5, 1.1, 1.5, 1.5, size=60, align=PP_ALIGN.CENTER)
add_text(sl, "androidx.camera  •  v1.3.1",
         0.4, 2.6, 3.5, 0.4, size=12, color=ACCENT2, italic=True)

info = [
    ("What is CameraX?",
     "CameraX is Jetpack's camera library that abstracts\n"
     "Camera2 complexity. It handles lifecycle, permissions,\n"
     "and device compatibility automatically.",
     ACCENT),
    ("How We Use It",
     "• camera-camera2  →  low-level hardware access\n"
     "• camera-lifecycle  →  auto start/stop with Activity\n"
     "• camera-view (PreviewView)  →  live viewfinder in XML",
     ACCENT2),
    ("Key Operations",
     "• ProcessCameraProvider.getInstance()  →  bind camera\n"
     "• ImageCapture.takePicture()  →  save JPEG to file\n"
     "• CameraSelector  →  switch front / back lens\n"
     "• flashMode  →  toggle ON / OFF",
     ACCENT3),
]
for i, (title, body, col) in enumerate(info):
    lx = 3.8 + i * 3.15
    add_rect(sl, lx, 1.0, 3.0, 5.8, CARD_BG)
    add_text(sl, title, lx+0.15, 1.1, 2.8, 0.5, size=13, bold=True, color=col)
    add_rect(sl, lx+0.15, 1.65, 2.7, 0.03, col)
    add_text(sl, body, lx+0.15, 1.75, 2.8, 4.8, size=11, color=LIGHT_GRAY)

# ══════════════════════════════════════════════════════════════════
# SLIDE 6 — Tool Deep-Dive: OkHttp + Gson
# ══════════════════════════════════════════════════════════════════
sl = blank_slide(prs)
set_bg(sl)
add_rect(sl, 0, 0, 13.33, 0.08, ACCENT2)
add_text(sl, "Tool Deep-Dive: OkHttp + Gson", 0.4, 0.15, 12, 0.6, size=28, bold=True, color=WHITE)
add_rect(sl, 0.4, 0.82, 4.0, 0.04, ACCENT2)

# OkHttp
add_rect(sl, 0.3, 1.1, 6.1, 5.9, CARD_BG)
add_text(sl, "🌐  OkHttp 4.12", 0.5, 1.2, 5.8, 0.5, size=16, bold=True, color=ACCENT2)
okhttp_points = [
    "What:  Square's HTTP client for Android/JVM",
    "Why:   Simple API, connection pooling, timeout control",
    "How:   OkHttpClient built with 30s connect / 60s read timeout",
    "Request:  POST to https://api.openai.com/v1/chat/completions",
    "Headers:  Authorization: Bearer <API_KEY>",
    "Body:  JSON with model, messages, base64 image",
    "Response:  choices[0].message.content parsed by Gson",
]
for i, pt in enumerate(okhttp_points):
    add_text(sl, f"▸  {pt}", 0.5, 1.85+i*0.6, 5.8, 0.55, size=11, color=LIGHT_GRAY)

# Gson
add_rect(sl, 6.7, 1.1, 6.3, 5.9, CARD_BG)
add_text(sl, "📦  Gson 2.10", 6.9, 1.2, 6.0, 0.5, size=16, bold=True, color=ACCENT3)
gson_points = [
    "What:  Google's JSON serialization library",
    "Why:   Zero boilerplate for object ↔ JSON conversion",
    "Serialize:  gson.toJson(Map)  → builds request body",
    "Deserialize:  gson.fromJson(json, JsonObject::class)",
    "Extract:  obj.get('name').asString",
    "Array:  obj.getAsJsonArray('features').map{it.asString}",
    "Used in:  AIService for all 3 API call types",
]
for i, pt in enumerate(gson_points):
    add_text(sl, f"▸  {pt}", 6.9, 1.85+i*0.6, 6.0, 0.55, size=11, color=LIGHT_GRAY)

# ══════════════════════════════════════════════════════════════════
# SLIDE 7 — Tool Deep-Dive: OpenAI GPT-4o
# ══════════════════════════════════════════════════════════════════
sl = blank_slide(prs)
set_bg(sl)
add_rect(sl, 0, 0, 13.33, 0.08, RGBColor(0xA7,0x8B,0xFA))
add_text(sl, "Tool Deep-Dive: OpenAI GPT-4o Vision API", 0.4, 0.15, 12.5, 0.6,
         size=26, bold=True, color=WHITE)
add_rect(sl, 0.4, 0.82, 5.5, 0.04, RGBColor(0xA7,0x8B,0xFA))

add_text(sl, "🧠", 0.6, 1.1, 2, 1.5, size=64, align=PP_ALIGN.CENTER)

calls = [
    ("Call 1 — Identify Object",
     "Sends image as base64.\nReturns: name, confidence,\nemoji, isFood, category.",
     ACCENT),
    ("Call 2 — Object Details\n(Non-food)",
     "Sends object name + category.\nReturns: description, features[],\nuses[], price range (INR).",
     ACCENT2),
    ("Call 3 — Nutrition Data\n(Food/Fruit)",
     "Sends food name.\nReturns: calories, protein, carbs,\nfat, fiber, vitamins[], benefits[].",
     ACCENT3),
]
for i, (title, body, col) in enumerate(calls):
    lx = 0.3 + i * 4.32
    ty = 2.9
    add_rect(sl, lx, ty, 4.1, 3.8, CARD_BG)
    add_text(sl, title, lx+0.2, ty+0.15, 3.8, 0.7, size=13, bold=True, color=col)
    add_rect(sl, lx+0.2, ty+0.9, 3.7, 0.03, col)
    add_text(sl, body, lx+0.2, ty+1.0, 3.8, 2.5, size=12, color=LIGHT_GRAY)

add_text(sl, "All responses returned as strict JSON  •  extractJson() strips markdown wrapper",
         0.4, 6.9, 12.5, 0.4, size=12, color=ACCENT2, italic=True, align=PP_ALIGN.CENTER)

# ══════════════════════════════════════════════════════════════════
# SLIDE 8 — Tool Deep-Dive: Kotlin Coroutines + Glide
# ══════════════════════════════════════════════════════════════════
sl = blank_slide(prs)
set_bg(sl)
add_rect(sl, 0, 0, 13.33, 0.08, ACCENT3)
add_text(sl, "Tool Deep-Dive: Kotlin Coroutines & Glide", 0.4, 0.15, 12.5, 0.6,
         size=26, bold=True, color=WHITE)
add_rect(sl, 0.4, 0.82, 5.0, 0.04, ACCENT3)

# Coroutines
add_rect(sl, 0.3, 1.1, 6.1, 5.9, CARD_BG)
add_text(sl, "⚡  Kotlin Coroutines 1.7.3", 0.5, 1.2, 5.8, 0.5,
         size=15, bold=True, color=ACCENT3)
coro = [
    "What:  Lightweight concurrency framework for Kotlin",
    "Why:   OkHttp API calls must NOT run on main (UI) thread",
    "lifecycleScope.launch  →  coroutine tied to Activity",
    "Dispatchers.IO  →  runs network call on background thread",
    "withContext(Main)  →  switch back to update UI safely",
    "Prevents ANR (App Not Responding) errors",
    "Integrated with lifecycle-runtime-ktx for auto-cancel",
]
for i, pt in enumerate(coro):
    add_text(sl, f"▸  {pt}", 0.5, 1.85+i*0.6, 5.8, 0.55, size=11, color=LIGHT_GRAY)

# Glide
add_rect(sl, 6.7, 1.1, 6.3, 5.9, CARD_BG)
add_text(sl, "🖼️  Glide 4.16", 6.9, 1.2, 6.0, 0.5,
         size=15, bold=True, color=ACCENT2)
glide = [
    "What:  Fast image loading & caching library by Bumptech",
    "Why:   Loading captured JPEG into ImageView efficiently",
    "How:   Glide.with(ctx).load(filePath).into(imageView)",
    "Handles:  Memory & disk caching automatically",
    "Handles:  Bitmap recycling to prevent OOM crashes",
    "Used in:  ResultActivity to show scanned image",
    "Result:  Smooth, no-lag image display in the UI",
]
for i, pt in enumerate(glide):
    add_text(sl, f"▸  {pt}", 6.9, 1.85+i*0.6, 6.0, 0.55, size=11, color=LIGHT_GRAY)

# ══════════════════════════════════════════════════════════════════
# SLIDE 9 — Architecture Diagram (text-based)
# ══════════════════════════════════════════════════════════════════
sl = blank_slide(prs)
set_bg(sl)
add_rect(sl, 0, 0, 13.33, 0.08, ACCENT)
add_text(sl, "Architecture Overview", 0.4, 0.15, 12, 0.6, size=28, bold=True, color=WHITE)
add_rect(sl, 0.4, 0.82, 3.5, 0.04, ACCENT)

# 4 layer boxes
layers = [
    ("UI Layer", ["MainActivity", "CameraActivity", "ResultActivity", "ViewBinding", "Animations"], ACCENT, 0.3),
    ("Camera Layer", ["CameraX (camera2)", "ProcessCameraProvider", "ImageCapture", "PreviewView", "Flash / Flip"], ACCENT2, 3.6),
    ("Service Layer", ["AIService (Singleton)", "Coroutines (IO)", "Base64 Encoder", "OkHttp Client", "Gson Parser"], ACCENT3, 6.9),
    ("AI / Data Layer", ["OpenAI GPT-4o API", "NutritionDatabase", "ScanResult Model", "ObjectInfo Model", "PriceInfo Model"], RGBColor(0xA7,0x8B,0xFA), 10.2),
]
for title, items, col, lx in layers:
    add_rect(sl, lx, 1.1, 3.0, 5.9, CARD_BG)
    add_rect(sl, lx, 1.1, 3.0, 0.55, col)
    add_text(sl, title, lx+0.1, 1.15, 2.8, 0.45, size=13, bold=True,
             color=WHITE, align=PP_ALIGN.CENTER)
    for i, item in enumerate(items):
        add_text(sl, f"• {item}", lx+0.15, 1.8+i*0.95, 2.75, 0.85, size=11, color=LIGHT_GRAY)

# arrows between layers
for ax in [3.3, 6.6, 9.9]:
    add_text(sl, "→", ax, 3.8, 0.4, 0.5, size=20, bold=True, color=ACCENT3, align=PP_ALIGN.CENTER)

# ══════════════════════════════════════════════════════════════════
# SLIDE 10 — Key Features
# ══════════════════════════════════════════════════════════════════
sl = blank_slide(prs)
set_bg(sl)
add_rect(sl, 0, 0, 13.33, 0.08, ACCENT2)
add_text(sl, "Key Features", 0.4, 0.15, 12, 0.6, size=28, bold=True, color=WHITE)
add_rect(sl, 0.4, 0.82, 2.5, 0.04, ACCENT2)

features = [
    ("📸  Real-Time Camera", "Live CameraX preview with animated scan frame,\nflash toggle, and front/back camera flip."),
    ("🧠  Universal AI Scanner", "Identifies ANY object — fruits, electronics, tools,\nbooks, vehicles, footwear, and more."),
    ("🥗  Nutrition Facts", "For food/fruits: calories, protein, carbs, fat,\nfiber, vitamins, minerals & health benefits."),
    ("📦  Product Intelligence", "For objects: description, 5 key features,\n5 use cases, and market price in INR."),
    ("💰  Live Price Estimate", "Min–Max price range in Indian Rupees\nfetched from AI for both food & objects."),
    ("✨  Smooth UI / UX", "Entry animations, floating emoji, shutter flash\neffect, and fade transitions between screens."),
]
for i, (title, body) in enumerate(features):
    row = i // 3
    ci = i % 3
    lx = 0.3 + ci * 4.32
    ty = 1.1 + row * 2.9
    add_rect(sl, lx, ty, 4.1, 2.6, CARD_BG)
    add_text(sl, title, lx+0.15, ty+0.2, 3.8, 0.5, size=13, bold=True, color=ACCENT)
    add_text(sl, body, lx+0.15, ty+0.8, 3.8, 1.5, size=11, color=LIGHT_GRAY)

# ══════════════════════════════════════════════════════════════════
# SLIDE 11 — Thank You
# ══════════════════════════════════════════════════════════════════
sl = blank_slide(prs)
set_bg(sl)
add_rect(sl, 0, 0, 13.33, 0.08, ACCENT)
add_rect(sl, 0, 7.42, 13.33, 0.08, ACCENT2)

add_text(sl, "📷", 5.5, 1.2, 2.5, 2.0, size=80, align=PP_ALIGN.CENTER)
add_text(sl, "Thank You", 2.0, 3.4, 9.33, 1.2,
         size=52, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
add_text(sl, "VisionScan AI — Scan Anything. Know Everything.",
         1.5, 4.7, 10.33, 0.7, size=20, color=ACCENT2,
         italic=True, align=PP_ALIGN.CENTER)

add_rect(sl, 3.5, 5.55, 6.33, 0.04, ACCENT)

tech_line = "Kotlin  •  CameraX  •  OkHttp  •  Gson  •  Coroutines  •  Glide  •  GPT-4o"
add_text(sl, tech_line, 1.0, 5.7, 11.33, 0.5, size=13, color=LIGHT_GRAY,
         align=PP_ALIGN.CENTER)

# ── Save ──────────────────────────────────────────────────────────
out = r"D:\Manish saini\Manish\B Tech\Projects\Image Scan Project\VisionScan_AI_Presentation.pptx"
prs.save(out)
print(f"Saved: {out}")
