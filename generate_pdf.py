from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font('Helvetica', 'I', 8)
            self.set_text_color(120, 120, 120)
            self.cell(0, 8, 'SmartScan AI - Project Documentation', 0, 1, 'C')
            self.line(10, 14, 200, 14)
            self.ln(4)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('Helvetica', 'B', 16)
        self.set_text_color(25, 60, 120)
        self.cell(0, 12, title, 0, 1, 'L')
        self.set_draw_color(25, 60, 120)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(4)

    def sub_title(self, title):
        self.set_font('Helvetica', 'B', 12)
        self.set_text_color(50, 90, 150)
        self.cell(0, 10, title, 0, 1, 'L')
        self.ln(1)

    def sub_sub_title(self, title):
        self.set_font('Helvetica', 'B', 10)
        self.set_text_color(70, 70, 70)
        self.cell(0, 8, title, 0, 1, 'L')
        self.ln(1)

    def body_text(self, text):
        self.set_font('Helvetica', '', 10)
        self.set_text_color(30, 30, 30)
        self.multi_cell(0, 5.5, text)
        self.ln(2)

    def bullet(self, text, indent=10):
        self.set_font('Helvetica', '', 10)
        self.set_text_color(30, 30, 30)
        x = self.get_x()
        self.set_x(x + indent)
        self.cell(4, 5.5, '-', 0, 0)
        self.multi_cell(0, 5.5, text)
        self.ln(1)

    def bullet_sub(self, text, indent=20):
        self.set_font('Helvetica', '', 9)
        self.set_text_color(50, 50, 50)
        x = self.get_x()
        self.set_x(x + indent)
        self.cell(4, 5, '-', 0, 0)
        self.multi_cell(0, 5, text)
        self.ln(0.5)

    def code_block(self, text):
        self.set_font('Courier', '', 8.5)
        self.set_text_color(20, 20, 20)
        self.set_fill_color(240, 240, 245)
        self.multi_cell(0, 4.5, text, fill=True)
        self.ln(2)

    def info_box(self, title, content):
        self.set_fill_color(230, 240, 255)
        self.set_draw_color(25, 60, 120)
        y_before = self.get_y()
        self.set_font('Helvetica', 'B', 9)
        self.set_text_color(25, 60, 120)
        self.cell(0, 6, f'  {title}', 1, 1, 'L', fill=True)
        self.set_font('Helvetica', '', 9)
        self.set_text_color(30, 30, 30)
        self.set_x(12)
        self.multi_cell(186, 5, content, 1, fill=True)
        self.ln(3)


pdf = PDF('P', 'mm', 'A4')
pdf.alias_nb_pages()
pdf.set_auto_page_break(auto=True, margin=20)

# ============================================================
# COVER PAGE
# ============================================================
pdf.add_page()
pdf.ln(60)
pdf.set_font('Helvetica', 'B', 28)
pdf.set_text_color(25, 60, 120)
pdf.cell(0, 14, 'SmartScan AI', 0, 1, 'C')
pdf.set_font('Helvetica', '', 18)
pdf.set_text_color(50, 90, 150)
pdf.cell(0, 10, 'Complete Project Documentation', 0, 1, 'C')
pdf.ln(10)
pdf.set_draw_color(25, 60, 120)
pdf.line(60, pdf.get_y(), 150, pdf.get_y())
pdf.ln(10)
pdf.set_font('Helvetica', '', 12)
pdf.set_text_color(80, 80, 80)
pdf.cell(0, 8, 'AI-Powered Image Scanning Android Application', 0, 1, 'C')
pdf.cell(0, 8, 'Built with Kotlin + CameraX + OpenAI GPT-4o-mini', 0, 1, 'C')
pdf.ln(15)
pdf.set_font('Helvetica', 'I', 10)
pdf.set_text_color(120, 120, 120)
pdf.cell(0, 7, 'B.Tech Project - 2024-2025', 0, 1, 'C')
pdf.cell(0, 7, 'Package: com.smartscanai.app', 0, 1, 'C')
pdf.cell(0, 7, 'v1.2 (Code: 3) | Min SDK: 26 | Target SDK: 35', 0, 1, 'C')

# ============================================================
# TABLE OF CONTENTS
# ============================================================
pdf.add_page()
pdf.chapter_title('Table of Contents')
pdf.set_font('Helvetica', '', 11)
toc_items = [
    '1. Project Overview',
    '2. Tech Stack Summary',
    '3. Architecture & App Flow',
    '4. Core Modules Deep Dive',
    '  4.1 MainActivity - Home Screen',
    '  4.2 CameraActivity - Image Capture',
    '  4.3 AIService - OpenAI Integration',
    '  4.4 ResultActivity - Results Display',
    '  4.5 NutritionDatabase - Local Cache',
    '  4.6 NutritionData - Data Models',
    '5. Image Scanning Pipeline (Step-by-Step)',
    '6. OpenAI API Integration Details',
    '7. Pricing System (Two Models)',
    '8. Local Nutrition Database - 25+ Items',
    '9. Text-to-Speech (TTS) System',
    '10. UI/UX Design & Animations',
    '11. Build System & Dependencies',
    '12. Security Considerations',
    '13. Complete File Inventory',
]
for item in toc_items:
    pdf.set_text_color(30, 30, 30)
    if item.startswith('  '):
        pdf.set_x(25)
        pdf.set_font('Helvetica', '', 10)
        pdf.set_text_color(70, 70, 70)
    else:
        pdf.set_x(15)
        pdf.set_font('Helvetica', 'B', 11)
    pdf.cell(0, 7, item, 0, 1, 'L')

# ============================================================
# 1. PROJECT OVERVIEW
# ============================================================
pdf.add_page()
pdf.chapter_title('1. Project Overview')
pdf.body_text(
    'SmartScan AI is an Android application developed in Kotlin that uses the device camera '
    'combined with OpenAI GPT-4o-mini Vision AI to identify and analyze any object in real-time. '
    'It is designed as a B.Tech final year project (2024-2025) under the package com.smartscanai.app.'
)
pdf.sub_title('What It Does')
pdf.bullet('Scan any fruit, vegetable, or everyday object using the phone camera')
pdf.bullet('For food items: returns complete nutrition facts (calories, protein, carbs, fat, fiber, vitamins, minerals), health benefits, storage tips, cooking tips, origin information')
pdf.bullet('For non-food objects: returns identification, description, key features, uses, brand information, fun facts')
pdf.bullet('Real-world pricing in Indian Rupees (INR) - both local market rates and online prices')
pdf.bullet('Text-to-Speech (TTS) audio readout of all scan results')
pdf.bullet('Offline local database provides instant results for 25+ common fruits and vegetables')
pdf.ln(2)
pdf.sub_title('Target Audience')
pdf.bullet('Health-conscious consumers tracking nutrition')
pdf.bullet('Shoppers comparing local vs online prices')
pdf.bullet('Curious users wanting to identify unknown objects')
pdf.bullet('Students learning about fruits, vegetables, and everyday items')

