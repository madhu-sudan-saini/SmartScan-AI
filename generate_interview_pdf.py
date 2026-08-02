from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font('Helvetica', 'I', 8)
            self.set_text_color(120, 120, 120)
            self.cell(0, 8, 'SmartScan AI - Top 20 Interview Questions', 0, 1, 'C')
            self.set_draw_color(200, 200, 200)
            self.line(10, 14, 200, 14)
            self.ln(4)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def section_title(self, num, question):
        self.set_font('Helvetica', 'B', 12)
        self.set_text_color(25, 60, 120)
        self.cell(0, 8, f'Q{num}. {question}', 0, 1, 'L')
        self.ln(1)

    def sub_heading(self, text):
        self.set_font('Helvetica', 'B', 9)
        self.set_text_color(50, 90, 150)
        self.cell(0, 6, text, 0, 1, 'L')
        self.ln(1)

    def answer(self, text):
        self.set_font('Helvetica', '', 9.5)
        self.set_text_color(30, 30, 30)
        self.multi_cell(0, 5, text)
        self.ln(2)

    def code_block(self, text):
        self.set_font('Courier', '', 8)
        self.set_text_color(20, 20, 20)
        self.set_fill_color(240, 240, 245)
        self.multi_cell(0, 4, text, fill=True)
        self.ln(2)

    def bullet(self, text, indent=10):
        self.set_font('Helvetica', '', 9.5)
        self.set_text_color(30, 30, 30)
        x = self.get_x()
        self.set_x(x + indent)
        self.cell(4, 5, '-', 0, 0)
        self.multi_cell(0, 5, text)
        self.ln(0.5)


pdf = PDF('P', 'mm', 'A4')
pdf.set_auto_page_break(auto=True, margin=20)

# ============================================================
# COVER PAGE
# ============================================================
pdf.add_page()
pdf.ln(50)
pdf.set_font('Helvetica', 'B', 26)
pdf.set_text_color(25, 60, 120)
pdf.cell(0, 14, 'SmartScan AI', 0, 1, 'C')
pdf.set_font('Helvetica', '', 16)
pdf.set_text_color(50, 90, 150)
pdf.cell(0, 10, 'Top 20 Interview Questions & Answers', 0, 1, 'C')
pdf.ln(8)
pdf.set_draw_color(25, 60, 120)
pdf.line(50, pdf.get_y(), 160, pdf.get_y())
pdf.ln(8)
pdf.set_font('Helvetica', '', 11)
pdf.set_text_color(80, 80, 80)
pdf.cell(0, 7, 'Android + Kotlin + CameraX + OpenAI GPT-4o-mini', 0, 1, 'C')
pdf.cell(0, 7, 'B.Tech Project - 2024-2025', 0, 1, 'C')
pdf.ln(20)
pdf.set_font('Helvetica', 'I', 9)
pdf.set_text_color(140, 140, 140)
pdf.cell(0, 6, 'Prepared for interview preparation', 0, 1, 'C')
pdf.cell(0, 6, 'Package: com.smartscanai.app  |  v1.2  |  Min SDK: 26  |  Target SDK: 35', 0, 1, 'C')

# ============================================================
# TABLE OF CONTENTS
# ============================================================
pdf.add_page()
pdf.set_font('Helvetica', 'B', 16)
pdf.set_text_color(25, 60, 120)
pdf.cell(0, 12, 'Table of Contents', 0, 1, 'L')
pdf.set_draw_color(25, 60, 120)
pdf.line(10, pdf.get_y(), 200, pdf.get_y())
pdf.ln(6)

questions = [
    ("Architecture & Design", [
        "Explain the complete architecture of your app.",
        "Why did you choose Kotlin over Java for this project?",
        "How does CameraX work and why did you choose it over Camera2 API?",
        "Explain the app flow from launch to result display.",
    ]),
    ("AI & Image Processing", [
        "Why did you choose GPT-4o-mini over other vision models?",
        "How does your image preprocessing pipeline work before sending to OpenAI?",
        "How do you handle API failures, network errors, or rate limits?",
        "What is the cost per scan and how did you optimize it?",
    ]),
    ("Pricing & Data", [
        "How do you get real-world prices for scanned items?",
        "Explain the local NutritionDatabase - what does it store and why?",
    ]),
    ("Technical Implementation", [
        "How does Text-to-Speech work in your app?",
        "How do you handle configuration changes like screen rotation?",
        "Explain how Kotlin Coroutines are used in this project.",
        "How does Glide contribute to your app's performance?",
        "Explain the Base64 image encoding process and why it's needed.",
    ]),
    ("Android Specific", [
        "What Android permissions does your app use and why?",
        "Explain your build.gradle configuration choices (minSdk, targetSdk, etc.).",
        "How does ViewBinding work and why did you use it?",
    ]),
    ("Production & Security", [
        "What security concerns exist in your current implementation?",
        "How would you scale this app for production deployment?",
    ]),
]

toc_num = 1
pdf.set_font('Helvetica', 'B', 10)
for section, qs in questions:
    pdf.set_text_color(50, 90, 150)
    pdf.cell(0, 7, section, 0, 1, 'L')
    for i, q in enumerate(qs, 1):
        pdf.set_text_color(60, 60, 60)
        pdf.set_x(20)
        pdf.set_font('Helvetica', '', 9)
        pdf.cell(0, 5.5, f'  Q{toc_num}. {q[:90]}...' if len(q) > 90 else f'  Q{toc_num}. {q}', 0, 1, 'L')
        toc_num += 1
    pdf.ln(2)

# ============================================================
# QUESTIONS & ANSWERS
# ============================================================
q_num = 1

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "Explain the complete architecture of your app.")
q_num += 1

pdf.answer(
    "SmartScan AI follows a 4-layer architecture with strict separation of concerns:"
)

pdf.sub_heading("Layer 1 - UI Layer")
pdf.answer(
    "Contains 3 Activities: MainActivity (animated home screen with Scan Now button), "
    "CameraActivity (CameraX camera preview with shutter, flash, and lens flip controls), "
    "and ResultActivity (dynamically renders nutrition data, object info, and prices in "
    "Material Design card-based UI). Uses ViewBinding for type-safe view access."
)

pdf.sub_heading("Layer 2 - Camera Layer")
pdf.answer(
    "Uses Android CameraX library (camera-camera2, camera-lifecycle, camera-view). "
    "ProcessCameraProvider binds Preview and ImageCapture use cases to the lifecycle. "
    "Captured photos are saved to external cache directory with UUID filenames."
)

pdf.sub_heading("Layer 3 - Service Layer")
pdf.answer(
    "AIService is a Kotlin singleton object that handles: image preprocessing (resize to "
    "512px, compress to 70% JPEG quality), Base64 encoding, HTTP communication with OpenAI "
    "via OkHttp, JSON response parsing via Gson, and fallback mock data generation. All "
    "network operations run on Dispatchers.IO using Kotlin Coroutines."
)

pdf.sub_heading("Layer 4 - Data Layer")
pdf.answer(
    "Two data sources: (1) OpenAI GPT-4o-mini Vision API for AI-powered identification and "
    "data generation, (2) Local NutritionDatabase with 25+ pre-populated fruit/vegetable "
    "nutrition profiles for instant offline results. Data models (ScanResult, NutritionData, "
    "ObjectInfo, PriceInfo) define the schema. The app checks local DB first before calling "
    "the API for faster response on known items."
)

pdf.sub_heading("Data Flow:")
pdf.code_block(
    "User taps Scan Now -> MainActivity\n"
    "  -> CameraActivity (CameraX preview)\n"
    "    -> User taps shutter -> photo captured to cache\n"
    "      -> AIService.analyzeImage(imagePath)\n"
    "        -> Decode bitmap -> resize to 512px -> compress JPEG 70% -> Base64 encode\n"
    "          -> POST to api.openai.com/v1/chat/completions with gpt-4o-mini\n"
    "            -> Parse JSON response into ScanResult\n"
    "              -> Check NutritionDatabase for local cache (if applicable)\n"
    "                -> Return ScanResult to ResultActivity\n"
    "                  -> Render cards: quick stats, nutrition table, vitamins chips,\n"
    "                     prices (local + online INR), health benefits, TTS button"
)

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "Why did you choose Kotlin over Java for this project?")
q_num += 1

