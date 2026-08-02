from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font('Helvetica','I',8)
            self.set_text_color(120,120,120)
            self.cell(0,8,'SmartScan AI - Build Process (Step-by-Step)',0,1,'C')
            self.set_draw_color(200,200,200)
            self.line(10,14,200,14)
            self.ln(4)
    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica','I',8)
        self.set_text_color(120,120,120)
        self.cell(0,10,f'Page {self.page_no()}',0,0,'C')
    def stitle(self, num, text):
        self.set_font('Helvetica','B',13)
        self.set_text_color(25,60,120)
        self.cell(0,9,f'Step {num}: {text}',0,1,'L')
        self.set_draw_color(25,60,120)
        self.line(10,self.get_y(),200,self.get_y())
        self.ln(3)
    def heading(self, text):
        self.set_font('Helvetica','B',9.5)
        self.set_text_color(50,90,150)
        self.cell(0,6,text,0,1,'L')
        self.ln(1)
    def body(self, text):
        self.set_font('Helvetica','',9.5)
        self.set_text_color(30,30,30)
        self.multi_cell(0,5,text)
        self.ln(2)
    def bullet(self, text):
        self.set_font('Helvetica','',9.5)
        self.set_text_color(30,30,30)
        x=self.get_x()
        self.set_x(x+8)
        self.cell(4,5,'-',0,0)
        self.multi_cell(0,5,text)
        self.ln(0.8)
    def code(self, text):
        self.set_font('Courier','',8)
        self.set_text_color(20,20,20)
        self.set_fill_color(240,240,245)
        self.multi_cell(0,4.5,text,fill=True)
        self.ln(2)
    def ibox(self, title, content):
        self.set_fill_color(230,240,255)
        self.set_draw_color(25,60,120)
        self.set_font('Helvetica','B',9)
        self.set_text_color(25,60,120)
        self.cell(0,6,f'  {title}',1,1,'L',fill=True)
        self.set_font('Helvetica','',9)
        self.set_text_color(30,30,30)
        self.set_x(12)
        self.multi_cell(186,4.5,content,1,fill=True)
        self.ln(3)

pdf = PDF('P','mm','A4')
pdf.set_auto_page_break(auto=True, margin=20)

# Cover
pdf.add_page()
pdf.ln(50)
pdf.set_font('Helvetica','B',26)
pdf.set_text_color(25,60,120)
pdf.cell(0,14,'SmartScan AI',0,1,'C')
pdf.set_font('Helvetica','',16)
pdf.set_text_color(50,90,150)
pdf.cell(0,10,'Build Process - Step by Step',0,1,'C')
pdf.ln(6)
pdf.set_draw_color(25,60,120)
pdf.line(55,pdf.get_y(),155,pdf.get_y())
pdf.ln(6)
pdf.set_font('Helvetica','',11)
pdf.set_text_color(80,80,80)
pdf.cell(0,7,'From Project Setup to APK Generation',0,1,'C')
pdf.cell(0,7,'Companion Guide for Interview Preparation',0,1,'C')
pdf.ln(12)
pdf.set_font('Helvetica','I',9)
pdf.set_text_color(140,140,140)
pdf.cell(0,6,'Android | Kotlin | CameraX | OpenAI GPT-4o-mini',0,1,'C')
pdf.cell(0,6,'B.Tech Project - 2024-2025',0,1,'C')

