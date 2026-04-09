package com.fruitscanai.app.service

import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.util.Base64
import com.fruitscanai.app.BuildConfig
import com.fruitscanai.app.data.NutritionDatabase
import com.fruitscanai.app.model.NutritionData
import com.fruitscanai.app.model.ObjectInfo
import com.fruitscanai.app.model.PriceInfo
import com.fruitscanai.app.model.ScanResult
import com.google.gson.Gson
import com.google.gson.JsonObject
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.RequestBody.Companion.toRequestBody
import java.io.ByteArrayOutputStream
import java.io.File
import java.util.concurrent.TimeUnit

object AIService {

    private const val API_URL = "https://api.openai.com/v1/chat/completions"
    private val client = OkHttpClient.Builder()
        .connectTimeout(30, TimeUnit.SECONDS)
        .readTimeout(60, TimeUnit.SECONDS)
        .build()
    private val gson = Gson()

    fun analyzeImage(imagePath: String): ScanResult {
        val apiKey = BuildConfig.OPENAI_API_KEY
        if (apiKey.isBlank() || apiKey == "your_api_key_here") {
            return getMockResult()
        }

        return try {
            val base64 = imageToBase64Compressed(imagePath)
            analyzeInSingleCall(base64, apiKey)
        } catch (e: Exception) {
            val msg = e.message ?: ""
            if (msg.contains("401") || msg.contains("403")) {
                getMockResult()
            } else {
                ScanResult(
                    success = false,
                    error = "Analysis failed. Please check your internet connection and try again."
                )
            }
        }
    }

    // Compress image to max 512px and 70% JPEG quality before encoding
    private fun imageToBase64Compressed(path: String): String {
        val original = BitmapFactory.decodeFile(path)
            ?: return Base64.encodeToString(File(path).readBytes(), Base64.NO_WRAP)

        val maxDim = 512
        val scale = minOf(maxDim.toFloat() / original.width, maxDim.toFloat() / original.height, 1f)
        val bitmap = if (scale < 1f) {
            Bitmap.createScaledBitmap(
                original,
                (original.width * scale).toInt(),
                (original.height * scale).toInt(),
                true
            )
        } else original

        val out = ByteArrayOutputStream()
        bitmap.compress(Bitmap.CompressFormat.JPEG, 70, out)
        if (bitmap !== original) bitmap.recycle()
        original.recycle()

        return Base64.encodeToString(out.toByteArray(), Base64.NO_WRAP)
    }