pdf.answer(
    "I chose Kotlin over Java for several technical and practical reasons:"
)
pdf.bullet("Null Safety: Kotlin's type system eliminates NullPointerException at compile time. The entire app uses nullable types (String?) only where API responses may be null, with safe calls (?.) and the Elvis operator (?:) for fallbacks.")
pdf.bullet("Coroutines: Kotlin Coroutines with withContext(Dispatchers.IO) made async API calls trivial. In Java, we would need RxJava or AsyncTask which are more verbose and error-prone.")
pdf.bullet("Data Classes: The ScanResult, NutritionData, ObjectInfo, and PriceInfo data classes are declared in 47 lines. In Java, equivalent POJOs with getters, setters, equals(), hashCode(), and toString() would be 200+ lines.")
pdf.bullet("Singleton Pattern: AIService is a Kotlin object - thread-safe singleton in one line. Java would require synchronized blocks or double-checked locking.")
pdf.bullet("Less Boilerplate: Kotlin reduces code by ~40% compared to Java. For example, ViewBinding in Kotlin is val binding = ActivityMainBinding.inflate(layoutInflater) vs Java requiring findViewById for every view.")
pdf.bullet("Modern Android Standard: Google officially recommends Kotlin as the primary language for Android development. All modern libraries (Jetpack Compose, Room, Navigation) have first-class Kotlin support.")
pdf.bullet("Interoperability: Kotlin compiles to JVM bytecode and works seamlessly with existing Java libraries like OkHttp and Gson used in this project.")

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "How does CameraX work and why did you choose it over Camera2 API?")
q_num += 1

pdf.answer(
    "CameraX is a Jetpack library that provides a consistent, easy-to-use API for camera "
    "functionality across all Android versions (API 21+). It abstracts away the complexity "
    "of Camera2 API."
)

pdf.sub_heading("How CameraX Works in This App:")
pdf.answer(
    "1. ProcessCameraProvider.getInstance() gets the singleton camera provider.\n"
    "2. Preview use case is created with a SurfaceProvider tied to PreviewView.\n"
    "3. ImageCapture use case is configured with CaptureMode.MAX_QUALITY.\n"
    "4. Both use cases are bound to the activity's lifecycle via cameraProvider.bindToLifecycle().\n"
    "5. CameraX automatically handles: camera open/close, device rotation, lifecycle events.\n"
    "6. Flash is toggled via imageCapture.camera?.cameraControl?.enableTorch(true/false).\n"
    "7. Camera flip cycles through available camera selectors (front -> back)."
)

pdf.sub_heading("Why CameraX over Camera2:")
pdf.bullet("Lifecycle-Aware: CameraX automatically opens/closes camera based on Activity/Fragment lifecycle. Camera2 requires manual lifecycle management.")
pdf.bullet("Less Code: CameraX achieved the camera feature in ~60 lines. Camera2 would need 200+ lines with CameraManager, CameraDevice callbacks, CameraCaptureSession, etc.")
pdf.bullet("Device Consistency: CameraX handles device-specific quirks internally. Camera2 requires extensive device testing and workarounds.")
pdf.bullet("Use Case Model: CameraX uses a clean UseCase pattern (Preview, ImageCapture, ImageAnalysis, VideoCapture). Camera2 uses a complex state machine with CaptureRequest builders.")
pdf.bullet("Future-Proof: CameraX is Google's recommended camera solution going forward, with ongoing improvements and extensions (like CameraX Extensions for HDR, Portrait, Night modes).")

pdf.answer(
    "The trade-off: Camera2 gives more fine-grained control (manual sensor parameters, raw capture, "
    "multi-camera streams). For this app's use case (single photo capture), CameraX is the right choice."
)

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "Explain the app flow from launch to result display.")
q_num += 1

pdf.sub_heading("Step 1: MainActivity (Home Screen)")
pdf.answer(
    "App launches into MainActivity. An animated hero image floats continuously using ObjectAnimator. "
    "Four feature cards fade in with staggered delays (200ms, 400ms, 600ms, 700ms). User taps the "
    "glowing 'Scan Now' button which navigates to CameraActivity."
)

pdf.sub_heading("Step 2: CameraActivity (Image Capture)")
pdf.answer(
    "CameraX provides a live preview. The user can: toggle flash on/off, switch between front/back "
    "camera, or tap the shutter button. On shutter tap, CameraX captures a full-resolution JPEG photo "
    "saved to external cache with a random UUID filename. The file path is passed to ResultActivity "
    "via Intent extra."
)

pdf.sub_heading("Step 3: AIService (AI Analysis)")
pdf.answer(
    "ResultActivity.onCreate() launches a coroutine that calls AIService.analyzeImage(imagePath):\n"
    "  1. Load image from disk via BitmapFactory.decodeFile()\n"
    "  2. Resize proportionally to max 512px dimension\n"
    "  3. Compress to JPEG at 70% quality\n"
    "  4. Encode to Base64 string\n"
    "  5. Build HTTP POST request to OpenAI API with system prompt + base64 image\n"
    "  6. Send request via OkHttp on Dispatchers.IO\n"
    "  7. Parse JSON response using Gson into ScanResult data class\n"
    "  8. Optionally check NutritionDatabase for local data enrichment\n"
    "  9. Return ScanResult or fall back to getMockResult() on failure"
)

pdf.sub_heading("Step 4: ResultActivity (Results Display)")
pdf.answer(
    "Once ScanResult is received, ResultActivity dynamically populates the UI:\n"
    "  - Header: Shows the captured photo (loaded via Glide), item name, emoji, confidence badge\n"
    "  - If Food: Quick stats row (calories/protein/fiber), nutrition facts table, vitamins & minerals "
    "chips, health benefits list, origin + storage + cooking tips cards\n"
    "  - If Object: Description, key features list, common uses, brand info, fun fact, where to buy\n"
    "  - Both: Price cards - LOCAL MARKET (green, INR range) and ONLINE (blue, INR range)\n"
    "  - TTS button: Reads all result details aloud using Android TextToSpeech"
)

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "Why did you choose GPT-4o-mini over other vision models?")
q_num += 1

pdf.answer(
    "I evaluated several options before selecting GPT-4o-mini:"
)

pdf.sub_heading("Comparison with Other Models:")
pdf.code_block(
    "Model               | Cost (Input)       | Vision Quality   | Speed      |\n"
    "--------------------|--------------------|------------------|------------|\n"
    "GPT-4o              | $2.50 / 1M tokens  | Best             | Moderate   |\n"
    "GPT-4o-mini         | $0.15 / 1M tokens  | Very Good        | Fastest    |\n"
    "GPT-4 Turbo         | $10.00 / 1M tokens | Good             | Slow       |\n"
    "Claude 3 Haiku      | $0.25 / 1M tokens  | Good             | Fast       |\n"
    "Gemini 1.5 Flash    | $0.075 / 1M tokens | Good             | Fast       |\n"
    "Gemini 1.5 Pro      | $1.25 / 1M tokens  | Very Good        | Moderate   |"
)

pdf.sub_heading("Reasons for GPT-4o-mini:")
pdf.bullet("Cost Efficiency: $0.15/M input tokens is 16.7x cheaper than GPT-4o. At ~460 tokens per scan, each scan costs ~$0.000069 for input. Output is $0.60/M tokens (~300 tokens = $0.00018). Total per scan: ~$0.00025.")
pdf.bullet("Vision Quality: Despite being 'mini', GPT-4o-mini uses the same vision encoder as GPT-4o. It accurately identifies fruits, vegetables, and everyday objects with high confidence. The difference is mainly in its reasoning depth, which is sufficient for object identification.")
pdf.bullet("Speed: GPT-4o-mini has the fastest response time among vision models (~1-2 seconds). This is critical for a mobile app UX - users expect instant results after scanning.")
pdf.bullet("JSON Mode: Reliably returns structured JSON as instructed in the system prompt, which is essential for parsing into our data classes.")
pdf.bullet("Availability: Widely available through OpenAI API with no waitlist, unlike some newer models.")