# TOC
pdf.add_page()
pdf.set_font('Helvetica','B',15)
pdf.set_text_color(25,60,120)
pdf.cell(0,12,'Contents',0,1,'L')
pdf.line(10,pdf.get_y(),200,pdf.get_y())
pdf.ln(4)
steps_list = [
    'Set up Android Studio project with Kotlin',
    'Configure build.gradle with all dependencies',
    'Design layouts in XML (Main, Camera, Result screens)',
    'Create data models for API response parsing',
    'Build the NutritionDatabase (offline cache)',
    'Implement CameraActivity with CameraX',
    'Build AIService with OkHttp + OpenAI integration',
    'Create ResultActivity to render scan results',
    'Add Text-to-Speech functionality',
    'Implement fallback and error handling',
    'Design drawable resources (shapes, gradients, icons)',
    'Configure AndroidManifest with permissions',
    'Sign and generate release APK/AAB',
]
for i, s in enumerate(steps_list, 1):
    pdf.set_font('Helvetica','',9.5)
    pdf.set_text_color(60,60,60)
    pdf.cell(0,6,f'  {i:2d}. {s}',0,1,'L')

# Define all steps
step1_title = "Set up Android Studio Project with Kotlin"
step1_body = (
    "Create a new Android project in Android Studio. Choose 'Empty Views Activity' with Kotlin language. "
    "Set package name as com.smartscanai.app. Use minimum SDK API 26 (Android 8.0) for broad device coverage "
    "and modern API support. The project automatically generates a root build.gradle, app/build.gradle, "
    "settings.gradle, gradle.properties, AndroidManifest.xml, MainActivity.kt, and activity_main.xml.\n\n"
    "Enable ViewBinding in app/build.gradle under android block:\n"
    "  android { buildFeatures { viewBinding = true } }\n"
    "This generates type-safe binding classes for all XML layouts, eliminating findViewById calls."
)

step2_title = "Configure build.gradle with All Dependencies"
step2_body = (
    "Add all required dependencies to app/build.gradle under the dependencies block:\n\n"
    "CameraX:\n"
    "  implementation 'androidx.camera:camera-camera2:1.4.2'\n"
    "  implementation 'androidx.camera:camera-lifecycle:1.4.2'\n"
    "  implementation 'androidx.camera:camera-view:1.4.2'\n\n"
    "Networking and JSON:\n"
    "  implementation 'com.squareup.okhttp3:okhttp:4.12.0'\n"
    "  implementation 'com.google.code.gson:gson:2.11.0'\n\n"
    "Async:\n"
    "  implementation 'org.jetbrains.kotlinx:kotlinx-coroutines-android:1.8.1'\n\n"
    "Image Loading:\n"
    "  implementation 'com.github.bumptech.glide:glide:4.16.0'\n\n"
    "UI:\n"
    "  implementation 'com.google.android.material:material:1.11.0'\n"
    "  implementation 'androidx.activity:activity-ktx:1.10.1'\n"
    "  implementation 'androidx.lifecycle:lifecycle-runtime-ktx:2.8.7'\n\n"
    "Add the OpenAI API key as a buildConfigField:\n"
    "  buildConfigField(\"String\", \"OPENAI_API_KEY\", '\"sk-...\"')"
)

step3_title = "Design Layouts in XML"
step3_body = (
    "Create three layout files:\n\n"
    "activity_main.xml (298 lines): Animated home screen with ConstraintLayout. "
    "Contains hero ImageView with floating animation, AI badge, 4 feature cards using CardView "
    "with 20dp radius and elevation, and a glowing 'Scan Now' MaterialButton. "
    "Uses nested layouts for decorative ring and gradient backgrounds.\n\n"
    "activity_camera.xml (154 lines): Full-screen camera UI. Contains PreviewView for "
    "camera feed, scan frame overlay (transparent center with dimmed borders), shutter button "
    "(circular ImageButton with ripple effect), flash toggle, camera flip button, and back button.\n\n"
    "activity_result.xml (1405 lines): Complex scrolling result page. Contains header "
    "image area, confidence badge, item name with emoji, quick stats row with 4 colored macro cards, "
    "nutrition facts table, vitamins/minerals ChipGroup, health benefits section, "
    "storage/cooking tips cards, and two price cards for local market and online prices."
)