# ============================================================
# 2. TECH STACK
# ============================================================
pdf.add_page()
pdf.chapter_title('2. Tech Stack Summary')
pdf.info_box('Core Technologies',
    'Language: Kotlin 1.9.24\n'
    'Build System: Gradle 9.0-milestone-1 (wrapper) / 8.4 (app module)\n'
    'Android Plugin: Android Gradle Plugin (AGP) 8.5.2\n'
    'Minimum SDK: API 26 (Android 8.0 Oreo)\n'
    'Target SDK: API 35 (Android 15)\n'
    'Compile SDK: API 35')
pdf.info_box('Key Libraries & Dependencies',
    'CameraX (1.4.2): Camera preview, image capture, flash control\n'
    'OkHttp (4.12.0): HTTP client for OpenAI API calls\n'
    'Gson (2.11.0): JSON serialization/deserialization\n'
    'Kotlin Coroutines (1.8.1): Async background operations\n'
    'Glide (4.16.0): Efficient image loading and caching\n'
    'Material Design (1.11.0): UI component library\n'
    'AndroidX Lifecycle (2.8.7): Lifecycle-aware coroutines\n'
    'AndroidX Core KTX (1.12.0): Kotlin extensions\n'
    'AppCompat (1.6.1): Backward compatibility')
pdf.info_box('External APIs',
    'OpenAI GPT-4o-mini Vision API (Primary AI engine)\n'
    'No other external APIs - all data flows from the AI or local database')

# ============================================================
# 3. ARCHITECTURE
# ============================================================
pdf.add_page()
pdf.chapter_title('3. Architecture & App Flow')
pdf.sub_title('4-Layer Architecture')
pdf.body_text(
    'The application follows a simple 4-layer architecture with clear separation of concerns:'
)
pdf.set_font('Courier', '', 9)
pdf.set_text_color(30, 30, 30)
pdf.set_fill_color(232, 245, 233)
arch = (
    '+--------------------------------------------------------+\n'
    '|                    UI LAYER                              |\n'
    '|  MainActivity -> CameraActivity -> ResultActivity       |\n'
    '|  ViewBinding, Animations, Material Cards                 |\n'
    '+--------------------------------------------------------+\n'
    '|                  CAMERA LAYER                            |\n'
    '|  CameraX (camera2 implementation)                        |\n'
    '|  ProcessCameraProvider, PreviewView, ImageCapture        |\n'
    '|  Flash toggle, Front/Back flip                           |\n'
    '+--------------------------------------------------------+\n'
    '|                 SERVICE LAYER                            |\n'
    '|  AIService (Singleton object)                            |\n'
    '|  Coroutines (Dispatchers.IO)                             |\n'
    '|  Base64 Image Encoder                                    |\n'
    '|  OkHttp Client + Gson Parser                             |\n'
    '+--------------------------------------------------------+\n'
    '|              AI / DATA LAYER                             |\n'
    '|  OpenAI GPT-4o-mini Vision API                           |\n'
    '|  NutritionDatabase (local cache for 25+ items)          |\n'
    '|  Models: ScanResult, NutritionData, ObjectInfo,          |\n'
    '|          PriceInfo                                       |\n'
    '+--------------------------------------------------------+'
)
pdf.multi_cell(0, 4.5, arch, fill=True)
pdf.ln(4)
pdf.sub_title('App Navigation Flow')
pdf.set_font('Courier', '', 10)
pdf.set_text_color(30, 30, 30)
pdf.set_fill_color(255, 243, 224)
flow = (
    '  Launcher Icon\n'
    '       |\n'
    '       v\n'
    '  +------------------+\n'
    '  |   MainActivity   |  <- Animated home screen with "Scan Now" button\n'
    '  +------------------+\n'
    '       | (tap Scan Now)\n'
    '       v\n'
    '  +------------------+\n'
    '  |  CameraActivity  |  <- CameraX live preview, shutter, flash/flip\n'
    '  +------------------+\n'
    '       | (tap shutter -> photo captured)\n'
    '       v\n'
    '  +------------------+\n'
    '  |   AIService      |  <- Base64 encode -> OpenAI API -> Parse JSON\n'
    '  +------------------+\n'
    '       |\n'
    '       v\n'
    '  +------------------+\n'
    '  |  ResultActivity  |  <- Rich card UI, nutrition, prices, TTS\n'
    '  +------------------+'
)
pdf.multi_cell(0, 5.5, flow, fill=True)

# ============================================================
# 4. CORE MODULES
# ============================================================
pdf.add_page()
pdf.chapter_title('4. Core Modules Deep Dive')

# 4.1
pdf.sub_title('4.1 MainActivity - Home Screen')
pdf.body_text(
    'File: MainActivity.kt | Layout: activity_main.xml (298 lines)'
)
pdf.body_text(
    'MainActivity is the entry point of the app. It presents a visually rich home screen '
    'with an animated hero section and feature showcase cards.'
)
pdf.sub_sub_title('Key Features:')
pdf.bullet('Animated hero image with floating animation using ObjectAnimator')
pdf.bullet('AI-powered badge with shimmer/subtle animation')
pdf.bullet('Green circle decor with animated translation')
pdf.bullet('Four feature cards: Smart Recognition, Real Nutrition, Instant Results, Prices')
pdf.bullet('Glowing "Scan Now" button with ripple effect')
pdf.bullet('Smooth fade-in and slide-up animations on launch (200-700ms staggered delays)')
pdf.ln(1)
pdf.sub_sub_title('Key Code (Animations):')
pdf.code_block(
    'val heroAnimator = ObjectAnimator.ofFloat(binding.heroImage, "translationY", -15f, 0f)\n'
    'heroAnimator.apply {\n'
    '    duration = 1500\n'
    '    repeatMode = ValueAnimator.REVERSE\n'
    '    repeatCount = ValueAnimator.INFINITE\n'
    '    interpolator = AccelerateDecelerateInterpolator()\n'
    '    start()\n'
    '}'
)
pdf.body_text(
    'The layout (activity_main.xml) uses nested ConstraintLayout and CardView components '
    'with custom gradient drawables for the background and decorative rings. Feature cards '
    'use MaterialCardView with corner radius 20dp and elevation for depth.'
)