pdf.sub_heading("Limitations Acknowledged:")
pdf.answer(
    "GPT-4o-mini may occasionally hallucinate nutrition values or prices for very rare items. "
    "The confidence rating (high/medium/low) helps users gauge reliability. The local "
    "NutritionDatabase overrides AI results for common items where we have verified data."
)

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "How does your image preprocessing pipeline work before sending to OpenAI?")
q_num += 1

pdf.answer(
    "The preprocessing pipeline optimizes the captured image for efficient API communication "
    "while preserving enough quality for accurate AI analysis. It runs on Dispatchers.IO."
)

pdf.sub_heading("Step-by-Step Pipeline:")
pdf.code_block(
    "Input: File path to full-resolution JPEG (e.g., 12MP = 4000x3000, ~3-5MB)\n"
    "  |\n"
    "  v\n"
    "1. BitmapFactory.decodeFile(imagePath)\n"
    "   - Loads the image into a Bitmap object\n"
    "   - Uses default RGB_565 config for smaller memory footprint\n"
    "  |\n"
    "  v\n"
    "2. Calculate scale ratio\n"
    "   - Find max dimension: max(bitmap.width, bitmap.height)\n"
    "   - If maxDimension > 512:\n"
    "       scale = 512.0 / maxDimension\n"
    "       newWidth = (bitmap.width * scale).toInt()\n"
    "       newHeight = (bitmap.height * scale).toInt()\n"
    "   - Else: use original dimensions\n"
    "  |\n"
    "  v\n"
    "3. Bitmap.createScaledBitmap(original, newWidth, newHeight, true)\n"
    "   - Bilinear filtering for smooth downscaling\n"
    "   - Maintains aspect ratio\n"
    "  |\n"
    "  v\n"
    "4. Compress to JPEG at 70% quality\n"
    "   stream = ByteArrayOutputStream()\n"
    "   scaled.compress(Bitmap.CompressFormat.JPEG, 70, stream)\n"
    "   - Typical output: 50-150KB (vs 3-5MB original)\n"
    "  |\n"
    "  v\n"
    "5. Base64 encode\n"
    "   Base64.encodeToString(stream.toByteArray(), Base64.NO_WRAP)\n"
    "   - Single line, no line wrapping\n"
    "   - Prepended with data:image/jpeg;base64, in the API request\n"
    "  |\n"
    "  v\n"
    "Output: Base64 string (~70-200KB) ready for OpenAI API"
)

pdf.sub_heading("Why These Specific Choices:")
pdf.bullet("512px max: OpenAI charges per image token. A 512px image uses ~260 tokens vs ~800+ tokens for 1024px. Testing showed 512px is sufficient for accurate object identification.")
pdf.bullet("70% JPEG quality: Provides the best size/quality trade-off. Below 50%, compression artifacts can confuse the AI (especially for subtle differences between similar fruits). Above 90%, file size doubles with negligible accuracy improvement.")
pdf.bullet("Base64.NO_WRAP: Avoids newline characters in the base64 string, which would break the JSON request body.")

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "How do you handle API failures, network errors, or rate limits?")
q_num += 1

pdf.answer(
    "The app implements a multi-layered fallback strategy to ensure users always see results "
    "even when the API is unavailable."
)

pdf.sub_heading("Fallback Mechanism (in AIService):")
pdf.code_block(
    "suspend fun analyzeImage(imagePath: String): ScanResult {\n"
    "    return withContext(Dispatchers.IO) {\n"
    "        if (BuildConfig.OPENAI_API_KEY.isEmpty() ||\n"
    "            BuildConfig.OPENAI_API_KEY == \"YOUR_API_KEY\") {\n"
    "            return@withContext getMockResult()\n"
    "        }\n"
    "        try {\n"
    "            // 1. Image preprocessing (resize, compress, base64)\n"
    "            // 2. Build HTTP request\n"
    "            // 3. Execute POST via OkHttp\n"
    "            val response = client.newCall(request).execute()\n"
    "            \n"
    "            if (!response.isSuccessful) {\n"
    "                // HTTP 401/403 = auth error -> fallback\n"
    "                return@withContext getMockResult()\n"
    "            }\n"
    "            \n"
    "            // 4. Parse JSON response\n"
    "            // 5. Check NutritionDatabase for local enrichment\n"
    "            // 6. Return result\n"
    "            \n"
    "        } catch (e: Exception) {\n"
    "            // Network timeout, DNS failure, socket error\n"
    "            return@withContext getMockResult()\n"
    "        }\n"
    "    }\n"
    "}"
)

pdf.sub_heading("Mock Data (getMockResult()):")
pdf.answer(
    "Returns a hardcoded ScanResult for an 'Apple' with full nutrition data and prices. "
    "This ensures the app is always demonstrable even without an internet connection or "
    "valid API key. The UI displays normally - the user sees an apple scan result."
)

pdf.sub_heading("Current Limitations:")
pdf.bullet("No retry mechanism with exponential backoff for transient failures.")
pdf.bullet("No user-facing error messages - silent fallback to mock data.")
pdf.bullet("No queue system - if a scan fails, user must tap shutter again.")
pdf.bullet("No offline indicator - user doesn't know if result is from AI or mock.")

pdf.sub_heading("Production Improvements:")
pdf.bullet("Implement retry with exponential backoff (3 attempts: 1s, 2s, 4s delays).")
pdf.bullet("Show a Snackbar: 'Network unavailable - showing cached/demo result'.")
pdf.bullet("Add a queue with WorkManager for background retry when network returns.")
pdf.bullet("Cache successful API responses in Room database for true offline use.")

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "What is the cost per scan and how did you optimize it?")
q_num += 1

pdf.answer(
    "The cost per scan using GPT-4o-mini is extremely low: approximately $0.00025 per scan "
    "(1/40th of a cent USD). Here's the detailed breakdown:"
)

pdf.sub_heading("Cost Breakdown per Scan:")
pdf.code_block(
    "Input (request):\n"
    "  System prompt text:  ~100 tokens\n"
    "  User message text:   ~20 tokens\n"
    "  Image (512px, 70%):  ~260 tokens\n"
    "  Total input:         ~380 tokens\n"
    "  Cost: 380 / 1,000,000 * $0.15 = $0.000057\n"
    "\n"
    "Output (response):\n"
    "  JSON response:       ~200-300 tokens\n"
    "  Cost: 250 / 1,000,000 * $0.60 = $0.00015\n"
    "\n"
    "Total per scan: ~$0.000207\n"
    "\n"
    "Monthly estimate:\n"
    "  1,000 scans/month = $0.21\n"
    "  10,000 scans/month = $2.07\n"
    "  100,000 scans/month = $20.70"
)

pdf.sub_heading("Optimizations Applied:")
pdf.bullet("Image Resize to 512px: Without resizing, a 12MP photo (4000x3000) would use ~1,000+ image tokens costing ~$0.00015 just for the image. At 512px, image cost drops to ~$0.000039 - a 4x reduction.")
pdf.bullet("JPEG Compression at 70%: Reduces file size by ~80% with minimal quality loss. Smaller base64 strings mean faster upload and lower token counts.")
pdf.bullet("max_tokens=800: Limits response length. The AI could otherwise generate 1000+ tokens of verbose explanations, doubling output cost.")
pdf.bullet("Structured JSON Prompt: The system prompt instructs the AI to return ONLY valid JSON without markdown or explanations. This reduces output tokens by ~30-50% compared to verbose responses.")
pdf.bullet("Local NutritionDatabase: For 25+ common items, the app can serve results instantly from local cache without any API call, reducing cost to zero for these items.")

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "How do you get real-world prices for scanned items?")
q_num += 1

pdf.answer(
    "The app has two pricing systems: one for the user-facing display and one for the developer's API costs."
)