step4_title = "Create Data Models for API Response Parsing"
step4_body = (
    "Create NutritionData.kt with 4 data classes for Gson deserialization of the OpenAI JSON response:\n\n"
    "  data class ScanResult(\n"
    "    val name: String?, val confidence: String?,\n"
    "    val emoji: String?, val isFood: Boolean?,\n"
    "    val nutrition: NutritionData?,\n"
    "    val objectInfo: ObjectInfo?,\n"
    "    val prices: PriceInfo?)\n\n"
    "  data class NutritionData(\n"
    "    val calories: String?, val protein: String?,\n"
    "    val carbs: String?, val fat: String?,\n"
    "    val fiber: String?, val vitamins: List<String>?,\n"
    "    val minerals: List<String>?, val benefits: List<String>?,\n"
    "    val origin: String?, val storageTips: String?,\n"
    "    val cookingTips: String?, val prices: PriceInfo?)\n\n"
    "  data class ObjectInfo(\n"
    "    val description: String?, val features: List<String>?,\n"
    "    val uses: List<String>?, val brandNote: String?,\n"
    "    val funFact: String?, val whereToBuy: String?)\n\n"
    "  data class PriceInfo(\n"
    "    val localMarketMin: Int?, val localMarketMax: Int?,\n"
    "    val onlineMin: Int?, val onlineMax: Int?,\n"
    "    val priceUnit: String?)\n\n"
    "All fields are nullable to gracefully handle missing data from the AI response."
)

step5_title = "Build the NutritionDatabase (Offline Cache)"
step5_body = (
    "Create NutritionDatabase.kt as a Kotlin singleton object with pre-populated data for "
    "25+ fruits and vegetables. Each item is a NutritionEntry with complete nutrition profile "
    "and INR prices.\n\n"
    "Items stored: Apple, Banana, Orange, Mango, Grapes, Strawberry, Watermelon, Pineapple, "
    "Lemon, Tomato, Carrot, Broccoli, Spinach, Potato, Cucumber, Onion, Garlic, Avocado, "
    "Blueberry, Papaya, Pomegranate, Kiwi, Corn, Pear, Peach.\n\n"
    "Implementation: Use HashMap<String, NutritionEntry> for O(1) lookups. Expose via "
    "getEntry(name: String): NutritionEntry? function. Case-insensitive key matching "
    "against the AI-identified item name. If found, local data overrides AI-generated data."
)

step6_title = "Implement CameraActivity with CameraX"
step6_body = (
    "Create CameraActivity.kt (181 lines). Key implementation steps:\n\n"
    "1. Check CAMERA permission at runtime. If denied, request via ActivityCompat.requestPermissions.\n"
    "2. Initialize ProcessCameraProvider.getInstance() in onCreate.\n"
    "3. Create Preview use case with Preview.SurfaceProvider from binding.previewView.\n"
    "4. Create ImageCapture use case with CaptureMode.MAX_QUALITY.\n"
    "5. Bind both use cases to lifecycle using cameraProvider.bindToLifecycle.\n"
    "6. Shutter button: create temp file in externalCacheDir, call imageCapture.takePicture, "
    "pass file path to ResultActivity via Intent on success.\n"
    "7. Flash toggle: imageCapture.camera?.cameraControl?.enableTorch.\n"
    "8. Camera flip: toggle CameraSelector between DEFAULT_BACK_CAMERA and DEFAULT_FRONT_CAMERA."
)

