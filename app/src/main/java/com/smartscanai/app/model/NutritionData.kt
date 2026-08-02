package com.smartscanai.app.model

data class PriceInfo(
    val minPrice: Int,
    val maxPrice: Int,
    val unit: String = "kg",
    val currency: String = "₹",
    val onlineMin: Int = 0,
    val onlineMax: Int = 0
)

data class NutritionData(
    val calories: Int,
    val protein: Double,
    val carbs: Double,
    val fat: Double,
    val fiber: Double,
    val vitamins: List<String>,
    val minerals: List<String>,
    val benefits: List<String>,
    val price: PriceInfo? = null,
    val origin: String = "",
    val storageTips: List<String> = emptyList(),
    val cookingTips: List<String> = emptyList()
)

data class ObjectInfo(
    val category: String,
    val description: String,
    val features: List<String>,
    val uses: List<String>,
    val price: PriceInfo? = null,
    val brandNote: String = "",
    val funFact: String = "",
    val whereToBuy: List<String> = emptyList()
)

data class ScanResult(
    val success: Boolean,
    val name: String = "",
    val confidence: String = "medium",
    val emoji: String = "🌿",
    val nutrition: NutritionData? = null,   // set for fruits/vegetables
    val objectInfo: ObjectInfo? = null,      // set for all other objects
    val isMock: Boolean = false,
    val error: String? = null
)