pdf.sub_heading("User-Facing Prices (Displayed in INR):")
pdf.answer(
    "Prices are generated by the AI model itself. The system prompt instructs GPT-4o-mini to return "
    "realistic Indian Rupee (INR) market prices based on its training data. The AI has knowledge of "
    "typical prices for fruits, vegetables, and common objects in Indian markets."
)

pdf.code_block(
    '"prices": {\n'
    '    "localMarketMin": 100,     // Minimum local market price\n'
    '    "localMarketMax": 200,     // Maximum local market price\n'
    '    "onlineMin": 150,           // Minimum online (Amazon/Flipkart) price\n'
    '    "onlineMax": 300,           // Maximum online price\n'
    '    "priceUnit": "per kg"       // Unit of measurement\n'
    '}'
)

pdf.sub_heading("How Prices Are Displayed:")
pdf.bullet("Local Market Price: Green-themed card showing range (e.g., 'Rs 100 - Rs 200 per kg') with a shop icon.")
pdf.bullet("Online Price: Blue-themed card showing range (e.g., 'Rs 150 - Rs 300 per kg') with a truck/delivery icon.")
pdf.bullet("Disclaimer: 'Prices vary by season, location, and market' displayed below price cards.")
pdf.bullet("The UI uses the Rupee symbol via the PriceInfo data class and string formatting.")

pdf.sub_heading("Local NutritionDatabase Fallback:")
pdf.answer(
    "For the 25+ items stored locally, prices are hardcoded with verified ranges. For example:\n"
    "- Apple: Local Rs 100-200/kg, Online Rs 150-300/kg\n"
    "- Banana: Local Rs 30-60/dozen, Online Rs 50-100/dozen\n"
    "- Mango: Local Rs 50-150/kg, Online Rs 80-200/kg\n\n"
    "These prices are sourced from typical Indian market rates and can be updated by editing "
    "the NutritionEntry constants in NutritionDatabase.kt."
)

pdf.sub_heading("Accuracy & Limitations:")
pdf.answer(
    "Prices are estimates, not real-time quotes. The AI generates prices based on its training "
    "data which may be months old. For production, a real pricing API (like BigBasket, Amazon, "
    "or local mandi price APIs) would be integrated. Currently, the disclaimer makes this clear to users."
)

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "Explain the local NutritionDatabase - what does it store and why?")
q_num += 1

pdf.answer(
    "NutritionDatabase is a Kotlin singleton object containing pre-populated nutrition profiles "
    "for 25+ common fruits and vegetables. It acts as a zero-latency offline cache."
)

pdf.sub_heading("What It Stores (per item):")
pdf.code_block(
    "For each of 25+ items:\n"
    "  - calories, protein, carbs, fat, fiber (per 100g)\n"
    "  - vitamins list (e.g., Vitamin C, Vitamin A)\n"
    "  - minerals list (e.g., Potassium, Magnesium)\n"
    "  - health benefits (3-5 bullet points)\n"
    "  - origin (geographic region)\n"
    "  - storage tips\n"
    "  - cooking tips\n"
    "  - local market price (INR range)\n"
    "  - online price (INR range)\n"
    "  - price unit (per kg, per dozen, etc.)"
)

pdf.sub_heading("Items Covered:")
pdf.answer(
    "Fruits (15): Apple, Banana, Orange, Mango, Grapes, Strawberry, Watermelon, Pineapple, "
    "Lemon, Blueberry, Papaya, Pomegranate, Kiwi, Pear, Peach\n\n"
    "Vegetables (10): Tomato, Carrot, Broccoli, Spinach, Potato, Cucumber, Onion, Garlic, "
    "Avocado, Corn"
)

pdf.sub_heading("Why It Exists:")
pdf.bullet("Zero Latency: For common items, results appear instantly without any network call. The user sees nutrition data as soon as the camera captures the image.")
pdf.bullet("Offline Functionality: The app works without internet for these 25+ items. Critical for users with limited connectivity.")
pdf.bullet("Cost Savings: Every local DB hit saves $0.00025 in API costs. At scale, this adds up significantly.")
pdf.bullet("Data Accuracy: Pre-verified nutrition data from reliable sources is more accurate than AI-generated values for common items. The AI may hallucinate slightly different values each time.")
pdf.bullet("Consistency: Local data ensures the same item always shows the same nutrition facts, building user trust.")

pdf.sub_heading("How It's Used in the App Flow:")
pdf.code_block(
    "1. AIService analyzes image via OpenAI API\n"
    "2. API returns item name (e.g., 'Apple')\n"
    "3. App checks NutritionDatabase.getEntry(\"Apple\")\n"
    "4. If found: use local data (more accurate, zero cost)\n"
    "5. If not found: use AI-generated data from API response\n"
    "6. Result is merged and returned to ResultActivity"
)

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "How does Text-to-Speech work in your app?")
q_num += 1

pdf.answer(
    "The app uses Android's built-in TextToSpeech API to read scan results aloud, providing "
    "an accessibility-friendly way to consume nutrition and object information."
)

pdf.sub_heading("Implementation Details:")

pdf.code_block(
    "// Initialization in ResultActivity.onCreate()\n"
    "private lateinit var tts: TextToSpeech\n"
    "\n"
    "tts = TextToSpeech(this) { status ->\n"
    "    if (status == TextToSpeech.SUCCESS) {\n"
    "        tts.language = Locale.US\n"
    "        tts.setSpeechRate(1.0f)\n"
    "        tts.setPitch(1.0f)\n"
    "    }\n"
    "}"
)

pdf.code_block(
    "// Button click handler\n"
    "binding.speakButton.setOnClickListener {\n"
    "    val speechText = buildString {\n"
    "        appendLine(\"Scan result: ${result.name}\")\n"
    "        if (result.isFood) {\n"
    "            appendLine(\"Category: Food\")\n"
    "            appendLine(\"Nutrition per 100 grams:\")\n"
    "            appendLine(\"${result.nutrition.calories} calories\")\n"
    "            appendLine(\"${result.nutrition.protein} of protein\")\n"
    "            appendLine(\"${result.nutrition.carbs} of carbohydrates\")\n"
    "            appendLine(\"${result.nutrition.fiber} of fiber\")\n"
    "            appendLine(\"Health benefits include: \")\n"
    "            result.nutrition.benefits?.take(3)\n"
    "                ?.joinToString(\", \")?.let { appendLine(it) }\n"
    "        } else {\n"
    "            appendLine(\"Category: Object\")\n"
    "            appendLine(result.objectInfo.description)\n"
    "        }\n"
    "        result.prices?.let {\n"
    "            appendLine(\"Price: Rs ${it.localMarketMin} to \"\n"
    "                + \"${it.localMarketMax} ${it.priceUnit} at local markets\")\n"
    "            appendLine(\"Online: Rs ${it.onlineMin} to \"\n"
    "                + \"${it.onlineMax} ${it.priceUnit}\")\n"
    "        }\n"
    "    }\n"
    "    tts.speak(speechText, TextToSpeech.QUEUE_FLUSH, null, null)\n"
    "}"
)

pdf.code_block(
    "// Cleanup in onDestroy()\n"
    "override fun onDestroy() {\n"
    "    tts.stop()\n"
    "    tts.shutdown()\n"
    "    super.onDestroy()\n"
    "}"
)

pdf.sub_heading("Key Design Decisions:")
pdf.bullet("QUEUE_FLUSH: Each tap starts fresh, stopping any ongoing speech. Prevents overlapping audio.")
pdf.bullet("Locale.US: Ensures consistent English pronunciation. Indian English (Locale.forLanguageTag(\"en-IN\")) was tested but had inconsistent TTS engine support across devices.")
pdf.bullet("buildString: Efficiently constructs the speech text without multiple string concatenations.")
pdf.bullet("take(3): Limits health benefits to 3 to keep speech concise and avoid overwhelming the user.")

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "How do you handle configuration changes like screen rotation?")
q_num += 1

pdf.answer(
    "Currently, configuration changes like screen rotation are handled by Android's default "
    "behavior: the Activity is destroyed and recreated. This is an area with known limitations "
    "in the current implementation."
)