step7_title = "Build AIService with OkHttp + OpenAI Integration"
step7_body = (
    "Create AIService.kt (273 lines) as a Kotlin singleton object. This is the core AI engine.\n\n"
    "Main function: suspend fun analyzeImage(imagePath: String): ScanResult\n\n"
    "Processing steps inside:\n"
    "  1. Load bitmap from file using BitmapFactory.decodeFile\n"
    "  2. Scale image: max dimension capped at 512px, maintaining aspect ratio\n"
    "  3. Compress to JPEG at 70% quality into ByteArrayOutputStream\n"
    "  4. Base64 encode using android.util.Base64.encodeToString with NO_WRAP flag\n"
    "  5. Build JSON payload with system prompt and user message containing base64 image URL\n"
    "  6. Send POST request via OkHttp to https://api.openai.com/v1/chat/completions\n"
    "     with Authorization: Bearer API_KEY header\n"
    "  7. Parse response with Gson.fromJson into ScanResult\n"
    "  8. Check NutritionDatabase for local data enrichment\n"
    "  9. Return ScanResult or getMockResult on failure\n\n"
    "System prompt instructs AI to return ONLY valid JSON with object name, confidence rating, "
    "emoji, isFood boolean, and appropriate nutrition or object info plus pricing data."
)

step8_title = "Create ResultActivity to Render Scan Results"
step8_body = (
    "Create ResultActivity.kt (385 lines). This receives the image path from CameraActivity, "
    "launches AIService.analyzeImage via lifecycleScope.launch, and populates the UI.\n\n"
    "Flow:\n"
    "  1. Get image_path from intent.getStringExtra\n"
    "  2. Show loading indicator ProgressBar\n"
    "  3. Launch coroutine: lifecycleScope.launch with withContext(Dispatchers.IO)\n"
    "  4. Once result arrives, call renderResult on main thread\n\n"
    "renderResult populates:\n"
    "  - Header image via Glide.with(this).load(path).centerCrop.into(imageView)\n"
    "  - Confidence badge: green for high, orange for medium, red for low\n"
    "  - Item name with emoji\n"
    "  - IF food: quick stats row with colored macro cards for calories, protein, "
    "carbs, fiber; nutrition facts table with progress bars; vitamins/minerals as "
    "Material ChipGroup; health benefits as bulleted list; origin, storage tips, "
    "cooking tips in styled cards\n"
    "  - IF object: category badge, description, features list, uses list, "
    "brand info card, fun fact card, where to buy\n"
    "  - ALWAYS: local market price card in green with INR and online price card in blue"
)

step9_title = "Add Text-to-Speech Functionality"
step9_body = (
    "Integrate Android's built-in TextToSpeech API in ResultActivity.\n\n"
    "Implementation:\n"
    "  1. Initialize in onCreate: tts = TextToSpeech(this) with language set to Locale.US\n"
    "  2. Add speak button click handler that builds a speech string with item name, "
    "nutrition highlights or object description, and prices\n"
    "  3. Call tts.speak(text, TextToSpeech.QUEUE_FLUSH, null, null)\n"
    "  4. Clean up in onDestroy: tts.stop and tts.shutdown\n\n"
    "Speech includes item name, confidence, nutrition per 100g (calories, protein, fiber), "
    "top 3 health benefits for food, or description for objects, and price ranges."
)

step10_title = "Implement Fallback and Error Handling"
step10_body = (
    "Add getMockResult function in AIService returning hardcoded Apple data.\n"
    "Triggered when:\n"
    "  - API key is empty or placeholder text\n"
    "  - HTTP response is 401 or 403 authentication error\n"
    "  - Network call throws exception for timeout, DNS failure, no internet\n\n"
    "CameraActivity runtime permission handling:\n"
    "  - If CAMERA permission denied, call requestPermissions\n"
    "  - If permanently denied, show Snackbar directing to Settings\n\n"
    "ResultActivity null-safe rendering:\n"
    "  - Use safe calls with ?.let for optional fields\n"
    "  - Use Elvis operator ?: for default values like unknown\n"
    "  - Conditional rendering with if (isFood) showNutrition else showObjectInfo"
)