# 4.2
pdf.add_page()
pdf.sub_title('4.2 CameraActivity - Image Capture')
pdf.body_text(
    'File: CameraActivity.kt (181 lines) | Layout: activity_camera.xml (154 lines)'
)
pdf.body_text(
    'CameraActivity provides a full-screen camera preview using CameraX API. It handles '
    'camera lifecycle, image capture, flash control, and lens switching.'
)
pdf.sub_sub_title('Key Features:')
pdf.bullet('CameraX PreviewView for real-time camera feed')
pdf.bullet('Tap-to-capture shutter button with scan frame overlay')
pdf.bullet('Flash toggle (on/off) with dynamic icon switching')
pdf.bullet('Front/back camera flip')
pdf.bullet('Auto-exposure and auto-focus (AE/AF) enabled by default')
pdf.bullet('Back button via activity_toolbar pattern')
pdf.ln(1)
pdf.sub_sub_title('Camera Initialization Flow:')
pdf.code_block(
    '1. Check CAMERA permission (if denied -> request + return)\n'
    '2. Get ProcessCameraProvider instance\n'
    '3. Create Preview (surface provider -> previewView.surfaceProvider)\n'
    '4. Create ImageCapture with CaptureMode.MAX_QUALITY\n'
    '5. Bind to lifecycle (cameraProvider.bindToLifecycle)\n'
    '6. Enable AE/AF on camera control'
)
pdf.sub_sub_title('Shutter Implementation:')
pdf.code_block(
    'binding.shutterButton.setOnClickListener {\n'
    '    val photoFile = File(externalCacheDir, "${UUID.randomUUID()}.jpg")\n'
    '    val outputOptions = ImageCapture.OutputFileOptions.Builder(photoFile).build()\n'
    '    imageCapture?.takePicture(outputOptions, cameraExecutor, object : ... {\n'
    '        override fun onImageSaved(output: ImageCapture.OutputFileResults) {\n'
    '            val intent = Intent(this@CameraActivity, ResultActivity::class.java)\n'
    '            intent.putExtra("image_path", photoFile.absolutePath)\n'
    '            startActivity(intent)\n'
    '        }\n'
    '    })\n'
    '}'
)
pdf.body_text(
    'The captured photo is saved to the app\'s external cache directory with a UUID filename '
    'and passed to ResultActivity via Intent extra. CameraX lifecycle is automatically managed, '
    'unbinding when the activity goes to the background.'
)

# 4.3
pdf.add_page()
pdf.sub_title('4.3 AIService - OpenAI Integration')
pdf.body_text(
    'File: AIService.kt (273 lines) | Singleton Object'
)
pdf.body_text(
    'AIService is the core AI integration layer. It is implemented as a Kotlin singleton object '
    'that handles: image preprocessing, Base64 encoding, HTTP communication with OpenAI, '
    'JSON response parsing, and fallback mock data generation.'
)
pdf.sub_sub_title('analyzeImage() - The Main Pipeline:')
pdf.code_block(
    'suspend fun analyzeImage(imagePath: String): ScanResult {\n'
    '    return withContext(Dispatchers.IO) {\n'
    '        // 1. Image Preprocessing\n'
    '        val bitmap = BitmapFactory.decodeFile(imagePath)\n'
    '        val maxDimension = 512\n'
    '        val scaled = if (maxDimension < max(bitmap.width, bitmap.height)) {\n'
    '            scale bitmap proportionally to max 512px\n'
    '        } else bitmap\n'
    '        \n'
    '        // 2. Compress & Base64 Encode\n'
    '        val stream = ByteArrayOutputStream()\n'
    '        scaled.compress(Bitmap.CompressFormat.JPEG, 70, stream)\n'
    '        val base64 = Base64.encodeToString(stream.toByteArray(), Base64.NO_WRAP)\n'
    '        \n'
    '        // 3. Build OpenAI Request\n'
    '        // 4. HTTP POST to https://api.openai.com/v1/chat/completions\n'
    '        // 5. Parse JSON Response\n'
    '        // 6. Return ScanResult\n'
    '    }\n'
    '}'
)
pdf.sub_sub_title('OpenAI Request Structure:')
pdf.code_block(
    'POST https://api.openai.com/v1/chat/completions\n'
    'Headers:\n'
    '  Authorization: Bearer $OPENAI_API_KEY\n'
    '  Content-Type: application/json\n'
    'Body:\n'
    '{\n'
    '  "model": "gpt-4o-mini",\n'
    '  "messages": [\n'
    '    {"role": "system", "content": "<detailed system prompt>"},\n'
    '    {"role": "user", "content": [\n'
    '      {"type": "text", "text": "What is this object?"},\n'
    '      {"type": "image_url", "image_url": {\n'
    '        "url": "data:image/jpeg;base64,<base64>"\n'
    '      }}\n'
    '    ]}\n'
    '  ],\n'
    '  "max_tokens": 800\n'
    '}'
)
pdf.add_page()
pdf.sub_sub_title('System Prompt (Key Instructions):')
pdf.code_block(
    'You are an AI assistant that identifies objects from images.\n'
    'Return ONLY valid JSON. No markdown. No explanations.\n'
    '{\n'
    '  "name": "object name",\n'
    '  "confidence": "high|medium|low",\n'
    '  "emoji": "appropriate emoji",\n'
    '  "isFood": true/false,\n'
    '  "nutrition": {  // ONLY if isFood=true\n'
    '    "calories": "X kcal/100g",\n'
    '    "protein": "Xg", "carbs": "Xg", "fat": "Xg",\n'
    '    "fiber": "Xg",\n'
    '    "vitamins": ["Vitamin C", ...],\n'
    '    "minerals": ["Potassium", ...],\n'
    '    "benefits": ["benefit1", ...],\n'
    '    "origin": "...",\n'
    '    "storageTips": "...",\n'
    '    "cookingTips": "..."\n'
    '  },\n'
    '  "objectInfo": {  // ONLY if isFood=false\n'
    '    "description": "...",\n'
    '    "features": ["feat1", ...],\n'
    '    "uses": ["use1", ...],\n'
    '    "brandNote": "...",\n'
    '    "funFact": "...",\n'
    '    "whereToBuy": "..."\n'
    '  },\n'
    '  "prices": {\n'
    '    "localMarketMin": number,\n'
    '    "localMarketMax": number,\n'
    '    "onlineMin": number,\n'
    '    "onlineMax": number,\n'
    '    "priceUnit": "per kg"\n'
    '  }\n'
    '}'
)
pdf.sub_sub_title('JSON Extraction & Parsing:')
pdf.code_block(
    'private fun extractJson(raw: String): String {\n'
    '    // Strip markdown code fences (```json ... ```)\n'
    '    return raw.trim().removePrefix("```json").removeSuffix("```").trim()\n'
    '}\n'
    '\n'
    'private fun parseResult(jsonString: String): ScanResult? {\n'
    '    return try {\n'
    '        Gson().fromJson(extractJson(jsonString), ScanResult::class.java)\n'
    '    } catch (e: Exception) { null }\n'
    '}'
)
pdf.sub_sub_title('Fallback Mechanism:')
pdf.body_text(
    'If the API key is missing, expired, or returns HTTP 401/403, AIService has a getMockResult() '
    'method that returns hardcoded data for an "Apple" with full nutrition and pricing info. '
    'This ensures the app never crashes and users always see a demonstration result.'
)