pdf.sub_heading("Current Behavior:")
pdf.bullet("MainActivity: On rotation, animations restart. Since no ongoing operations, this is acceptable.")
pdf.bullet("CameraActivity: CameraX automatically handles lifecycle rebinding. The camera preview is re-established after rotation. However, any in-progress photo capture would be lost if rotation occurs mid-capture.")
pdf.bullet("ResultActivity: If rotation occurs while the AI analysis coroutine is running, the coroutine is cancelled (since it's launched in lifecycleScope) and the user sees a blank screen.")

pdf.sub_heading("Why This Is Acceptable (for now):")
pdf.answer(
    "The app is designed as a B.Tech project/demo, not a production app with millions of users. "
    "For a demo scenario, users typically hold the phone in portrait mode and don't rotate it "
    "during the brief scanning process (camera -> AI analysis -> results)."
)

pdf.sub_heading("How I Would Fix It in Production:")
pdf.bullet("Save ScanResult to ViewModel: Use AndroidX ViewModel with SavedStateHandle. The ViewModel survives configuration changes, so the scan result is preserved across rotations.")
pdf.bullet("lifecycleScope.launchWhenStarted: Instead of launching coroutines in onCreate, use launchWhenStarted which pauses (doesn't cancel) coroutines when the Activity goes through onStop.")
pdf.bullet("ViewBinding Re-inflation: After rotation, the new Activity instance re-inflates the layout and rebinds views. Data is restored from the ViewModel.")
pdf.bullet("CameraX + Rotation: Set the Preview's targetRotation to the display rotation so captured photos have correct orientation regardless of device position.")

pdf.code_block(
    "// Production fix using ViewModel\n"
    "class ResultViewModel : ViewModel() {\n"
    "    private val _result = MutableLiveData<ScanResult?>()\n"
    "    val result: LiveData<ScanResult?> = _result\n"
    "\n"
    "    fun analyzeImage(path: String) {\n"
    "        viewModelScope.launch {\n"
    "            _result.value = AIService.analyzeImage(path)\n"
    "        }\n"
    "    }\n"
    "}\n"
    "\n"
    "// In ResultActivity:\n"
    "val viewModel: ResultViewModel by viewModels()\n"
    "viewModel.result.observe(this) { result ->\n"
    "    // Update UI - survives rotation\n"
    "    renderResult(result)\n"
    "}"
)

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "Explain how Kotlin Coroutines are used in this project.")
q_num += 1

pdf.answer(
    "Kotlin Coroutines are used throughout the app for all asynchronous operations, primarily "
    "the network call to OpenAI API. They replace the need for callbacks, RxJava, or AsyncTask."
)

pdf.sub_heading("Where Coroutines Are Used:")

pdf.sub_heading("1. AIService.analyzeImage() - The Core Network Call")
pdf.code_block(
    "suspend fun analyzeImage(imagePath: String): ScanResult {\n"
    "    return withContext(Dispatchers.IO) {\n"
    "        // Image loading (I/O operation)\n"
    "        val bitmap = BitmapFactory.decodeFile(imagePath)\n"
    "        \n"
    "        // Image processing (CPU-intensive)\n"
    "        val scaled = Bitmap.createScaledBitmap(...)\n"
    "        \n"
    "        // Network call (I/O operation)\n"
    "        val response = client.newCall(request).execute()\n"
    "        \n"
    "        // JSON parsing (CPU)\n"
    "        val result = Gson().fromJson(response.body?.string(), ...)\n"
    "        \n"
    "        return@withContext result\n"
    "    }\n"
    "}"
)
pdf.answer(
    "withContext(Dispatchers.IO) switches to the I/O thread pool for image loading and network "
    "operations. The calling coroutine is suspended until the result is ready, without blocking "
    "the main/UI thread."
)

pdf.sub_heading("2. ResultActivity - Launching the Coroutine")
pdf.code_block(
    "// In onCreate or onResume\n"
    "lifecycleScope.launch {\n"
    "    val imagePath = intent.getStringExtra(\"image_path\") ?: return@launch\n"
    "    \n"
    "    // Show loading state\n"
    "    binding.progressBar.visibility = View.VISIBLE\n"
    "    \n"
    "    val result = withContext(Dispatchers.IO) {\n"
    "        AIService.analyzeImage(imagePath)\n"
    "    }\n"
    "    \n"
    "    // Back on main thread\n"
    "    binding.progressBar.visibility = View.GONE\n"
    "    renderResult(result)\n"
    "}"
)
pdf.answer(
    "lifecycleScope.launch is lifecycle-aware. The coroutine is automatically cancelled when the "
    "Activity is destroyed, preventing memory leaks. After the suspend function returns, execution "
    "resumes on the main thread for UI updates."
)

pdf.sub_heading("3. Why Coroutines and Not...")
pdf.bullet("AsyncTask: Deprecated since Android 11. Prone to memory leaks (holds Activity reference). No built-in cancellation.")
pdf.bullet("RxJava: Powerful but complex. Requires learning Observables, Subjects, Disposables, Schedulers. Heavy (~2MB method count).")
pdf.bullet("Threads: Raw Thread or ExecutorService gives no structured concurrency. Manual lifecycle management. Easy to leak threads.")
pdf.bullet("Coroutines: Lightweight (no thread overhead), structured concurrency (parent-child cancellation), lifecycle-aware (lifecycleScope), simple API (suspend/launch/async). Added only ~100KB to APK size.")

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "How does Glide contribute to your app's performance?")
q_num += 1

pdf.answer(
    "Glide is used in ResultActivity to load and display the captured photo in the result header. "
    "It's an image loading library that provides memory and disk caching, efficient decoding, and "
    "lifecycle-aware image loading."
)

pdf.sub_heading("Usage in ResultActivity:")
pdf.code_block(
    "// Load the captured photo into the header ImageView\n"
    "binding.resultHeaderImage.apply {\n"
    "    Glide.with(this@ResultActivity)\n"
    "        .load(imagePath)              // File path of captured photo\n"
    "        .placeholder(R.drawable.bg_scan_frame)  // Loading placeholder\n"
    "        .error(R.drawable.bg_scan_frame)        // Error fallback\n"
    "        .centerCrop()                 // Crop to fill ImageView\n"
    "        .into(this)                   // Target ImageView\n"
    "}"
)

pdf.sub_heading("Why Glide and Not Alternatives:")
pdf.bullet("Memory Efficiency: Glide automatically scales images to the target ImageView size. Picasso loads full-resolution images into memory, which can cause OOM for 12MP photos. Glide's downsampling reduces memory footprint by ~95% for a 100x100dp ImageView.")
pdf.bullet("Disk Caching: Glide caches the resized version to disk. If the user revisits the same result (e.g., after rotation), the image loads instantly from cache without re-decoding.")
pdf.bullet("Lifecycle-Aware: Glide.with() accepts an Activity/Fragment and pauses image loading during onStop(), resuming on onStart(). This prevents unnecessary network/disk I/O when the app is in the background.")
pdf.bullet("Small APK Impact: Glide 4.16.0 adds ~500KB to APK, vs. Coil (~150KB) or Fresco (~2MB). Glide is the standard choice in the Android ecosystem with the best documentation and community support.")
pdf.bullet("Transformation Support: The centerCrop() transformation efficiently fills the ImageView while maintaining aspect ratio, without manual Bitmap manipulation.")

pdf.sub_heading("Performance Impact:")
pdf.answer(
    "Without Glide: Loading a 12MP photo (4000x3000) directly into an ImageView would allocate "
    "~48MB of bitmap memory (4000 * 3000 * 4 bytes = 48MB). This would cause an OutOfMemoryError "
    "on devices with limited heap (many Android devices have 64-128MB heap limits).\n\n"
    "With Glide: The image is downsampled to match the ImageView size (~400x300dp). Allocated "
    "memory: ~480KB (400 * 300 * 4 bytes). That's a 100x reduction in memory usage."
)

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "Explain the Base64 image encoding process and why it's needed.")
q_num += 1

pdf.answer(
    "Base64 encoding is required to transmit the captured image to OpenAI's API within a JSON request body."
)