step11_title = "Design Drawable Resources (Shapes, Gradients, Icons)"
step11_body = (
    "Create 35 XML drawable files in res/drawable for all visual styling:\n\n"
    "Backgrounds: bg_main_gradient (green-teal gradient), bg_button_green, bg_button_glow, "
    "bg_button_white, bg_scan_frame (transparent center for camera overlay)\n\n"
    "Hero section: bg_hero_outer_ring, bg_hero_inner, bg_hero_gradient\n\n"
    "Feature cards: bg_feature_card (default), bg_feature_card_blue, "
    "bg_feature_card_pink, bg_feature_card_gold\n\n"
    "Macro cards: bg_macro_calories, bg_macro_protein, bg_macro_carbs, "
    "bg_macro_fat, bg_macro_fiber with distinct colors\n\n"
    "Icons: ic_arrow_back, ic_flash_off, ic_flash_on, ic_camera_flip, "
    "ic_launcher_background, ic_launcher_foreground\n\n"
    "Each uses shape tag with gradient, corners, solid, or stroke. Pure vector - no bitmap images."
)

step12_title = "Configure AndroidManifest with Permissions"
step12_body = (
    "In AndroidManifest.xml (46 lines), declare:\n\n"
    "  <uses-permission android:name=\"android.permission.CAMERA\" />\n"
    "  - Required for camera preview and photo capture\n"
    "  - Dangerous permission - runtime request on API 23 and above\n\n"
    "  <uses-permission android:name=\"android.permission.INTERNET\" />\n"
    "  - Required for OpenAI API calls\n"
    "  - Normal permission - auto-granted at install time\n\n"
    "Register all 3 activities with proper intent filters.\n"
    "Set android:usesCleartextTraffic=false to enforce HTTPS only.\n"
    "Set theme to MaterialComponents.DayNight.NoActionBar for Material Design."
)

step13_title = "Sign and Generate Release APK/AAB"
step13_body = (
    "Create a release keystore:\n"
    "  keytool -genkey -v -keystore smartscanai.jks -alias key0 -keyalg RSA -keysize 2048 -validity 10000\n\n"
    "Configure signing in app/build.gradle signingConfigs block with keystore file, passwords, and alias.\n"
    "Enable minification in release buildType with ProGuard rules.\n\n"
    "Generate APK: Build menu -> Build Bundle(s) / APK(s) -> Build APK(s)\n"
    "  Output: app/build/outputs/apk/release/app-release.apk\n\n"
    "Generate AAB: Build menu -> Build Bundle(s) / APK(s) -> Build Bundle(s)\n"
    "  Output: app/build/outputs/bundle/release/app-release.aab\n\n"
    "AAB is required for Google Play Store. APK is for direct installation.\n"
    "Both are 5-8MB with ProGuard optimization enabled."
)

steps = [
    (step1_title, step1_body),
    (step2_title, step2_body),
    (step3_title, step3_body),
    (step4_title, step4_body),
    (step5_title, step5_body),
    (step6_title, step6_body),
    (step7_title, step7_body),
    (step8_title, step8_body),
    (step9_title, step9_body),
    (step10_title, step10_body),
    (step11_title, step11_body),
    (step12_title, step12_body),
    (step13_title, step13_body),
]

# ============================================================
# SECTION: Tech Stack Summary
# ============================================================
pdf.add_page()
pdf.set_font('Helvetica','B',16)
pdf.set_text_color(25,60,120)
pdf.cell(0,12,'Tech Stack Summary',0,1,'L')
pdf.line(10,pdf.get_y(),200,pdf.get_y())
pdf.ln(6)