    // Single API call: identify + get all details in one shot
    private fun analyzeInSingleCall(base64Image: String, apiKey: String): ScanResult {
        val prompt = """Identify the main object in this image and return ALL details in one JSON response.

If it is a FRUIT or VEGETABLE set isFood=true and fill "nutrition". For everything else set isFood=false and fill "objectInfo".

Respond with ONLY valid JSON (no markdown, no explanation):
{
  "name": "specific object name (e.g. iPhone 15 Pro, Mango, Nike Air Max, Hammer)",
  "confidence": "high or medium or low",
  "emoji": "single relevant emoji",
  "isFood": true or false,
  "category": "category (e.g. Fruit, Smartphone, Tool, Footwear, Book, Vehicle)",
  "nutrition": {
    "calories": <number per 100g>,
    "protein": <grams per 100g>,
    "carbs": <grams per 100g>,
    "fat": <grams per 100g>,
    "fiber": <grams per 100g>,
    "vitamins": ["Vitamin C", "Vitamin A"],
    "minerals": ["Potassium", "Magnesium"],
    "benefits": ["health benefit 1", "health benefit 2", "health benefit 3", "health benefit 4", "health benefit 5"],
    "origin": "Country or region it is grown/produced in (e.g. India, Brazil, Southeast Asia)",
    "storageTips": ["storage tip 1", "storage tip 2", "storage tip 3"],
    "cookingTips": ["cooking or serving tip 1", "cooking or serving tip 2", "cooking or serving tip 3"],
    "localMarketMin": <INR min price at local market>,
    "localMarketMax": <INR max price at local market>,
    "onlineMin": <INR min price on Amazon/BigBasket/online>,
    "onlineMax": <INR max price on Amazon/BigBasket/online>,
    "priceUnit": "kg or piece (whichever fits)"
  },
  "objectInfo": {
    "description": "2-3 sentence description of what this object is and what it does",
    "features": ["key feature/spec 1", "key feature/spec 2", "key feature/spec 3", "key feature/spec 4", "key feature/spec 5"],
    "uses": ["practical use or tip 1", "practical use or tip 2", "practical use or tip 3", "practical use or tip 4", "practical use or tip 5"],
    "brandNote": "Popular brands or manufacturers for this type of item (1-2 sentences)",
    "funFact": "One interesting real-world fact about this item",
    "whereToBuy": ["Where to buy option 1 (e.g. Amazon India)", "option 2 (e.g. Flipkart)", "option 3 (e.g. local electronics store)", "option 4"],
    "localMarketMin": <INR min price at local/retail store>,
    "localMarketMax": <INR max price at local/retail store>,
    "onlineMin": <INR min price on Amazon/Flipkart/online>,
    "onlineMax": <INR max price on Amazon/Flipkart/online>,
    "priceUnit": "piece or set or kg or litre (whichever fits)"
  }
}
Rules:
- Set isFood=true ONLY for fruits and vegetables.
- Fill only the relevant section; set the other to null.
- All prices must be realistic current Indian Rupee (INR) values."""

        val body = gson.toJson(mapOf(
            "model" to "gpt-4o-mini",
            "max_tokens" to 800,
            "messages" to listOf(
                mapOf(
                    "role" to "user",
                    "content" to listOf(
                        mapOf(
                            "type" to "image_url",
                            "image_url" to mapOf("url" to "data:image/jpeg;base64,$base64Image")
                        ),
                        mapOf("type" to "text", "text" to prompt)
                    )
                )
            )
        ))

        val responseText = callAPI(body, apiKey)
        val json = extractJson(responseText)
        val obj = gson.fromJson(json, JsonObject::class.java)

        val name = obj.get("name")?.asString ?: "Unknown Object"
        val confidence = obj.get("confidence")?.asString ?: "low"
        val emoji = obj.get("emoji")?.asString ?: "📦"
        val isFood = obj.get("isFood")?.asBoolean ?: false
        val category = obj.get("category")?.asString ?: "Object"

        return if (isFood) {
            // Check local DB first (zero-latency for known items)
            val nutrition = NutritionDatabase.findMatch(name)
                ?: parseNutrition(obj.getAsJsonObject("nutrition"))
            ScanResult(
                success = true,
                name = name,
                confidence = confidence,
                emoji = emoji,
                nutrition = nutrition
            )
        } else {
            val objInfo = parseObjectInfo(category, obj.getAsJsonObject("objectInfo"))
            ScanResult(
                success = true,
                name = name,
                confidence = confidence,
                emoji = emoji,
                objectInfo = objInfo
            )
        }
    }