pdf.sub_heading("Why Base64?")
pdf.answer(
    "OpenAI's chat completion API accepts images as either a URL or a Base64-encoded data URL "
    "embedded directly in the JSON request. Since the image is captured locally on the device "
    "(not hosted on a public URL), we must use the Base64 approach."
)

pdf.sub_heading("The Encoding Process:")
pdf.code_block(
    "1. Compressed JPEG bytes are in a ByteArrayOutputStream\n"
    "2. Convert to byte array: stream.toByteArray()\n"
    "3. Base64 encode: Base64.encodeToString(bytes, Base64.NO_WRAP)\n"
    "4. Prepend MIME type: \"data:image/jpeg;base64,\" + encodedString\n"
    "5. Embed in API request:\n"
    "\n"
    "{\n"
    "  \"messages\": [{\n"
    "    \"role\": \"user\",\n"
    "    \"content\": [\n"
    "      {\"type\": \"text\", \"text\": \"What is this?\"},\n"
    "      {\"type\": \"image_url\", \"image_url\": {\n"
    "        \"url\": \"data:image/jpeg;base64,/9j/4AAQ...\"\n"
    "      }}\n"
    "    ]\n"
    "  }]\n"
    "}"
)

pdf.sub_heading("Key Details:")
pdf.bullet("Base64.NO_WRAP: Prevents line breaks in the base64 string. JSON does not allow unescaped newlines inside strings, so NO_WRAP is essential for valid JSON.")
pdf.bullet("Overhead: Base64 increases file size by ~33% (3 bytes -> 4 ASCII characters). A 100KB JPEG becomes ~133KB of Base64 text.")
pdf.bullet("Memory Consideration: The entire Base64 string is held in memory during the HTTP request. For a typical 100KB JPEG, that's ~133KB in memory - manageable on modern devices.")
pdf.bullet("Alternative: The image could be uploaded to a hosting service (e.g., Firebase Storage, AWS S3) and then the public URL passed to OpenAI. This adds complexity, latency, and cost - Base64 is simpler for a demo app.")

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "What Android permissions does your app use and why?")
q_num += 1

pdf.answer("The app declares two permissions in AndroidManifest.xml:")

pdf.sub_heading("1. CAMERA Permission")
pdf.code_block(
    '<uses-permission android:name="android.permission.CAMERA" />'
)
pdf.answer(
    "This is required to access the device camera hardware for the live preview and photo capture "
    "features. It's a dangerous (runtime) permission on Android 6+ (API 23+), meaning the app must "
    "request it at runtime, not just declare it in the manifest.\n\n"
    "Handling: CameraActivity checks permission on launch. If denied, it requests via "
    "ActivityCompat.requestPermissions(). If the user permanently denies (\"Don't ask again\"), "
    "the app shows a Snackbar directing them to Settings. Without this permission, the camera "
    "preview cannot start and the scan feature is non-functional."
)

pdf.sub_heading("2. INTERNET Permission")
pdf.code_block(
    '<uses-permission android:name="android.permission.INTERNET" />'
)
pdf.answer(
    "Required to communicate with the OpenAI API server at api.openai.com. This is a normal "
    "(install-time) permission on all Android versions - it's automatically granted during "
    "installation and cannot be revoked by the user.\n\n"
    "Without this permission, API calls would fail with a network error, and the app would "
    "fall back to the mock data in getMockResult(). The local NutritionDatabase still works "
    "offline for the 25+ stored items."
)

pdf.sub_heading("Permissions NOT Needed:")
pdf.bullet("READ_EXTERNAL_STORAGE / WRITE_EXTERNAL_STORAGE: The app saves photos to externalCacheDir (context.getExternalFilesDir()), which doesn't require storage permissions on API 19+. On API 29+ (Android 10+), scoped storage makes cache dirs app-private anyway.")
pdf.bullet("ACCESS_NETWORK_STATE: Not explicitly needed. OkHttp handles connectivity checks internally. However, adding this permission could help show user-friendly offline messages.")

pdf.sub_heading("Runtime Permission Flow:")
pdf.code_block(
    "// In CameraActivity.onCreate()\n"
    "if (checkSelfPermission(CAMERA) == PackageManager.PERMISSION_GRANTED) {\n"
    "    startCamera()\n"
    "} else {\n"
    "    requestPermissions(arrayOf(CAMERA), CAMERA_PERMISSION_CODE)\n"
    "}\n"
    "\n"
    "// In onRequestPermissionsResult()\n"
    "if (granted) startCamera()\n"
    "else finish()  // Can't proceed without camera\n"
    ""
)

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "Explain your build.gradle configuration choices.")
q_num += 1

pdf.answer("The build configuration makes specific choices balancing modern features with broad device compatibility.")

pdf.sub_heading("Key Configuration Values:")
pdf.code_block(
    "android {\n"
    "    namespace \"com.smartscanai.app\"\n"
    "    compileSdk 35          // Latest Android 15 SDK\n"
    "    \n"
    "    defaultConfig {\n"
    "        applicationId \"com.smartscanai.app\"\n"
    "        minSdk 26           // Android 8.0 Oreo\n"
    "        targetSdk 35        // Target Android 15\n"
    "        versionCode 3\n"
    "        versionName \"1.2\"\n"
    "    }\n"
    "}"
)

pdf.sub_heading("Why minSdk 26 (Android 8.0 Oreo):")
pdf.bullet("Coverage: API 26 covers ~95%+ of active Android devices. Going lower (e.g., API 21) adds minimal device coverage but significant testing burden.")
pdf.bullet("CameraX Requirement: CameraX works from API 21+, but API 26 provides better camera HAL compatibility and fewer device-specific quirks.")
pdf.bullet("Java 8 Features: API 26+ provides built-in support for Java 8 language features (lambdas, streams, Optional) without desugaring.")
pdf.bullet("Notification Channels: API 26+ allows proper notification channel management (not used currently but good for future features).")
pdf.bullet("Background Execution Limits: API 26+ has background service limits that protect battery life - good practice for any app.")

pdf.sub_heading("Why compileSdk / targetSdk 35:")
pdf.bullet("Latest Features: Access to Android 15 APIs and latest Material Design components.")
pdf.bullet("Play Store Requirement: Google Play requires new apps to target API 31+ (Android 12) and updates to API 33+ (Android 13). API 35 exceeds this requirement.")
pdf.bullet("Library Compatibility: CameraX 1.4.2 and Material 1.11.0 may require higher compileSdk for their latest features.")

pdf.sub_heading("Build Config Field (API Key):")
pdf.code_block(
    "buildConfigField(\"String\", \"OPENAI_API_KEY\", '\"$OPENAI_API_KEY\"')\n"
    "\n"
    "// Accessed in code as:\n"
    "// BuildConfig.OPENAI_API_KEY"
)
pdf.answer(
    "The API key is injected as a build config field. In the actual build, it's hardcoded in the "
    "build.gradle file. In production, this should come from a local.properties file or CI/CD "
    "environment variable (e.g., OPENAI_API_KEY=\"YOUR_KEY\" in gradle.properties, gitignored)."
)

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "How does ViewBinding work and why did you use it?")
q_num += 1

pdf.answer(
    "ViewBinding is a Jetpack feature that generates type-safe binding classes for XML layouts, "
    "eliminating the need for findViewById() calls."
)

pdf.sub_heading("How It Works:")
pdf.answer(
    "For each XML layout file (e.g., activity_main.xml), Android's build system generates a "
    "Binding class (ActivityMainBinding) with direct references to all views that have an ID. "
    "The binding class contains fields like TextView, Button, ImageView with the correct types."
)

pdf.sub_heading("Usage in the App:")
pdf.code_block(
    "// 1. Inflate the binding (instead of setContentView(R.layout.activity_main))\n"
    "private lateinit var binding: ActivityMainBinding\n"
    "binding = ActivityMainBinding.inflate(layoutInflater)\n"
    "setContentView(binding.root)\n"
    "\n"
    "// 2. Access views directly - no findViewById!\n"
    "binding.scanButton.setOnClickListener { ... }\n"
    "binding.heroImage.visibility = View.VISIBLE\n"
    "binding.featureCardTitle.text = \"Smart Recognition\"\n"
    "\n"
    "// 3. Works for nested layouts too\n"
    "binding.confidenceBadge.text = \"High\"\n"
    "binding.nutritionTable.caloriesValue.text = \"52 kcal\""
)