tech_stack = [
    ('Category', 'Technology', 'Version', 'Purpose'),
    ('Language', 'Kotlin', '1.9.24', 'All app logic and UI code'),
    ('Build System', 'Gradle', '9.0 / 8.4', 'Build automation and dependency management'),
    ('Android Plugin', 'AGP', '8.5.2', 'Android build support'),
    ('Min SDK', 'API 26', 'Android 8.0', 'Minimum supported devices'),
    ('Target SDK', 'API 35', 'Android 15', 'Target platform'),
    ('UI Framework', 'Material Design', '1.11.0', 'Cards, buttons, chips, themes'),
    ('Camera', 'CameraX', '1.4.2', 'Camera preview and image capture'),
    ('AI Model', 'OpenAI GPT-4o-mini', '-', 'Image analysis and object identification'),
    ('HTTP Client', 'OkHttp', '4.12.0', 'API communication with OpenAI'),
    ('JSON Parsing', 'Gson', '2.11.0', 'Parse AI responses into data classes'),
    ('Async', 'Kotlin Coroutines', '1.8.1', 'Background thread operations'),
    ('Image Loading', 'Glide', '4.16.0', 'Efficient image display in results'),
    ('View Binding', 'AndroidX ViewBinding', '-', 'Type-safe view access'),
    ('Layouts', 'XML', '-', 'UI structure definition'),
    ('TTS', 'Android TextToSpeech', 'Built-in', 'Audio readout of results'),
    ('Local Data', 'In-memory Singleton DB', '-', '25+ fruit/veg nutrition profiles'),
]

col_w = [30, 45, 30, 85]
pdf.set_font('Helvetica','B',8.5)
pdf.set_fill_color(230,240,255)
pdf.set_text_color(25,60,120)
for j, h in enumerate(tech_stack[0]):
    pdf.cell(col_w[j], 6, h, 1, 0, 'C', fill=True)
pdf.ln()
pdf.set_font('Helvetica','',8)
pdf.set_text_color(30,30,30)
for row in tech_stack[1:]:
    for j, val in enumerate(row):
        if j == 3:
            pdf.set_font('Helvetica','',7.5)
        else:
            pdf.set_font('Helvetica','',8)
        pdf.cell(col_w[j], 5.5, val, 1, 0, 'L')
    pdf.ln()

# ============================================================
# SECTION: All Languages Used
# ============================================================
pdf.ln(4)
pdf.set_font('Helvetica','B',13)
pdf.set_text_color(25,60,120)
pdf.cell(0,9,'Languages Used',0,1,'L')
pdf.line(10,pdf.get_y(),200,pdf.get_y())
pdf.ln(3)

pdf.body(
    'The app uses 2 languages total:\n\n'
    'Kotlin (95% of project) - All source code including 6 Kotlin files:\n'
    '  - MainActivity.kt - Home screen UI and animations\n'
    '  - CameraActivity.kt - CameraX preview and image capture\n'
    '  - ResultActivity.kt - Scan results display and TTS\n'
    '  - AIService.kt - OpenAI integration and image processing\n'
    '  - NutritionData.kt - Data model classes\n'
    '  - NutritionDatabase.kt - Offline nutrition cache\n\n'
    'XML (5% of project) - UI layouts and resources:\n'
    '  - 3 layout files: activity_main.xml, activity_camera.xml, activity_result.xml\n'
    '  - 35 drawable XML files for shapes, gradients, and icons\n'
    '  - 3 value files: strings.xml, colors.xml, themes.xml\n'
    '  - 4 config files: AndroidManifest.xml, proguard-rules.pro, backup_rules.xml, data_extraction_rules.xml\n\n'
    'Zero Java files. Zero other languages.'
)

# ============================================================
# SECTION: All APIs Used
# ============================================================
pdf.add_page()
pdf.set_font('Helvetica','B',16)
pdf.set_text_color(25,60,120)
pdf.cell(0,12,'All APIs Used',0,1,'L')
pdf.line(10,pdf.get_y(),200,pdf.get_y())
pdf.ln(6)

pdf.set_font('Helvetica','B',11)
pdf.set_text_color(50,90,150)
pdf.cell(0,8,'External API (1)',0,1,'L')
pdf.ln(1)