    private fun parseNutrition(n: JsonObject?): NutritionData {
        if (n == null) return NutritionData(50, 1.0, 10.0, 0.5, 2.0, emptyList(), emptyList(), emptyList())
        val localMin  = n.get("localMarketMin")?.asInt
        val localMax  = n.get("localMarketMax")?.asInt
        val onlineMin = n.get("onlineMin")?.asInt ?: 0
        val onlineMax = n.get("onlineMax")?.asInt ?: 0
        val priceUnit = n.get("priceUnit")?.asString ?: "kg"
        return NutritionData(
            calories = n.get("calories")?.asInt ?: 50,
            protein  = n.get("protein")?.asDouble ?: 1.0,
            carbs    = n.get("carbs")?.asDouble ?: 10.0,
            fat      = n.get("fat")?.asDouble ?: 0.5,
            fiber    = n.get("fiber")?.asDouble ?: 2.0,
            vitamins = n.getAsJsonArray("vitamins")?.map { it.asString } ?: emptyList(),
            minerals = n.getAsJsonArray("minerals")?.map { it.asString } ?: emptyList(),
            benefits = n.getAsJsonArray("benefits")?.map { it.asString } ?: emptyList(),
            price    = if (localMin != null && localMax != null)
                           PriceInfo(localMin, localMax, priceUnit, onlineMin = onlineMin, onlineMax = onlineMax)
                       else null,
            origin       = n.get("origin")?.asString ?: "",
            storageTips  = n.getAsJsonArray("storageTips")?.map { it.asString } ?: emptyList(),
            cookingTips  = n.getAsJsonArray("cookingTips")?.map { it.asString } ?: emptyList()
        )
    }

    private fun parseObjectInfo(category: String, o: JsonObject?): ObjectInfo {
        if (o == null) return ObjectInfo(category, "", emptyList(), emptyList())
        val localMin  = o.get("localMarketMin")?.asInt
        val localMax  = o.get("localMarketMax")?.asInt
        val onlineMin = o.get("onlineMin")?.asInt ?: 0
        val onlineMax = o.get("onlineMax")?.asInt ?: 0
        val priceUnit = o.get("priceUnit")?.asString ?: "piece"
        return ObjectInfo(
            category    = category,
            description = o.get("description")?.asString ?: "",
            features    = o.getAsJsonArray("features")?.map { it.asString } ?: emptyList(),
            uses        = o.getAsJsonArray("uses")?.map { it.asString } ?: emptyList(),
            price       = if (localMin != null && localMax != null)
                              PriceInfo(localMin, localMax, priceUnit, onlineMin = onlineMin, onlineMax = onlineMax)
                          else null,
            brandNote   = o.get("brandNote")?.asString ?: "",
            funFact     = o.get("funFact")?.asString ?: "",
            whereToBuy  = o.getAsJsonArray("whereToBuy")?.map { it.asString } ?: emptyList()
        )
    }

    private fun callAPI(jsonBody: String, apiKey: String): String {
        val request = Request.Builder()
            .url(API_URL)
            .addHeader("Content-Type", "application/json")
            .addHeader("Authorization", "Bearer $apiKey")
            .post(jsonBody.toRequestBody("application/json".toMediaType()))
            .build()

        val response = client.newCall(request).execute()
        if (!response.isSuccessful) throw Exception("API error ${response.code}")

        val responseBody = response.body?.string() ?: throw Exception("Empty response")
        val respObj = gson.fromJson(responseBody, JsonObject::class.java)
        return respObj.getAsJsonArray("choices")
            .get(0).asJsonObject
            .getAsJsonObject("message")
            .get("content").asString
    }

    private fun extractJson(text: String): String {
        val start = text.indexOf('{')
        val end = text.lastIndexOf('}')
        if (start == -1 || end == -1) throw Exception("No JSON found in response")
        return text.substring(start, end + 1)
    }

    private fun getMockResult(): ScanResult = ScanResult(
        success = true,
        name = "Apple",
        confidence = "high",
        emoji = "🍎",
        isMock = true,
        nutrition = NutritionData(
            calories = 52,
            protein = 0.3,
            carbs = 13.8,
            fat = 0.2,
            fiber = 2.4,
            vitamins = listOf("Vitamin C", "Vitamin A", "Vitamin K", "Vitamin B6", "Folate"),
            minerals = listOf("Potassium", "Calcium", "Magnesium", "Phosphorus"),
            benefits = listOf(
                "Rich in antioxidants that protect against oxidative damage",
                "High fiber content supports healthy digestion",
                "May lower risk of heart disease and stroke",
                "Helps maintain stable blood sugar levels",
                "Supports gut microbiome with prebiotic fiber"
            ),
            price = PriceInfo(100, 200)
        )
    )
}