pdf.sub_heading("Enable in build.gradle:")
pdf.code_block(
    "android {\n"
    "    buildFeatures {\n"
    "        viewBinding = true\n"
    "    }\n"
    "}"
)

pdf.sub_heading("Why ViewBinding over Alternatives:")

pdf.sub_heading("vs findViewById():")
pdf.bullet("findViewById is slow (traverses view hierarchy at runtime) and error-prone (ClassCastException if you cast to wrong type). Null if view is in a different layout. ViewBinding is compile-time safe and fast.")
pdf.bullet("A layout with 20+ views (like activity_result.xml with 1405 lines) would require 20+ findViewById calls in Java/Kotlin. ViewBinding generates all of them in one generated class.")

pdf.sub_heading("vs Kotlin Synthetic (deprecated):")
pdf.answer(
    "Kotlin Android Extensions with synthetic view access was the previous Kotlin approach. "
    "It was deprecated by Google because it had issues with: view caching across configurations, "
    "no null safety for views in different layouts, and no Kotlin Multiplatform support."
)

pdf.sub_heading("vs DataBinding:")
pdf.answer(
    "DataBinding is more powerful (allows binding expressions in XML, two-way data binding, "
    "observable fields) but adds compile-time overhead (annotation processing), can slow builds, "
    "and makes debugging harder (errors in XML expressions are cryptic).\n\n"
    "For this project, ViewBinding is the right choice - we keep logic in Kotlin code (not XML "
    "expressions) and don't need the advanced features of DataBinding. ViewBinding is simpler, "
    "faster to build, and Google's recommended default."
)

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "What security concerns exist in your current implementation?")
q_num += 1

pdf.answer(
    "The current implementation has several security concerns that would need to be addressed "
    "before production deployment. These are common issues in student projects."
)

pdf.sub_heading("1. Hardcoded API Key (Critical)")
pdf.code_block(
    '// app/build.gradle\n'
    'buildConfigField("String", "OPENAI_API_KEY", \'"sk-proj-..."\')\n'
    '\n'
    '// Accessed in AIService.kt\n'
    'requestBuilder.addHeader("Authorization", "Bearer ${BuildConfig.OPENAI_API_KEY}")'
)
pdf.answer(
    "The API key is compiled into the APK's BuildConfig class and can be extracted via: "
    "decompiling with jadx/baksmali, inspecting runtime memory, or reading the .aab/.apk "
    "directly. Anyone with the APK can use your key and you'll be charged.\n\n"
    "Fix: Move API calls to a backend proxy server. The Android app calls your server, your "
    "server holds the API key and forwards requests to OpenAI. Users never see the key."
)

pdf.sub_heading("2. Weak Keystore Password")
pdf.code_block(
    'signingConfigs {\n'
    '    release {\n'
    '        storeFile file("smartscanai.jks")\n'
    '        storePassword "123456"\n'
    '        keyPassword "123456"\n'
    '        keyAlias "key0"\n'
    '    }\n'
    '}'
)
pdf.answer(
    "Password '123456' is trivially guessable. Anyone with access to the build files can sign "
    "malicious updates impersonating your app. Fix: Use strong passwords stored in environment "
    "variables or a CI/CD secrets manager."
)

pdf.sub_heading("3. No Input Validation")
pdf.answer(
    "The app trusts the OpenAI API response without validation. A malicious or compromised API "
    "response could inject invalid data that causes crashes or unexpected behavior. Fix: "
    "Add response validation - check all fields are present, types match, and values are "
    "within expected ranges before rendering."
)

pdf.sub_heading("4. No Rate Limiting Protection")
pdf.answer(
    "The app has no rate limiting on the shutter button. A user could rapidly tap and send "
    "hundreds of API calls in minutes, potentially running up unexpected API costs. Fix: "
    "Add debouncing to the shutter button (disable for 2-3 seconds after each capture) and "
    "implement a daily scan limit."
)

pdf.sub_heading("5. Cleartext Traffic Disabled (Good)")
pdf.answer(
    "The manifest includes android:usesCleartextTraffic=\"false\", which enforces HTTPS-only "
    "connections. This is a good security practice that prevents man-in-the-middle attacks on "
    "all network traffic."
)

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "How would you scale this app for production deployment?")
q_num += 1

pdf.answer(
    "Scaling from a B.Tech project to a production app requires changes across architecture, "
    "security, infrastructure, and user experience."
)

pdf.sub_heading("1. Backend Proxy Server (Critical)")
pdf.answer(
    "Create a backend service (Node.js/FastAPI/Spring Boot) that holds the OpenAI API key. The "
    "Android app sends images to the backend, the backend forwards to OpenAI, and returns results. "
    "This: (a) hides the API key from the APK, (b) adds server-side rate limiting and caching, "
    "(c) allows logging and monitoring of API usage."
)

pdf.sub_heading("2. Production Database")
pdf.answer(
    "Replace the in-memory NutritionDatabase with Room (local) + Firebase Firestore or PostgreSQL "
    "(remote). Room provides: compile-time SQL verification, migration support, integration with "
    "Coroutines/Flow, and automatic schema management. A remote DB allows updating nutrition data "
    "without app updates."
)

pdf.sub_heading("3. User Authentication")
pdf.answer(
    "Add Firebase Authentication or Auth0 for user accounts. This enables: per-user scan history, "
    "sync across devices, favorite items, daily nutrition tracking, and usage-based billing if needed."
)

pdf.sub_heading("4. State Management with ViewModel")
pdf.answer(
    "Wrap all Activities with ViewModels that survive configuration changes. Use LiveData or "
    "StateFlow for reactive UI updates. This fixes the rotation bug and makes the app more robust."
)

pdf.sub_heading("5. Error Handling & User Feedback")
pdf.code_block(
    "sealed class UiState {\n"
    "    object Loading : UiState()\n"
    "    data class Success(val result: ScanResult) : UiState()\n"
    "    data class Error(val message: String) : UiState()\n"
    "    object Offline : UiState()\n"
    "}"
)
pdf.answer(
    "Show meaningful error messages instead of silently falling back to mock data. "
    "Options: Snackbar for transient errors, full-screen error state with retry button "
    "for network failures, and an offline banner when the device has no connectivity."
)

pdf.sub_heading("6. Performance Optimization")
pdf.bullet("Image Compression on Background Thread: Use WorkManager to compress images in the background before analysis, especially for slow devices.")
pdf.bullet("Response Caching: Cache API responses in Room so previously scanned items load instantly even offline. Use LRU cache for frequent items.")
pdf.bullet("Lazy Loading: For the 1405-line activity_result.xml, use ViewStub for sections that are not immediately visible (like prices, which appear after a short delay).")

pdf.sub_heading("7. Analytics & Monitoring")
pdf.answer(
    "Add Firebase Analytics to track: popular scans (which fruits/objects), error rates, "
    "average scan time, user retention. Use Firebase Crashlytics for crash reporting. "
    "Monitor OpenAI API usage and costs with alerts."
)

pdf.sub_heading("8. CI/CD Pipeline")
pdf.answer(
    "Set up GitHub Actions for: automated build on every push, unit test execution, lint checks "
    "(detekt/ktlint), APK/AAB generation, and automatic deployment to Firebase App Distribution "
    "or Google Play Console (internal testing track)."
)

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "How would you handle user authentication and scan history?")
q_num += 1

pdf.answer(
    "User authentication and scan history are not implemented in the current version but would "
    "be essential for a production app. Here's how I would implement them:"
)

