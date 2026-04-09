package com.fruitscanai.app.data

import com.fruitscanai.app.model.NutritionData
import com.fruitscanai.app.model.PriceInfo

object NutritionDatabase {

    private val database: Map<String, NutritionData> = mapOf(
        "apple" to NutritionData(52, 0.3, 13.8, 0.2, 2.4,
            listOf("Vitamin C", "Vitamin A", "Vitamin K", "Vitamin B6", "Folate"),
            listOf("Potassium", "Calcium", "Magnesium", "Phosphorus"),
            listOf(
                "Rich in antioxidants that protect against oxidative damage",
                "High fiber content supports healthy digestion",
                "May lower risk of heart disease and stroke",
                "Helps maintain stable blood sugar levels",
                "Supports gut microbiome with prebiotic fiber"
            ),
            PriceInfo(100, 200)),

        "banana" to NutritionData(89, 1.1, 22.8, 0.3, 2.6,
            listOf("Vitamin B6", "Vitamin C", "Folate", "Riboflavin", "Niacin"),
            listOf("Potassium", "Magnesium", "Manganese", "Copper"),
            listOf(
                "Excellent source of potassium for heart health",
                "Provides quick natural energy boost",
                "Supports mood and sleep via serotonin production",
                "Aids muscle recovery after exercise",
                "Helps regulate blood pressure"
            ),
            PriceInfo(40, 80)),

        "orange" to NutritionData(47, 0.9, 11.8, 0.1, 2.4,
            listOf("Vitamin C", "Vitamin A", "Thiamine", "Folate", "Vitamin B6"),
            listOf("Potassium", "Calcium", "Magnesium"),
            listOf(
                "Exceptional source of Vitamin C for immune support",
                "Powerful antioxidants fight chronic disease",
                "Supports healthy skin and collagen production",
                "Anti-inflammatory properties reduce disease risk",
                "Helps absorb plant-based iron"
            ),
            PriceInfo(60, 120)),

        "mango" to NutritionData(60, 0.8, 14.9, 0.4, 1.6,
            listOf("Vitamin C", "Vitamin A", "Vitamin B6", "Folate", "Vitamin K"),
            listOf("Potassium", "Magnesium", "Calcium", "Iron"),
            listOf(
                "High in antioxidants that fight cancer risk",
                "Boosts immunity with Vitamin C and A",
                "Supports healthy digestion with enzymes",
                "Promotes skin health and youthful glow",
                "Helps regulate blood sugar levels"
            ),
            PriceInfo(80, 300)),

        "grapes" to NutritionData(69, 0.7, 18.1, 0.2, 0.9,
            listOf("Vitamin C", "Vitamin K", "Vitamin B6", "Thiamine", "Riboflavin"),
            listOf("Potassium", "Copper", "Manganese", "Magnesium"),
            listOf(
                "Rich in resveratrol with powerful anti-aging effects",
                "Protects heart health and reduces inflammation",
                "Supports brain health and memory",
                "Natural source of melatonin for better sleep",
                "Antimicrobial properties fight infections"
            ),
            PriceInfo(80, 160)),

        "strawberry" to NutritionData(32, 0.7, 7.7, 0.3, 2.0,
            listOf("Vitamin C", "Folate", "Vitamin B6", "Vitamin K", "Vitamin E"),
            listOf("Potassium", "Magnesium", "Manganese", "Iron"),
            listOf(
                "One of the richest sources of Vitamin C",
                "High antioxidants slow aging and fight disease",
                "Helps regulate blood sugar spikes",
                "Reduces bad LDL cholesterol levels",
                "Anti-inflammatory effects protect the brain"
            ),
            PriceInfo(200, 500)),

        "watermelon" to NutritionData(30, 0.6, 7.6, 0.2, 0.4,
            listOf("Vitamin A", "Vitamin C", "Vitamin B6", "Thiamine"),
            listOf("Potassium", "Magnesium", "Phosphorus"),
            listOf(
                "92% water content provides excellent hydration",
                "Lycopene reduces heart disease and cancer risk",
                "L-citrulline improves exercise performance",
                "Helps reduce muscle soreness after workouts",
                "Supports healthy blood pressure levels"
            ),
            PriceInfo(20, 50)),

        "pineapple" to NutritionData(50, 0.5, 13.1, 0.1, 1.4,
            listOf("Vitamin C", "Vitamin B6", "Thiamine", "Folate", "Niacin"),
            listOf("Manganese", "Copper", "Potassium", "Magnesium"),
            listOf(
                "Bromelain enzyme reduces inflammation and aids digestion",
                "Boosts immunity with high Vitamin C content",
                "May speed up recovery after surgery or exercise",
                "Supports bone health with manganese",
                "Helps fight sinus inflammation and congestion"
            ),
            PriceInfo(40, 80, "piece")),

        "lemon" to NutritionData(29, 1.1, 9.3, 0.3, 2.8,
            listOf("Vitamin C", "Vitamin B6", "Folate", "Thiamine", "Riboflavin"),
            listOf("Potassium", "Calcium", "Magnesium", "Iron"),
            listOf(
                "Extremely high Vitamin C supports immune system",
                "Aids weight management and promotes fullness",
                "Alkalizing effect balances body pH",
                "Supports kidney health and prevents stones",
                "Antioxidants protect heart and skin"
            ),
            PriceInfo(60, 120)),

        "tomato" to NutritionData(18, 0.9, 3.9, 0.2, 1.2,
            listOf("Vitamin C", "Vitamin A", "Vitamin K", "Vitamin B6", "Folate"),
            listOf("Potassium", "Manganese", "Magnesium", "Phosphorus"),
            listOf(
                "Rich in lycopene — powerful cancer-fighting antioxidant",
                "Reduces risk of heart disease and stroke",
                "Supports healthy vision with lutein and zeaxanthin",
                "Anti-inflammatory compounds protect skin from UV",
                "Helps lower blood pressure naturally"
            ),
            PriceInfo(20, 80)),

        "carrot" to NutritionData(41, 0.9, 9.6, 0.2, 2.8,
            listOf("Vitamin A", "Vitamin K", "Vitamin C", "Vitamin B6", "Biotin"),
            listOf("Potassium", "Phosphorus", "Calcium", "Magnesium"),
            listOf(
                "Exceptionally high beta-carotene improves eye health",
                "Antioxidants significantly reduce cancer risk",
                "Supports heart health and lowers cholesterol",
                "Promotes healthy immune function",
                "Feeds beneficial gut bacteria as prebiotic fiber"
            ),
            PriceInfo(30, 70)),

        "broccoli" to NutritionData(34, 2.8, 6.6, 0.4, 2.6,
            listOf("Vitamin C", "Vitamin K", "Vitamin A", "Folate", "Vitamin B6"),
            listOf("Potassium", "Calcium", "Phosphorus", "Magnesium", "Iron"),
            listOf(
                "Sulforaphane compound has potent anti-cancer properties",
                "Supports bone strength with Vitamin K and calcium",
                "Reduces inflammation throughout the body",
                "Boosts immune system with high Vitamin C",
                "Supports brain health and cognitive function"
            ),
            PriceInfo(80, 160)),

        "spinach" to NutritionData(23, 2.9, 3.6, 0.4, 2.2,
            listOf("Vitamin K", "Vitamin A", "Vitamin C", "Folate", "Vitamin B6", "Vitamin E"),
            listOf("Iron", "Calcium", "Magnesium", "Potassium", "Manganese"),
            listOf(
                "Outstanding source of iron for healthy blood",
                "High Vitamin K essential for bone health",
                "Lutein and zeaxanthin protect eye health",
                "Helps prevent anemia with iron and folate",
                "Anti-inflammatory nitrates support heart health"
            ),
            PriceInfo(20, 50)),

        "potato" to NutritionData(77, 2.0, 17.5, 0.1, 2.2,
            listOf("Vitamin C", "Vitamin B6", "Vitamin B3", "Folate", "Vitamin K"),
            listOf("Potassium", "Phosphorus", "Magnesium", "Iron", "Copper"),
            listOf(
                "Excellent source of potassium — more than bananas",
                "Resistant starch feeds beneficial gut bacteria",
                "Provides sustained energy from complex carbohydrates",
                "Antioxidants fight inflammation and disease",
                "Supports immune health with Vitamin C"
            ),
            PriceInfo(20, 50)),

        "cucumber" to NutritionData(15, 0.7, 3.6, 0.1, 0.5,
            listOf("Vitamin K", "Vitamin C", "Vitamin B5", "Vitamin B6", "Folate"),
            listOf("Potassium", "Magnesium", "Manganese"),
            listOf(
                "Over 95% water for superior hydration",
                "Low calorie — ideal for weight management",
                "Cucurbitacins may protect against cancer",
                "Reduces skin inflammation and puffiness",
                "Supports bone health with Vitamin K"
            ),
            PriceInfo(20, 50)),

        "onion" to NutritionData(40, 1.1, 9.3, 0.1, 1.7,
            listOf("Vitamin C", "Vitamin B6", "Folate", "Vitamin K"),
            listOf("Potassium", "Calcium", "Magnesium", "Phosphorus"),
            listOf(
                "Quercetin antioxidant reduces inflammation",
                "Supports heart health by lowering cholesterol",
                "Prebiotic fiber nourishes healthy gut bacteria",
                "Natural antibacterial properties fight infections",
                "May help control blood sugar in diabetics"
            ),
            PriceInfo(30, 80)),

        "garlic" to NutritionData(149, 6.4, 33.1, 0.5, 2.1,
            listOf("Vitamin C", "Vitamin B6", "Vitamin B1", "Folate"),
            listOf("Manganese", "Selenium", "Calcium", "Phosphorus", "Iron"),
            listOf(
                "Allicin compound has powerful medicinal properties",
                "Boosts immune system and fights colds",
                "Reduces blood pressure and heart disease risk",
                "Improves cholesterol levels significantly",
                "Contains antioxidants that may prevent Alzheimer's"
            ),
            PriceInfo(150, 300)),

        "avocado" to NutritionData(160, 2.0, 8.5, 14.7, 6.7,
            listOf("Vitamin K", "Vitamin E", "Vitamin C", "Vitamin B5", "Vitamin B6", "Folate"),
            listOf("Potassium", "Magnesium", "Copper", "Manganese"),
            listOf(
                "Heart-healthy monounsaturated fats lower bad cholesterol",
                "More potassium than bananas for heart health",
                "Exceptional fiber content supports digestive health",
                "Lutein and zeaxanthin protect eye health",
                "Oleic acid reduces inflammation throughout body"
            ),
            PriceInfo(300, 600)),

        "blueberry" to NutritionData(57, 0.7, 14.5, 0.3, 2.4,
            listOf("Vitamin C", "Vitamin K", "Vitamin B6", "Folate", "Vitamin E"),
            listOf("Manganese", "Potassium", "Magnesium", "Copper"),
            listOf(
                "Highest antioxidant content of all common fruits",
                "Anthocyanins significantly improve brain function",
                "Reduces DNA damage that leads to aging and cancer",
                "Lowers blood pressure and prevents heart disease",
                "Improves insulin sensitivity in type 2 diabetes"
            ),
            PriceInfo(500, 1000)),

        "papaya" to NutritionData(43, 0.5, 10.8, 0.3, 1.7,
            listOf("Vitamin C", "Vitamin A", "Folate", "Vitamin B5", "Vitamin K"),
            listOf("Potassium", "Magnesium", "Calcium", "Phosphorus"),
            listOf(
                "Papain enzyme improves protein digestion",
                "Extraordinary Vitamin C content boosts immunity",
                "Reduces inflammation that causes disease",
                "Supports heart health with antioxidants",
                "Promotes wound healing and skin health"
            ),
            PriceInfo(30, 60)),

        "pomegranate" to NutritionData(83, 1.7, 18.7, 1.2, 4.0,
            listOf("Vitamin C", "Vitamin K", "Folate", "Vitamin B6"),
            listOf("Potassium", "Copper", "Manganese", "Phosphorus", "Magnesium"),
            listOf(
                "Punicalagins are among the most potent antioxidants",
                "Powerful anti-inflammatory effects on the body",
                "May fight prostate and breast cancer growth",
                "Lowers blood pressure and reduces heart disease risk",
                "Improves memory and may fight Alzheimer's disease"
            ),
            PriceInfo(100, 200)),

        "kiwi" to NutritionData(61, 1.1, 14.7, 0.5, 3.0,
            listOf("Vitamin C", "Vitamin K", "Vitamin E", "Vitamin B6", "Folate"),
            listOf("Potassium", "Copper", "Magnesium", "Calcium"),
            listOf(
                "Contains twice the Vitamin C of oranges",
                "Unique enzyme actinidin aids protein digestion",
                "Reduces blood clotting risk and lowers blood pressure",
                "Improves sleep quality and duration",
                "Protects DNA from oxidative damage"
            ),
            PriceInfo(200, 400)),

        "corn" to NutritionData(86, 3.3, 18.7, 1.4, 2.0,
            listOf("Vitamin C", "Vitamin B1", "Vitamin B3", "Vitamin B5", "Folate"),
            listOf("Magnesium", "Phosphorus", "Potassium", "Zinc", "Copper"),
            listOf(
                "Antioxidants lutein and zeaxanthin protect vision",
                "Provides quality plant-based protein",
                "Insoluble fiber promotes healthy digestion",
                "Ferulic acid has anti-cancer properties",
                "Supports gut health and healthy cholesterol"
            ),
            PriceInfo(20, 50, "piece")),

        "pear" to NutritionData(57, 0.4, 15.2, 0.1, 3.1,
            listOf("Vitamin C", "Vitamin K", "Vitamin B2", "Vitamin B3", "Folate"),
            listOf("Potassium", "Copper", "Magnesium", "Calcium"),
            listOf(
                "Excellent source of fiber for gut health",
                "Rich in antioxidants that reduce inflammation",
                "May lower risk of type 2 diabetes",
                "Supports heart health by lowering cholesterol",
                "Beneficial for weight management due to fiber"
            ),
            PriceInfo(80, 160)),

        "peach" to NutritionData(39, 0.9, 9.5, 0.3, 1.5,
            listOf("Vitamin C", "Vitamin A", "Vitamin E", "Vitamin K", "Niacin"),
            listOf("Potassium", "Phosphorus", "Magnesium", "Fluoride"),
            listOf(
                "Compounds may protect against certain cancers",
                "Promotes good skin health and complexion",
                "Supports digestive health with fiber content",
                "Diuretic properties help reduce bloating",
                "Zeaxanthin protects eye health from UV damage"
            ),
            PriceInfo(150, 300))
    )

    fun findMatch(name: String): NutritionData? {
        val lower = name.lowercase()
        database[lower]?.let { return it }
        for ((key, data) in database) {
            if (lower.contains(key) || key.contains(lower)) return data
        }
        return null
    }
}