apidata = [
    ('API', 'OpenAI GPT-4o-mini Vision'),
    ('Endpoint', 'POST https://api.openai.com/v1/chat/completions'),
    ('Auth', 'Bearer token via BuildConfig.OPENAI_API_KEY'),
    ('Purpose', 'Image analysis - identifies objects, generates nutrition data, descriptions, and INR prices'),
    ('Model', 'gpt-4o-mini (most cost-effective vision model)'),
    ('Max Tokens', '800 per request'),
    ('Cost', '~$0.00025 per scan (input $0.15/1M + output $0.60/1M tokens)'),
]
pdf.set_font('Helvetica','',9)
pdf.set_text_color(30,30,30)
for label, val in apidata:
    pdf.set_font('Helvetica','B',9)
    pdf.cell(30,5.5,f'{label}:',0,0)
    pdf.set_font('Helvetica','',9)
    pdf.multi_cell(160,5.5,val)
    pdf.ln(1)

pdf.ln(3)
pdf.set_font('Helvetica','B',11)
pdf.set_text_color(50,90,150)
pdf.cell(0,8,'Android Platform APIs (Built-in)',0,1,'L')
pdf.ln(1)

platform_apis = [
    ('CameraX', 'androidx.camera', 'Camera preview, image capture, flash control, lens switching'),
    ('TextToSpeech', 'android.speech.tts', 'Audio readout of scan results'),
    ('Lifecycle + Coroutines', 'androidx.lifecycle', 'Lifecycle-aware async operations'),
    ('ViewBinding', 'androidx.viewbinding', 'Type-safe XML view access'),
    ('BitmapFactory', 'android.graphics', 'Decode image files from disk'),
    ('Base64', 'android.util', 'Encode image bytes for API transmission'),
    ('Intent', 'android.content', 'Pass data between activities'),
    ('Glide (3rd party)', 'com.github.bumptech.glide', 'Efficient image loading and caching'),
    ('OkHttp (3rd party)', 'com.squareup.okhttp3', 'HTTP client for OpenAI API'),
    ('Gson (3rd party)', 'com.google.code.gson', 'JSON serialization/deserialization'),
]
for lib, pkg, purpose in platform_apis:
    pdf.set_font('Helvetica','B',8.5)
    pdf.set_text_color(30,30,30)
    pdf.cell(30,5,lib,0,0)
    pdf.set_font('Courier','',7.5)
    pdf.cell(55,5,pkg,0,0)
    pdf.set_font('Helvetica','',8)
    pdf.multi_cell(105,5,purpose)
    pdf.ln(0.5)

pdf.ln(2)
pdf.body('No other external APIs are used. All data comes from the OpenAI model, local NutritionDatabase, or mock fallback.')

# ============================================================
# SECTION: Real-World Price System
# ============================================================
pdf.add_page()
pdf.set_font('Helvetica','B',16)
pdf.set_text_color(25,60,120)
pdf.cell(0,12,'Real-World Price System',0,1,'L')
pdf.line(10,pdf.get_y(),200,pdf.get_y())
pdf.ln(6)

pdf.set_font('Helvetica','B',11)
pdf.set_text_color(50,90,150)
pdf.cell(0,8,'System 1: Developer Cost (OpenAI API Pricing)',0,1,'L')
pdf.ln(1)

pdf.body(
    'The app uses gpt-4o-mini, OpenAI most cost-efficient vision model.\n\n'
    'Cost breakdown per scan:\n'
    '  - Input: 380 tokens x $0.15/1M = $0.000057\n'
    '    (100 system prompt + 20 user text + 260 image tokens)\n'
    '  - Output: 250 tokens x $0.60/1M = $0.00015\n'
    '    (JSON response with nutrition, prices, descriptions)\n'
    '  - Total per scan: ~$0.000207 (1/5000th of a cent)\n\n'
    'Monthly estimates:\n'
    '  - 1,000 scans: $0.21\n'
    '  - 10,000 scans: $2.07\n'
    '  - 100,000 scans: $20.70\n\n'
    'Cost optimization techniques used:\n'
    '  - Image resized to max 512px (reduces image tokens from 1000+ to 260)\n'
    '  - JPEG compressed to 70% quality (reduces file size by 80%)\n'
    '  - max_tokens=800 limits response length\n'
    '  - Structured JSON prompt avoids verbose explanations\n'
    '  - Local NutritionDatabase serves 25+ items with zero API cost'
)