# 4.4
pdf.add_page()
pdf.sub_title('4.4 ResultActivity - Results Display')
pdf.body_text(
    'File: ResultActivity.kt (385 lines) | Layout: activity_result.xml (1405 lines)'
)
pdf.body_text(
    'ResultActivity is the most complex UI component. It dynamically builds a comprehensive '
    'card-based result screen from the ScanResult data. The layout XML is 1405 lines with '
    'all the card containers, and the Kotlin code programmatically populates them.'
)
pdf.sub_sub_title('Result Sections (both Food & Object):')
pdf.bullet('Image header with confidence badge')
pdf.bullet('Item name with emoji and category indicator')
pdf.sub_sub_title('Result Sections (Food-specific):')
pdf.bullet('Quick Stats Row: Calories, Protein, Fiber in colored macro cards')
pdf.bullet('Nutrition Facts Table: Calories, Protein, Carbs, Fat, Fiber with visual bars')
pdf.bullet('Vitamins & Minerals: Displayed as Material Chips')
pdf.bullet('Health Benefits: Bulleted list with green icons')
pdf.bullet('Origin & Storage Tips: Info cards')
pdf.bullet('Cooking Tips: Orange-tinted tip card')
pdf.bullet('Price Cards: LOCAL MARKET (green) and ONLINE (blue) with INR symbols')
pdf.sub_sub_title('Result Sections (Object-specific):')
pdf.bullet('Category badge with icon')
pdf.bullet('Description paragraph')
pdf.bullet('Key Features: Bulleted list')
pdf.bullet('Common Uses: Bulleted list')
pdf.bullet('Brand Note & Fun Fact: Info cards')
pdf.bullet('Where to Buy: Store suggestion')
pdf.bullet('Price Cards: LOCAL MARKET and ONLINE estimates')
pdf.sub_sub_title('Text-to-Speech Integration:')
pdf.code_block(
    'binding.speakButton.setOnClickListener {\n'
    '    val text = buildString {\n'
    '        append("This is ${result.name}. ")\n'
    '        if (result.isFood) {\n'
    '            val n = result.nutrition\n'
    '            append("It has ${n.calories} per 100 grams. ")\n'
    '            append("It contains ${n.protein} protein and ${n.fiber} fiber. ")\n'
    '            // ... more detail\n'
    '        }\n'
    '    }\n'
    '    tts.speak(text, TextToSpeech.QUEUE_FLUSH, null, null)\n'
    '}'
)

# 4.5
pdf.add_page()
pdf.sub_title('4.5 NutritionDatabase - Local Cache')
pdf.body_text(
    'File: NutritionDatabase.kt (318 lines)'
)
pdf.body_text(
    'NutritionDatabase is a local offline database implemented as a Kotlin object (singleton) '
    'containing pre-populated nutrition data for 25+ common fruits and vegetables. It serves as '
    'a zero-latency cache - if the scanned item matches an entry here, results appear instantly '
    'without any API call.'
)
pdf.sub_sub_title('Data Structure (per item):')
pdf.code_block(
    'data class NutritionEntry(\n'
    '    val calories: String,     // e.g. "52 kcal/100g"\n'
    '    val protein: String,      // e.g. "0.3g"\n'
    '    val carbs: String,        // e.g. "14g"\n'
    '    val fat: String,          // e.g. "0.2g"\n'
    '    val fiber: String,        // e.g. "2.4g"\n'
    '    val vitamins: List<String>,\n'
    '    val minerals: List<String>,\n'
    '    val benefits: List<String>,\n'
    '    val origin: String,\n'
    '    val storageTips: String,\n'
    '    val cookingTips: String,\n'
    '    val localMarketPriceMin: Int,\n'
    '    val localMarketPriceMax: Int,\n'
    '    val onlinePriceMin: Int,\n'
    '    val onlinePriceMax: Int,\n'
    '    val priceUnit: String\n'
    ')'
)
pdf.sub_sub_title('25+ Stored Items:')
pdf.set_font('Helvetica', '', 9)
items = [
    ('Fruits', 'Apple, Banana, Orange, Mango, Grapes, Strawberry, Watermelon, Pineapple, Lemon, Blueberry, Papaya, Pomegranate, Kiwi, Pear, Peach'),
    ('Vegetables', 'Tomato, Carrot, Broccoli, Spinach, Potato, Cucumber, Onion, Garlic, Avocado, Corn'),
]
for category, names in items:
    pdf.set_font('Helvetica', 'B', 9)
    pdf.set_text_color(50, 90, 150)
    pdf.cell(0, 5, f'{category}:', 0, 1)
    pdf.set_font('Helvetica', '', 9)
    pdf.set_text_color(30, 30, 30)
    pdf.set_x(20)
    pdf.multi_cell(170, 5, names)
    pdf.ln(1)
pdf.ln(1)
pdf.sub_sub_title('Example Entry - Apple:')
pdf.code_block(
    'calories = "52 kcal/100g"\n'
    'protein = "0.3g"\n'
    'carbs = "14g"\n'
    'fat = "0.2g"\n'
    'fiber = "2.4g"\n'
    'vitamins = ["Vitamin C (8% DV)", "Small amounts of Vitamin A, E, K"]\n'
    'minerals = ["Potassium (107mg)", "Manganese", "Copper"]\n'
    'benefits = ["Rich in antioxidants (quercetin)", "Supports heart health",\n'
    '            "May aid weight management", "Promotes gut health (pectin)"]\n'
    'origin = "Central Asia (Kazakhstan)"\n'
    'localMarketPrice = 100-200 INR/kg\n'
    'onlinePrice = 150-300 INR/kg'
)