pdf.sub_heading("Authentication with Firebase Auth:")
pdf.code_block(
    "// Multiple auth providers supported\n"
    "FirebaseAuth auth = FirebaseAuth.getInstance()\n"
    "\n"
    "// Google Sign-In (one tap, high conversion)\n"
    "val gso = GoogleSignInOptions.Builder(GoogleSignInOptions.DEFAULT_SIGN_IN)\n"
    "    .requestIdToken(getString(R.string.default_web_client_id))\n"
    "    .requestEmail()\n"
    "    .build()\n"
    "\n"
    "// Email/Password (for users who prefer it)\n"
    "auth.createUserWithEmailAndPassword(email, password)\n"
    "auth.signInWithEmailAndPassword(email, password)\n"
    "\n"
    "// Anonymous auth (for instant use without sign-up)\n"
    "auth.signInAnonymously()"
)

pdf.sub_heading("Scan History with Firestore:")
pdf.code_block(
    "// Data structure in Cloud Firestore\n"
    "users/{userId}/scans/{scanId} {\n"
    "    itemName: \"Apple\",\n"
    "    confidence: \"high\",\n"
    "    isFood: true,\n"
    "    imageUrl: \"https://...\",  // Stored in Cloud Storage\n"
    "    scannedAt: Timestamp,\n"
    "    nutrition: { calories: \"52 kcal\", ... },\n"
    "    prices: { localMarketMin: 100, ... },\n"
    "    location: GeoPoint (optional, for price comparison)\n"
    "}"
)

pdf.sub_heading("Key Features Enabled:")
pdf.bullet("Scan History: Users can browse all past scans with dates, photos, and results.")
pdf.bullet("Favorites: Bookmark frequently scanned items for quick access.")
pdf.bullet("Nutrition Diary: Track daily nutritional intake across scanned food items.")
pdf.bullet("Price Trends: Show how prices change over time for the same item (requires location data).")
pdf.bullet("Sync Across Devices: Log in on phone and tablet - history syncs automatically.")
pdf.bullet("Offline Support: Scans are saved to local Room DB first, then synced to Firestore when online.")

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "Explain the role of OkHttp in this project.")
q_num += 1

pdf.answer(
    "OkHttp is the HTTP client used to make the API request to OpenAI. It's chosen for its "
    "performance, reliability, and modern feature set."
)

pdf.sub_heading("Implementation Details:")
pdf.code_block(
    "// Create singleton client (reused across calls)\n"
    "private val client = OkHttpClient.Builder()\n"
    "    .connectTimeout(30, TimeUnit.SECONDS)\n"
    "    .readTimeout(60, TimeUnit.SECONDS)\n"
    "    .writeTimeout(30, TimeUnit.SECONDS)\n"
    "    .build()\n"
    "\n"
    "// Build API request\n"
    "val requestBody = RequestBody.create(\n"
    "    MediaType.parse(\"application/json\"),\n"
    "    jsonPayload.toString()\n"
    ")\n"
    "\n"
    "val request = Request.Builder()\n"
    "    .url(\"https://api.openai.com/v1/chat/completions\")\n"
    "    .addHeader(\"Authorization\", \"Bearer ${BuildConfig.OPENAI_API_KEY}\")\n"
    "    .addHeader(\"Content-Type\", \"application/json\")\n"
    "    .post(requestBody)\n"
    "    .build()\n"
    "\n"
    "// Execute (blocking - called from coroutine on IO dispatcher)\n"
    "val response = client.newCall(request).execute()\n"
    "val responseBody = response.body?.string()"
)

pdf.sub_heading("Why OkHttp over Alternatives:")

pdf.sub_heading("vs HttpURLConnection (Java built-in):")
pdf.bullet("OkHttp has automatic retry on connection failures. HttpURLConnection does not.")
pdf.bullet("OkHttp supports HTTP/2 which allows multiplexing (multiple requests over one connection). HTTP/1.1 requires a new connection per request.")
pdf.bullet("OkHttp has built-in response caching (if server supports Cache-Control headers). No manual implementation needed.")
pdf.bullet("OkHttp handles GZIP compression automatically, reducing bandwidth.")

pdf.sub_heading("vs Retrofit:")
pdf.answer(
    "Retrofit is built ON TOP of OkHttp. It adds annotation-based API interface definitions, "
    "automatic JSON conversion (with Gson/Moshi converter), and coroutine-friendly return types. "
    "I chose OkHttp directly because: the app only has ONE API endpoint (no benefit from "
    "Retrofit's declarative APIs), Retrofit adds ~200KB to APK, and direct OkHttp gives more "
    "control over the request/response for debugging."
)

pdf.sub_heading("vs Ktor Client:")
pdf.answer(
    "Ktor Client is Kotlin-native and supports multiplatform, but OkHttp is more battle-tested "
    "in Android ecosystem, has better documentation for Android-specific issues, and integrates "
    "naturally with the existing Java library ecosystem (no additional coroutine wrappers needed)."
)

# ============================================================
pdf.add_page()
pdf.section_title(q_num, "How would you add barcode/QR code scanning to this app?")
q_num += 1

pdf.answer(
    "Adding barcode/QR code scanning would extend the app's functionality beyond visual AI "
    "identification. For example, scanning a product's barcode could look up exact nutritional "
    "information from an open database like Open Food Facts."
)

pdf.sub_heading("Recommended Approach: ML Kit Barcode Scanning")
pdf.answer(
    "Google ML Kit provides on-device barcode scanning that works without internet and is "
    "completely free. It supports: QR codes, EAN-8/13 (product barcodes), UPC-A/E, Code-128, "
    "PDF417, Data Matrix, and more."
)

pdf.sub_heading("Implementation Plan:")
pdf.code_block(
    "// build.gradle dependency\n"
    "implementation 'com.google.mlkit:barcode-scanning:17.3.0'\n"
    "\n"
    "// Integration with CameraX ImageAnalysis\n"
    "val imageAnalysis = ImageAnalysis.Builder()\n"
    "    .setBackpressureStrategy(ImageAnalysis.STRATEGY_KEEP_ONLY_LATEST)\n"
    "    .build()\n"
    "\n"
    "imageAnalysis.setAnalyzer(cameraExecutor) { imageProxy ->\n"
    "    val inputImage = InputImage.fromMediaImage(\n"
    "        imageProxy.image, imageProxy.imageInfo.rotationDegrees\n"
    "    )\n"
    "    \n"
    "    val scanner = BarcodeScanning.getClient()\n"
    "    scanner.process(inputImage)\n"
    "        .addOnSuccessListener { barcodes ->\n"
    "            for (barcode in barcodes) {\n"
    "                when (barcode.valueType) {\n"
    "                    Barcode.TYPE_PRODUCT -> {\n"
    "                        // EAN/UPC barcode -> query Open Food Facts\n"
    "                        val barcodeValue = barcode.rawValue\n"
    "                        lookupNutritionByBarcode(barcodeValue)\n"
    "                    }\n"
    "                    Barcode.TYPE_URL -> {\n"
    "                        // QR code with URL\n"
    "                        openInBrowser(barcode.url.url)\n"
    "                    }\n"
    "                }\n"
    "            }\n"
    "        }\n"
    "        .addOnCompleteListener { imageProxy.close() }\n"
    "}"
)

pdf.sub_heading("Integration with App Architecture:")
pdf.answer(
    "Add a toggle button in CameraActivity to switch between 'AI Scan' mode (current - visual "
    "object recognition) and 'Barcode Scan' mode (ML Kit barcode detection). Barcode results "
    "would flow through the same ResultActivity UI but with data sourced from:\n\n"
    "1. Open Food Facts API (https://world.openfoodfacts.org/api/v2/product/<barcode>.json)\n"
    "   - Free, open database of 3M+ products with complete nutrition info\n"
    "2. Local NutritionDatabase fallback for barcodes we already know\n"
    "3. OpenAI API fallback if neither source has the barcode\n\n"
    "Barcode scan would also enable: price comparison across stores, ingredient analysis "
    "(allergen detection), and packaging date tracking."
)

# ============================================================
# SAVE
# ============================================================
output_path = '/mnt/d/Manish saini/Manish/B Tech/Projects/Image Scan Project/SmartScan_AI_Top_20_Interview_Questions.pdf'
pdf.output(output_path)
print(f"PDF generated successfully: {output_path}")
print(f"Total pages: {pdf.page_no()}")