pdf.ln(2)
pdf.set_font('Helvetica','B',11)
pdf.set_text_color(50,90,150)
pdf.cell(0,8,'System 2: User-Facing Prices (INR Display)',0,1,'L')
pdf.ln(1)

pdf.body(
    'The app displays Indian Rupee (INR) prices for all scanned items. '
    'These come from 3 sources:\n\n'
    'Source 1 - AI Generated (primary):\n'
    '  The system prompt instructs GPT-4o-mini to return realistic INR market prices '
    'based on its training data. The AI knows typical Indian rates for fruits, '
    'vegetables, and common objects.\n'
    '  JSON format:\n'
    '    "prices": {\n'
    '      "localMarketMin": 100,    "localMarketMax": 200,\n'
    '      "onlineMin": 150,          "onlineMax": 300,\n'
    '      "priceUnit": "per kg"\n'
    '    }\n\n'
    'Source 2 - Local NutritionDatabase (fallback):\n'
    '  25+ items have hardcoded price ranges verified from Indian market data.\n'
    '  Examples: Apple Rs 100-200/kg, Banana Rs 30-60/dozen, Mango Rs 50-150/kg.\n\n'
    'Source 3 - Mock Data (emergency):\n'
    '  If API is unavailable, getMockResult returns hardcoded Apple prices.\n\n'
    'UI Display:\n'
    '  - Local Market card: green themed, shows Rs range per unit\n'
    '  - Online card: blue themed, shows Amazon/Flipkart estimate\n'
    '  - Disclaimer: "Prices vary by season, location, and market"\n\n'
    'To get REAL live prices in production, integrate external APIs like:\n'
    '  - OGD Platform India (data.gov.in) - free mandi price data\n'
    '  - Agmarknet API - government agricultural market prices\n'
    '  - BigBasket / Amazon affiliate APIs - real e-commerce prices'
)

# ============================================================
# BUILD STEPS
# ============================================================
for i, (title, body) in enumerate(steps, 1):
    pdf.add_page()
    pdf.stitle(i, title)
    pdf.body(body)

# Summary page
pdf.add_page()
pdf.set_font('Helvetica','B',16)
pdf.set_text_color(25,60,120)
pdf.cell(0,12,'Build Summary',0,1,'L')
pdf.line(10,pdf.get_y(),200,pdf.get_y())
pdf.ln(6)
pdf.ibox('Total Build Steps', '13 steps from project creation to APK generation')
pdf.ibox('Key Files Created',
    'Kotlin source files: 6 (MainActivity, CameraActivity, ResultActivity,\n'
    '  AIService, NutritionData, NutritionDatabase)\n'
    'XML layouts: 3 (activity_main, activity_camera, activity_result)\n'
    'XML drawables: 35 (shapes, gradients, icons)\n'
    'XML configs: 4 (AndroidManifest, strings, colors, themes)')
pdf.ibox('Build Output',
    'APK size: 5-8MB with ProGuard optimization\n'
    'AAB size: 4-6MB for Play Store distribution\n'
    'Min SDK: 26 (Android 8.0 Oreo)\n'
    'Target SDK: 35 (Android 15)')
pdf.set_font('Helvetica','',9)
pdf.set_text_color(100,100,100)
pdf.cell(0,5,'Total estimated effort: 4-6 hours for first build',0,1,'L')
pdf.cell(0,5,'Source lines: approximately 2,500 (Kotlin + XML combined)',0,1,'L')

out = '/mnt/d/Manish saini/Manish/B Tech/Projects/Image Scan Project/SmartScan_AI_Build_Process.pdf'
pdf.output(out)
print(f'Done: {out}')
print(f'Pages: {pdf.page_no()}')
