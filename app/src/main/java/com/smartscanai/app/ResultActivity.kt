package com.smartscanai.app

import android.content.Intent
import android.content.res.ColorStateList
import android.graphics.Color
import android.os.Bundle
import android.speech.tts.TextToSpeech
import android.view.View
import android.view.animation.AccelerateDecelerateInterpolator
import android.widget.LinearLayout
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import androidx.lifecycle.lifecycleScope
import com.bumptech.glide.Glide
import com.smartscanai.app.databinding.ActivityResultBinding
import com.smartscanai.app.model.NutritionData
import com.smartscanai.app.model.ObjectInfo
import com.smartscanai.app.model.PriceInfo
import com.smartscanai.app.model.ScanResult
import com.smartscanai.app.service.AIService
import com.google.android.material.chip.Chip
import com.google.android.material.chip.ChipGroup
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import java.io.File
import java.util.Locale

class ResultActivity : AppCompatActivity(), TextToSpeech.OnInitListener {

    private lateinit var binding: ActivityResultBinding
    private var imagePath: String = ""

    private lateinit var tts: TextToSpeech
    private var ttsReady = false
    private var pendingSpeech: String = ""

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityResultBinding.inflate(layoutInflater)
        setContentView(binding.root)

        imagePath = intent.getStringExtra(EXTRA_IMAGE_PATH) ?: run { finish(); return }

        tts = TextToSpeech(this, this)

        Glide.with(this).load(File(imagePath)).centerCrop().into(binding.ivHero)

        binding.btnBack.setOnClickListener { finish() }
        binding.btnScanAgain.setOnClickListener {
            startActivity(Intent(this, CameraActivity::class.java))
            finish()
        }
        binding.btnHome.setOnClickListener {
            startActivity(
                Intent(this, MainActivity::class.java)
                    .addFlags(Intent.FLAG_ACTIVITY_CLEAR_TOP)
            )
            finish()
        }
        binding.btnSpeak.setOnClickListener { speak(pendingSpeech) }