# 4.6
pdf.add_page()
pdf.sub_title('4.6 NutritionData - Data Models')
pdf.body_text('File: NutritionData.kt (47 lines)')
pdf.body_text('All data models used for parsing the OpenAI JSON response and rendering the UI:')
pdf.code_block(
    'data class PriceInfo(\n'
    '    val localMarketMin: Int?,\n'
    '    val localMarketMax: Int?,\n'
    '    val onlineMin: Int?,\n'
    '    val onlineMax: Int?,\n'
    '    val priceUnit: String?\n'
    ')'
)
pdf.code_block(
    'data class NutritionData(\n'
    '    val calories: String?,\n'
    '    val protein: String?,\n'
    '    val carbs: String?,\n'
    '    val fat: String?,\n'
    '    val fiber: String?,\n'
    '    val vitamins: List<String>?,\n'
    '    val minerals: List<String>?,\n'
    '    val benefits: List<String>?,\n'
    '    val origin: String?,\n'
    '    val storageTips: String?,\n'
    '    val cookingTips: String?,\n'
    '    val prices: PriceInfo?\n'
    ')'
)
pdf.code_block(
    'data class ObjectInfo(\n'
    '    val description: String?,\n'
    '    val features: List<String>?,\n'
    '    val uses: List<String>?,\n'
    '    val brandNote: String?,\n'
    '    val funFact: String?,\n'
    '    val whereToBuy: String?\n'
    ')'
)
pdf.code_block(
    'data class ScanResult(\n'
    '    val name: String?,\n'
    '    val confidence: String?,\n'
    '    val emoji: String?,\n'
    '    val isFood: Boolean?,\n'
    '    val nutrition: NutritionData?,\n'
    '    val objectInfo: ObjectInfo?,\n'
    '    val prices: PriceInfo?\n'
    ')'
)

# ============================================================
# 5. IMAGE SCANNING PIPELINE
# ============================================================
pdf.add_page()
pdf.chapter_title('5. Image Scanning Pipeline (Step-by-Step)')
pdf.body_text('The complete flow from camera capture to AI analysis to result display:')
pdf.sub_title('Step 1: Camera Capture')
pdf.body_text(
    'User taps the shutter button in CameraActivity. CameraX captures a full-resolution JPEG '
    'photo saved to external cache with a UUID filename. Path is passed via Intent to ResultActivity.'
)
pdf.sub_title('Step 2: Image Preprocessing (AIService.kt)')
pdf.body_text('The captured image undergoes optimization before API transmission:')
pdf.bullet('Load image from disk via BitmapFactory.decodeFile()')
pdf.bullet('Calculate scale ratio: max dimension must not exceed 512 pixels')
pdf.bullet('Create scaled bitmap using Bitmap.createScaledBitmap() with bilinear filtering')
pdf.bullet('Compress to JPEG at 70% quality to ByteArrayOutputStream')
pdf.bullet('Encode to Base64 string using android.util.Base64.NO_WRAP')
pdf.ln(1)
pdf.body_text(
    'Purpose of optimization: Reducing image size lowers API cost (fewer image tokens), '
    'speeds up upload time, and reduces bandwidth usage. A 512px JPEG at 70% quality '
    'typically results in a 50-150KB file, which translates to ~200-300 image tokens for GPT-4o-mini.'
)
pdf.sub_title('Step 3: OpenAI API Request')
pdf.body_text(
    'A POST request is sent to https://api.openai.com/v1/chat/completions with:'
)
pdf.bullet('Model: gpt-4o-mini (most cost-effective vision model)')
pdf.bullet('System prompt: Detailed instructions to return structured JSON')
pdf.bullet('User message: Contains both text question and Base64 image data URL')
pdf.bullet('Max tokens: 800 (limits response size and cost)')
pdf.sub_title('Step 4: Response Parsing')
pdf.body_text(
    'The API returns a JSON string inside a markdown code block. The app:'
)
pdf.bullet('Extracts raw JSON by stripping markdown fences (```json ... ```)')
pdf.bullet('Parses with Gson.fromJson() into ScanResult data class')
pdf.bullet('Checks NutritionDatabase for local cache match (if applicable)')
pdf.bullet('Returns ScanResult to ResultActivity via coroutine')

pdf.sub_title('Step 5: UI Rendering')
pdf.body_text(
    'ResultActivity receives the ScanResult and dynamically populates the UI based on '
    'whether the item is food or non-food. Uses Glide to load the original photo in the header, '
    'Material chips for vitamins/minerals, and formatted cards for prices with INR symbols.'
)

# ============================================================
# 6. OPENAI API DETAILS
# ============================================================
pdf.add_page()
pdf.chapter_title('6. OpenAI API Integration Details')
pdf.sub_title('Endpoint')
pdf.code_block('POST https://api.openai.com/v1/chat/completions')
pdf.sub_title('Model')
pdf.body_text('gpt-4o-mini - OpenAI\'s most cost-efficient vision model, designed for lightweight tasks with vision understanding at minimal cost.')
pdf.sub_title('Authentication')
pdf.body_text('API key is injected via BuildConfig.OPENAI_API_KEY, defined in app/build.gradle as a buildConfigField. Sent as Bearer token in the Authorization header.')
pdf.sub_title('Cost Calculation')
pdf.body_text('Pricing for gpt-4o-mini (as of 2025-2026):')
pdf.bullet('Input: $0.150 per 1M tokens (includes image tokens)')
pdf.bullet('Output: $0.600 per 1M tokens')
pdf.bullet('Image cost: ~260 tokens for a 512px image at 70% quality')
pdf.bullet('Text cost: ~100-200 tokens per request/response')
pdf.bullet('Estimated per-scan cost: ~$0.00005 - $0.0002 (fractions of a cent)')
pdf.ln(1)
pdf.body_text('At 1000 scans per month, the estimated cost is approximately $0.05 - $0.20 total.')
pdf.sub_title('Request Payload (Simplified)')
pdf.code_block(
    '{\n'
    '  "model": "gpt-4o-mini",\n'
    '  "messages": [\n'
    '    {"role": "system", "content": "<system_prompt>"},\n'
    '    {"role": "user", "content": [\n'
    '      {"type": "text", "text": "What is this object?"},\n'
    '      {"type": "image_url", "image_url": {\n'
    '        "url": "data:image/jpeg;base64,<base64_encoded_image>"\n'
    '      }}\n'
    '    ]}\n'
    '  ],\n'
    '  "max_tokens": 800\n'
    '}'
)
pdf.sub_title('Response Format')
pdf.body_text('The AI returns structured JSON which is parsed into the ScanResult data class. The response includes identification (name, confidence, emoji, category), nutrition data (for food) or object info (for non-food), and pricing data for all items.')

# ============================================================
# 7. PRICING SYSTEM
# ============================================================
pdf.add_page()
pdf.chapter_title('7. Pricing System (Two Models)')
pdf.sub_title('Model 1: Developer Cost (OpenAI API)')
pdf.body_text(
    'The app uses gpt-4o-mini, OpenAI\'s most affordable vision model. The API key is stored '
    'in BuildConfig and sent with every scan request.'
)
pdf.info_box('Per-Scan Cost Breakdown',
    'Image tokens: ~260 tokens (@ 512px, 70% JPEG)\n'
    'Text tokens (input): ~200 tokens (prompt + description)\n'
    'Text tokens (output): ~200-400 tokens (JSON response)\n'
    'Total input: ~460 tokens = $0.000069\n'
    'Total output: ~300 tokens = $0.00018\n'
    'Per scan total: ~$0.00025 (1/40th of a cent)')
pdf.sub_title('Model 2: User-Facing Prices (INR)')
pdf.body_text(
    'The AI is prompted to return realistic Indian Rupee (INR) prices for all scanned items. '
    'These prices are estimates generated by the model based on typical Indian market rates '
    'in its training data.'
)
pdf.sub_sub_title('Price Data Fields:')
pdf.code_block(
    '"prices": {\n'
    '    "localMarketMin": 100,\n'
    '    "localMarketMax": 200,\n'
    '    "onlineMin": 150,\n'
    '    "onlineMax": 300,\n'
    '    "priceUnit": "per kg"\n'
    '}'
)
pdf.sub_sub_title('UI Display:')
pdf.bullet('Local Market Price card: Green-themed with Rupee symbol, shows range (e.g., Rs 100 - Rs 200)')
pdf.bullet('Online Price card: Blue-themed, shows Amazon/Flipkart/BigBasket estimate range')
pdf.bullet('Price unit displayed below (per kg, per piece, per dozen, etc.)')
pdf.bullet('Disclaimer: "Prices vary by season, location, and market"')
pdf.ln(1)
pdf.body_text(
    'The local NutritionDatabase also contains hardcoded price ranges for all 25+ items, '
    'so even offline results include pricing. Prices are updated by editing the database constants.'
)

# ============================================================
# 8. LOCAL NUTRITION DATABASE
# ============================================================
pdf.add_page()
pdf.chapter_title('8. Local Nutrition Database - Full Item List')
pdf.body_text(
    'NutritionDatabase.kt contains pre-loaded nutrition profiles and prices for 25+ fruits and vegetables. '
    'Each entry includes complete macros, vitamins, minerals, health benefits, origin, storage/cooking tips, '
    'and market/online prices in INR.'
)

pdf.set_font('Helvetica', 'B', 9)
pdf.set_fill_color(230, 240, 255)
pdf.set_text_color(25, 60, 120)
pdf.cell(40, 6, 'Item', 1, 0, 'C', fill=True)
pdf.cell(35, 6, 'Calories', 1, 0, 'C', fill=True)
pdf.cell(40, 6, 'Key Vitamins', 1, 0, 'C', fill=True)
pdf.cell(35, 6, 'Local Price', 1, 0, 'C', fill=True)
pdf.cell(40, 6, 'Online Price', 1, 1, 'C', fill=True)

items_data = [
    ('Apple', '52 kcal', 'Vitamin C', 'Rs 100-200/kg', 'Rs 150-300/kg'),
    ('Banana', '89 kcal', 'Vitamin B6, C', 'Rs 30-60/dozen', 'Rs 50-100/dozen'),
    ('Orange', '47 kcal', 'Vitamin C', 'Rs 40-80/kg', 'Rs 60-120/kg'),
    ('Mango', '60 kcal', 'Vitamin A, C', 'Rs 50-150/kg', 'Rs 80-200/kg'),
    ('Grapes', '69 kcal', 'Vitamin K, C', 'Rs 60-120/kg', 'Rs 80-150/kg'),
    ('Strawberry', '32 kcal', 'Vitamin C', 'Rs 200-400/kg', 'Rs 300-500/kg'),
    ('Watermelon', '30 kcal', 'Vitamin A, C', 'Rs 15-30/kg', 'Rs 25-50/kg'),
    ('Pineapple', '50 kcal', 'Vitamin C, B6', 'Rs 40-80/piece', 'Rs 60-120/piece'),
    ('Lemon', '29 kcal', 'Vitamin C', 'Rs 5-10/piece', 'Rs 8-15/piece'),
    ('Tomato', '18 kcal', 'Vitamin C, K', 'Rs 20-40/kg', 'Rs 30-60/kg'),
    ('Carrot', '41 kcal', 'Vitamin A', 'Rs 30-60/kg', 'Rs 40-80/kg'),
    ('Broccoli', '34 kcal', 'Vitamin C, K', 'Rs 80-150/kg', 'Rs 100-200/kg'),
    ('Spinach', '23 kcal', 'Vitamin A, K', 'Rs 20-40/kg', 'Rs 30-60/kg'),
    ('Potato', '77 kcal', 'Vitamin C, B6', 'Rs 15-30/kg', 'Rs 25-50/kg'),
    ('Cucumber', '15 kcal', 'Vitamin K', 'Rs 20-40/kg', 'Rs 30-50/kg'),
    ('Onion', '40 kcal', 'Vitamin C, B6', 'Rs 20-40/kg', 'Rs 30-50/kg'),
    ('Garlic', '149 kcal', 'Vitamin C, B6', 'Rs 100-200/kg', 'Rs 150-250/kg'),
    ('Avocado', '160 kcal', 'Vitamin K, C', 'Rs 100-200/piece', 'Rs 150-300/piece'),
    ('Blueberry', '57 kcal', 'Vitamin K, C', 'Rs 300-600/100g', 'Rs 400-800/100g'),
    ('Papaya', '43 kcal', 'Vitamin C, A', 'Rs 30-60/kg', 'Rs 50-100/kg'),
    ('Pomegranate', '83 kcal', 'Vitamin C, K', 'Rs 80-200/kg', 'Rs 120-280/kg'),
    ('Kiwi', '61 kcal', 'Vitamin C, K', 'Rs 100-200/kg', 'Rs 150-300/kg'),
    ('Corn', '86 kcal', 'Vitamin B6, C', 'Rs 50-100/kg', 'Rs 70-120/kg'),
    ('Pear', '57 kcal', 'Vitamin C', 'Rs 60-120/kg', 'Rs 80-150/kg'),
    ('Peach', '39 kcal', 'Vitamin C, A', 'Rs 80-180/kg', 'Rs 100-250/kg'),
]