        analyzePhoto()
    }

    // ─── TTS ─────────────────────────────────────────────────────────────────

    override fun onInit(status: Int) {
        if (status == TextToSpeech.SUCCESS) {
            tts.language = Locale.US
            ttsReady = true
            if (pendingSpeech.isNotEmpty()) speak(pendingSpeech)
        }
    }

    private fun speak(text: String) {
        if (ttsReady && text.isNotEmpty()) {
            tts.speak(text, TextToSpeech.QUEUE_FLUSH, null, "scan_result")
        }
    }

    override fun onDestroy() {
        tts.stop()
        tts.shutdown()
        super.onDestroy()
    }

    override fun onPause() {
        super.onPause()
        tts.stop()
    }

    // ─── Analysis ────────────────────────────────────────────────────────────

    private fun analyzePhoto() {
        showLoading(true)
        lifecycleScope.launch {
            val result = withContext(Dispatchers.IO) {
                AIService.analyzeImage(imagePath)
            }
            showLoading(false)
            when {
                !result.success          -> showError(result.error ?: "Could not identify the item.")
                result.nutrition != null -> showFoodResult(result)
                result.objectInfo != null -> showObjectResult(result)
                else                     -> showError("Could not identify the item.")
            }
        }
    }

    private fun showLoading(loading: Boolean) {
        binding.loadingLayout.visibility = if (loading) View.VISIBLE else View.GONE
        if (loading) binding.resultLayout.visibility = View.GONE
        binding.errorLayout.visibility = View.GONE
    }

    private fun showError(message: String) {
        binding.loadingLayout.visibility = View.GONE
        binding.resultLayout.visibility = View.GONE
        binding.errorLayout.visibility = View.VISIBLE
        binding.tvErrorMessage.text = message
        binding.btnRetry.setOnClickListener { analyzePhoto() }
    }

    // ─── FOOD result ──────────────────────────────────────────────────────────

    private fun showFoodResult(result: ScanResult) {
        val nutrition = result.nutrition!!
        binding.resultLayout.visibility = View.VISIBLE
        binding.foodSection.visibility = View.VISIBLE
        binding.objectSection.visibility = View.GONE

        setupHeader(result)

        // Quick stats
        binding.tvCalories.text = nutrition.calories.toString()
        binding.tvProtein.text = "${nutrition.protein}g"
        binding.tvFiber.text = "${nutrition.fiber}g"

        // Macros
        binding.tvCaloriesDetail.text = "${nutrition.calories} kcal"
        binding.tvProteinDetail.text = "${nutrition.protein}g"
        binding.tvCarbsDetail.text = "${nutrition.carbs}g"
        binding.tvFatDetail.text = "${nutrition.fat}g"
        binding.tvFiberDetail.text = "${nutrition.fiber}g"

        // Vitamins & minerals
        binding.vitaminChips.removeAllViews()
        nutrition.vitamins.forEach { addChip(binding.vitaminChips, it, "#FFFBF0", "#F0932B") }
        binding.mineralChips.removeAllViews()
        nutrition.minerals.forEach { addChip(binding.mineralChips, it, "#F0EEFF", "#4834D4") }

        // Benefits
        binding.benefitsList.removeAllViews()
        nutrition.benefits.forEach { addBulletRow(binding.benefitsList, it, "#4ADE80") }

        // Storage & cooking tips
        showStorageCooking(nutrition)

        showPrice(nutrition.price)
        animateResult()

        // Build and speak
        pendingSpeech = buildFoodSpeech(result.name, result.confidence, nutrition)
        binding.btnSpeak.visibility = View.VISIBLE
        speak(pendingSpeech)
    }

    private fun showStorageCooking(nutrition: NutritionData) {
        val hasStorage = nutrition.storageTips.isNotEmpty()
        val hasCooking = nutrition.cookingTips.isNotEmpty()
        if (!hasStorage && !hasCooking) {
            binding.storageCookingCard.visibility = View.GONE
            return
        }
        binding.storageCookingCard.visibility = View.VISIBLE

        if (nutrition.origin.isNotBlank()) {
            binding.tvOrigin.text = "Origin: ${nutrition.origin}"
            binding.tvOrigin.visibility = View.VISIBLE
        } else {
            binding.tvOrigin.visibility = View.GONE
        }

        binding.storageTipsList.removeAllViews()
        nutrition.storageTips.forEach { addBulletRow(binding.storageTipsList, it, "#F59E0B") }

        binding.cookingTipsList.removeAllViews()
        nutrition.cookingTips.forEach { addBulletRow(binding.cookingTipsList, it, "#EC4899") }
    }

    // ─── OBJECT result ────────────────────────────────────────────────────────

    private fun showObjectResult(result: ScanResult) {
        val info = result.objectInfo!!
        binding.resultLayout.visibility = View.VISIBLE
        binding.objectSection.visibility = View.VISIBLE
        binding.foodSection.visibility = View.GONE

        setupHeader(result)

        binding.tvObjectCategory.text = "📦  ${info.category.uppercase()}"
        binding.tvObjectDescription.text = info.description

        binding.featuresList.removeAllViews()
        info.features.forEach { addBulletRow(binding.featuresList, it, "#6366F1") }

        binding.usesList.removeAllViews()
        info.uses.forEach { addBulletRow(binding.usesList, it, "#F59E0B") }

        // Brands & where to buy
        showBrandInfo(info)

        showPrice(info.price)
        animateResult()

        // Build and speak
        pendingSpeech = buildObjectSpeech(result.name, result.confidence, info)
        binding.btnSpeak.visibility = View.VISIBLE
        speak(pendingSpeech)
    }

    private fun showBrandInfo(info: ObjectInfo) {
        val hasContent = info.brandNote.isNotBlank() || info.whereToBuy.isNotEmpty() || info.funFact.isNotBlank()
        if (!hasContent) {
            binding.brandInfoCard.visibility = View.GONE
            return
        }
        binding.brandInfoCard.visibility = View.VISIBLE

        if (info.brandNote.isNotBlank()) {
            binding.tvBrandNote.text = "🏭  ${info.brandNote}"
            binding.tvBrandNote.visibility = View.VISIBLE
        } else {
            binding.tvBrandNote.visibility = View.GONE
        }

        binding.whereToBuyList.removeAllViews()
        info.whereToBuy.forEach { addBulletRow(binding.whereToBuyList, it, "#0EA5E9") }

        if (info.funFact.isNotBlank()) {
            binding.tvFunFact.text = "💡  ${info.funFact}"
            binding.tvFunFact.visibility = View.VISIBLE
        } else {
            binding.tvFunFact.visibility = View.GONE
        }
    }

    // ─── Shared helpers ───────────────────────────────────────────────────────

    private fun setupHeader(result: ScanResult) {
        binding.tvFoodEmoji.text = result.emoji
        binding.tvFoodName.text = result.name
        binding.tvMockLabel.visibility = if (result.isMock) View.VISIBLE else View.GONE

        val (bgColor, textColor) = when (result.confidence) {
            "high" -> Pair("#DCFCE7", "#16A34A")
            "low"  -> Pair("#FEE2E2", "#DC2626")
            else   -> Pair("#FEF9C3", "#CA8A04")
        }
        binding.tvConfidence.text = "${result.confidence} confidence"
        binding.tvConfidence.setBackgroundColor(Color.parseColor(bgColor))
        binding.tvConfidence.setTextColor(Color.parseColor(textColor))
    }

    private fun showPrice(price: PriceInfo?) {
        if (price != null) {
            binding.priceCard.visibility = View.VISIBLE
            binding.tvPriceMin.text = "${price.currency}${price.minPrice}"
            binding.tvPriceMax.text = "${price.currency}${price.maxPrice}"
            binding.tvPriceUnit.text = price.unit

            if (price.onlineMin > 0 && price.onlineMax > 0) {
                binding.onlinePriceSection.visibility = View.VISIBLE
                binding.tvOnlinePriceMin.text = "${price.currency}${price.onlineMin}"
                binding.tvOnlinePriceMax.text = "${price.currency}${price.onlineMax}"
                binding.tvOnlinePriceUnit.text = price.unit
            } else {
                binding.onlinePriceSection.visibility = View.GONE
            }
        } else {
            binding.priceCard.visibility = View.GONE
        }
    }

    private fun animateResult() {
        binding.resultLayout.alpha = 0f
        binding.resultLayout.translationY = 30f
        binding.resultLayout.animate()
            .alpha(1f).translationY(0f)
            .setDuration(500)
            .setInterpolator(AccelerateDecelerateInterpolator())
            .start()
    }

    private fun addChip(container: ChipGroup, text: String, bgHex: String, textHex: String) {
        Chip(this).apply {
            this.text = text
            textSize = 12f
            setTextColor(Color.parseColor(textHex))
            chipBackgroundColor = ColorStateList.valueOf(Color.parseColor(bgHex))
            chipStrokeWidth = 0f
            isCheckable = false
            isClickable = false
            container.addView(this)
        }
    }

    private fun addBulletRow(container: LinearLayout, text: String, dotColor: String) {
        val row = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            layoutParams = LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT
            ).also { it.setMargins(0, 0, 0, dp(10)) }
        }
        row.addView(TextView(this).apply {
            this.text = "•"
            textSize = 16f
            setTextColor(Color.parseColor(dotColor))
            layoutParams = LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.WRAP_CONTENT,
                LinearLayout.LayoutParams.WRAP_CONTENT
            ).also { it.setMargins(0, 0, dp(10), 0) }
        })
        row.addView(TextView(this).apply {
            this.text = text
            textSize = 14f
            setTextColor(Color.parseColor("#374151"))
            layoutParams = LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f)
        })
        container.addView(row)
    }

    private fun dp(value: Int) = (value * resources.displayMetrics.density).toInt()

    // ─── Speech text builders ─────────────────────────────────────────────────

    private fun buildFoodSpeech(name: String, confidence: String, n: NutritionData): String {
        val sb = StringBuilder()
        sb.append("$name. Identified with $confidence confidence. ")
        sb.append("This is a fruit or vegetable. ")
        sb.append("Nutrition per 100 grams: ")
        sb.append("${n.calories} calories. ")
        sb.append("${n.protein} grams of protein. ")
        sb.append("${n.carbs} grams of carbohydrates. ")
        sb.append("${n.fat} grams of fat. ")
        sb.append("${n.fiber} grams of fiber. ")
        if (n.vitamins.isNotEmpty())
            sb.append("Key vitamins: ${n.vitamins.joinToString(", ")}. ")
        if (n.minerals.isNotEmpty())
            sb.append("Key minerals: ${n.minerals.joinToString(", ")}. ")
        if (n.benefits.isNotEmpty()) {
            sb.append("Health benefits. ")
            n.benefits.forEachIndexed { i, b -> sb.append("${i + 1}. $b. ") }
        }
        n.price?.let {
            sb.append("Market price in India: ${it.minPrice} to ${it.maxPrice} rupees per ${it.unit}. ")
        }
        return sb.toString()
    }

    private fun buildObjectSpeech(name: String, confidence: String, info: ObjectInfo): String {
        val sb = StringBuilder()
        sb.append("$name. Identified with $confidence confidence. ")
        sb.append("Category: ${info.category}. ")
        sb.append("${info.description} ")
        if (info.features.isNotEmpty()) {
            sb.append("Key features. ")
            info.features.forEachIndexed { i, f -> sb.append("${i + 1}. $f. ") }
        }
        if (info.uses.isNotEmpty()) {
            sb.append("What to do with it. ")
            info.uses.forEachIndexed { i, u -> sb.append("${i + 1}. $u. ") }
        }
        info.price?.let {
            sb.append("Market price in India: ${it.minPrice} to ${it.maxPrice} rupees per ${it.unit}. ")
        }
        return sb.toString()
    }

    companion object {
        const val EXTRA_IMAGE_PATH = "image_path"
    }
}