pdf.set_font('Helvetica', '', 8)
pdf.set_text_color(30, 30, 30)
for row in items_data:
    pdf.cell(40, 5, row[0], 1)
    pdf.cell(35, 5, row[1], 1)
    pdf.cell(40, 5, row[2], 1)
    pdf.cell(35, 5, row[3], 1)
    pdf.cell(40, 5, row[4], 1)
    pdf.ln()

# ============================================================
# 9. TTS SYSTEM
# ============================================================
pdf.add_page()
pdf.chapter_title('9. Text-to-Speech (TTS) System')
pdf.body_text(
    'The app uses Android\'s built-in TextToSpeech API to read scan results aloud. '
    'This is initialized in ResultActivity.'
)
pdf.sub_sub_title('Initialization:')
pdf.code_block(
    'private lateinit var tts: TextToSpeech\n'
    '\n'
    'tts = TextToSpeech(this) { status ->\n'
    '    if (status == TextToSpeech.SUCCESS) {\n'
    '        tts.language = Locale.US\n'
    '    }\n'
    '}'
)
pdf.sub_sub_title('Speech Trigger:')
pdf.code_block(
    'binding.speakButton.setOnClickListener {\n'
    '    val speechText = buildString {\n'
    '        append("This is ${result.name}. ")\n'
    '        if (result.confidence != null) {\n'
    '            append("Confidence: ${result.confidence}. ")\n'
    '        }\n'
    '        if (result.isFood) {\n'
    '            val n = result.nutrition\n'
    '            append("Nutrition per 100 grams: ")\n'
    '            append("${n.calories} calories, ")\n'
    '            append("${n.protein} protein, ")\n'
    '            append("${n.carbs} carbohydrates, ")\n'
    '            append("${n.fat} fat, ${n.fiber} fiber. ")\n'
    '            n?.benefits?.let {\n'
    '                append("Health benefits include: ")\n'
    '                append(it.take(3).joinToString(", "))\n'
    '                append(". ")\n'
    '            }\n'
    '        } else {\n'
    '            result.objectInfo?.let {\n'
    '                append(it.description).append(". ")\n'
    '            }\n'
    '        }\n'
    '        // Add price info\n'
    '        result.prices?.let {\n'
    '            append("Local market price: Rupees ${it.localMarketMin} "\n'
    '            append("to ${it.localMarketMax} ${it.priceUnit}. ")\n'
    '            append("Online price: Rupees ${it.onlineMin} "\n'
    '            append("to ${it.onlineMax} ${it.priceUnit}. ")\n'
    '        }\n'
    '    }\n'
    '    tts.speak(speechText, TextToSpeech.QUEUE_FLUSH, null, null)\n'
    '}'
)
pdf.body_text(
    'The TTS button has a sound wave icon and provides an accessibility-friendly way to get '
    'scan results. The TTS engine is shut down in onDestroy() to release resources.'
)

# ============================================================
# 10. UI/UX DESIGN
# ============================================================
pdf.add_page()
pdf.chapter_title('10. UI/UX Design & Animations')
pdf.sub_title('Design System')
pdf.body_text(
    'The app uses a custom Material Design-inspired design system with a green and blue color '
    'palette, rounded corners, and card-based layouts.'
)
pdf.info_box('Color Palette (colors.xml)',
    'Primary Green: #4CAF50\n'
    'Primary Dark: #388E3C\n'
    'Accent Blue: #2196F3\n'
    'Background: #F5F5F5\n'
    'Card Background: #FFFFFF\n'
    'Text Primary: #212121\n'
    'Text Secondary: #757575\n'
    'Macro Calorie: #FF9800 (Orange)\n'
    'Macro Protein: #F44336 (Red)\n'
    'Macro Carbs: #2196F3 (Blue)\n'
    'Macro Fat: #9C27B0 (Purple)\n'
    'Macro Fiber: #4CAF50 (Green)')
pdf.sub_title('Key UI Components (35 Drawable XML files)')
pdf.bullet('Main gradient background (green to teal)')
pdf.bullet('Hero outer ring with inner circle and gradient fill')
pdf.bullet('AI badge with rounded background')
pdf.bullet('Scan frame overlay for camera')
pdf.bullet('Feature cards with different accent colors (green, blue, pink, gold)')
pdf.bullet('Shutter button with outer glow ring')
pdf.bullet('Macro nutrient cards (calories, protein, carbs, fat, fiber) each with unique colors')
pdf.bullet('Confidence badge (high=green, medium=orange, low=red)')
pdf.bullet('Material Chips for vitamins and minerals')
pdf.sub_title('Animations')
pdf.bullet('Hero image: Continuous floating animation (translationY -15f to 0f, infinite reverse)')
pdf.bullet('Feature cards: Staggered fade-in with TranslationX (200ms delay between each)')
pdf.bullet('AI badge: Shimmer animation effect')
pdf.bullet('Decor elements: Translate animation for visual interest')
pdf.bullet('Button press: Ripple effect (default Material)')
pdf.bullet('Activity transitions: Default fade/slide')

# ============================================================
# 11. BUILD SYSTEM
# ============================================================
pdf.add_page()
pdf.chapter_title('11. Build System & Dependencies')
pdf.sub_title('Root build.gradle')
pdf.code_block(
    'buildscript {\n'
    '    dependencies {\n'
    '        classpath("com.android.tools.build:gradle:8.5.2")\n'
    '        classpath("org.jetbrains.kotlin:kotlin-gradle-plugin:1.9.24")\n'
    '    }\n'
    '}'
)
pdf.sub_title('app/build.gradle Configuration')
pdf.code_block(
    'android {\n'
    '    namespace "com.smartscanai.app"\n'
    '    compileSdk 35\n'
    '    defaultConfig {\n'
    '        applicationId "com.smartscanai.app"\n'
    '        minSdk 26\n'
    '        targetSdk 35\n'
    '        versionCode 3\n'
    '        versionName "1.2"\n'
    '        buildConfigField("String", "OPENAI_API_KEY", \'"<key>"\')\n'
    '    }\n'
    '    signingConfigs {\n'
    '        release {\n'
    '            storeFile file("smartscanai.jks")\n'
    '        }\n'
    '    }\n'
    '}'
)
pdf.sub_title('Full Dependency List')
pdf.code_block(
    'androidx.core:core-ktx:1.12.0\n'
    'androidx.appcompat:appcompat:1.6.1\n'
    'com.google.android.material:material:1.11.0\n'
    'androidx.activity:activity-ktx:1.10.1\n'
    'androidx.camera:camera-camera2:1.4.2\n'
    'androidx.camera:camera-lifecycle:1.4.2\n'
    'androidx.camera:camera-view:1.4.2\n'
    'androidx.lifecycle:lifecycle-runtime-ktx:2.8.7\n'
    'org.jetbrains.kotlinx:kotlinx-coroutines-android:1.8.1\n'
    'com.squareup.okhttp3:okhttp:4.12.0\n'
    'com.google.code.gson:gson:2.11.0\n'
    'com.github.bumptech.glide:glide:4.16.0'
)

# ============================================================
# 12. SECURITY
# ============================================================
pdf.add_page()
pdf.chapter_title('12. Security Considerations')
pdf.sub_title('Identified Security Notes')
pdf.bullet('OpenAI API key is hardcoded in app/build.gradle as a buildConfigField', indent=5)
pdf.bullet('Keystore password set to "123456" in signing config', indent=5)
pdf.bullet('apiKey is stored as a plain string in BuildConfig (can be decompiled from APK)', indent=5)
pdf.ln(1)
pdf.sub_sub_title('Recommendations for Production:')
pdf.bullet('Move API key to a backend proxy server - never embed API keys in mobile apps')
pdf.bullet('Use Android Keystore System or EncryptedSharedPreferences for any secrets')
pdf.bullet('Implement API key rotation and usage monitoring')
pdf.bullet('Use ProGuard/R8 obfuscation (proguard-rules.pro exists but only keeps model classes)')
pdf.bullet('Implement user authentication if scaling to multi-user')
pdf.ln(2)
pdf.sub_title('Current Protections')
pdf.bullet('usesCleartextTraffic="false" in AndroidManifest (enforces HTTPS only)')
pdf.bullet('ProGuard keeps data model classes (NutritionData, ScanResult, etc.)')
pdf.bullet('Minimum SDK 26 ensures modern security features')

# ============================================================
# 13. FILE INVENTORY
# ============================================================
pdf.add_page()
pdf.chapter_title('13. Complete File Inventory')
pdf.sub_title('Kotlin Source Files (src/main/java/com/smartscanai/app/)')
files_kotlin = [
    ('MainActivity.kt', '57 lines', 'Home screen with animations'),
    ('CameraActivity.kt', '181 lines', 'CameraX capture with flash/flip'),
    ('ResultActivity.kt', '385 lines', 'Dynamic result UI with TTS'),
    ('service/AIService.kt', '273 lines', 'OpenAI integration, Base64, JSON parsing'),
    ('model/NutritionData.kt', '47 lines', 'Data models (ScanResult, etc.)'),
    ('data/NutritionDatabase.kt', '318 lines', 'Offline nutrition DB for 25+ items'),
]
pdf.set_font('Helvetica', 'B', 8)
pdf.set_fill_color(230, 240, 255)
pdf.set_text_color(25, 60, 120)
pdf.cell(55, 5, 'File', 1, 0, 'C', fill=True)
pdf.cell(20, 5, 'Lines', 1, 0, 'C', fill=True)
pdf.cell(115, 5, 'Purpose', 1, 1, 'C', fill=True)
pdf.set_font('Helvetica', '', 8)
pdf.set_text_color(30, 30, 30)
for f, lines, purpose in files_kotlin:
    pdf.cell(55, 4.5, f, 1)
    pdf.cell(20, 4.5, lines, 1)
    pdf.cell(115, 4.5, purpose, 1)
    pdf.ln()
pdf.ln(3)

pdf.sub_title('Layout Files (res/layout/)')
files_layout = [
    ('activity_main.xml', '298 lines', 'Home screen layout'),
    ('activity_camera.xml', '154 lines', 'Camera UI with preview and controls'),
    ('activity_result.xml', '1405 lines', 'Full result display layout'),
]
pdf.set_font('Helvetica', 'B', 8)
pdf.set_fill_color(230, 240, 255)
pdf.set_text_color(25, 60, 120)
pdf.cell(55, 5, 'File', 1, 0, 'C', fill=True)
pdf.cell(20, 5, 'Lines', 1, 0, 'C', fill=True)
pdf.cell(115, 5, 'Purpose', 1, 1, 'C', fill=True)
pdf.set_font('Helvetica', '', 8)
pdf.set_text_color(30, 30, 30)
for f, lines, purpose in files_layout:
    pdf.cell(55, 4.5, f, 1)
    pdf.cell(20, 4.5, lines, 1)
    pdf.cell(115, 4.5, purpose, 1)
    pdf.ln()
pdf.ln(3)

pdf.sub_title('Other Key Files')
files_other = [
    ('app/build.gradle', '91 lines', 'App module config, dependencies, signing'),
    ('build.gradle (root)', '5 lines', 'Root build with AGP and Kotlin plugins'),
    ('settings.gradle', '18 lines', 'Project settings, repository config'),
    ('AndroidManifest.xml', '46 lines', 'Permissions, activities, app config'),
    ('strings.xml', '15 lines', 'App string resources'),
    ('colors.xml', '23 lines', 'Color palette'),
    ('themes.xml', '21 lines', 'Material theme and chip style'),
    ('proguard-rules.pro', '4 lines', 'Keep rules for model classes'),
]
pdf.set_font('Helvetica', 'B', 8)
pdf.set_fill_color(230, 240, 255)
pdf.set_text_color(25, 60, 120)
pdf.cell(55, 5, 'File', 1, 0, 'C', fill=True)
pdf.cell(20, 5, 'Lines', 1, 0, 'C', fill=True)
pdf.cell(115, 5, 'Purpose', 1, 1, 'C', fill=True)
pdf.set_font('Helvetica', '', 8)
pdf.set_text_color(30, 30, 30)
for f, lines, purpose in files_other:
    pdf.cell(55, 4.5, f, 1)
    pdf.cell(20, 4.5, lines, 1)
    pdf.cell(115, 4.5, purpose, 1)
    pdf.ln()
pdf.ln(3)

pdf.sub_title('Drawable Resources (35 XML files)')
pdf.body_text('35 custom shape/vector drawables including: gradient backgrounds, button shapes, icon vectors (arrow back, flash on/off, camera flip, launcher icons), hero ring, scan frame, macro nutrient cards, feature cards, badges, chips, and emoji circle.')

# Save
output_path = '/mnt/d/Manish saini/Manish/B Tech/Projects/Image Scan Project/SmartScan_AI_Full_Project_Documentation.pdf'
pdf.output(output_path)
print(f"PDF generated successfully: {output_path}")
print(f"Total pages: {pdf.page_no()}")
