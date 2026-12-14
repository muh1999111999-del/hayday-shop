"""كاتلوج المنتجات المصنّعة في Hay Day فقط.

لا محاصيل، لا أشجار/شتلات، لا منتجات خام (بيض/حليب/لحم/صوف)،
ولا مواد ترقية أو أدوات — فقط ما تنتجه آلات اللعبة.

التعديل سهل: أضف/احذف عناصر من PRODUCTS، أو أضف فئة في CATEGORIES.
الحقل id يجب أن يكون فريداً (بالإنجليزية بدون مسافات).
"""

from __future__ import annotations

CATEGORIES = [
    {"id": "animals", "name": "منتجات الحيوانات", "emoji": "🥚"},
    {"id": "dairy", "name": "ألبان وسكر", "emoji": "🧈"},
    {"id": "bakery", "name": "مخبوزات", "emoji": "🍞"},
    {"id": "cakes", "name": "كيك وفطائر", "emoji": "🍰"},
    {"id": "juice", "name": "عصائر", "emoji": "🧃"},
    {"id": "jam", "name": "مربى", "emoji": "🍓"},
    {"id": "icecream", "name": "آيس كريم", "emoji": "🍦"},
    {"id": "candy", "name": "حلويات", "emoji": "🍬"},
    {"id": "hot", "name": "أطباق ساخنة", "emoji": "🍲"},
    {"id": "sandwich", "name": "ساندويتشات وسلطات", "emoji": "🥪"},
    {"id": "sushi", "name": "سوشي وتاكو", "emoji": "🍣"},
    {"id": "grill", "name": "مشويات ومقليات", "emoji": "🍔"},
]

PRODUCTS = [
    # ----------------------------- منتجات الحيوانات -----------------------------
    {"id": "egg", "name": "بيض", "emoji": "🥚", "category": "animals"},
    {"id": "milk", "name": "حليب بقري", "emoji": "🥛", "category": "animals"},
    {"id": "bacon", "name": "لحم مقدد", "emoji": "🥓", "category": "animals"},
    {"id": "goat_milk", "name": "حليب ماعز", "emoji": "🐐", "category": "animals"},
# ------------------------------ ألبان وسكر ------------------------------
    {"id": "cream", "name": "كريمة", "emoji": "🍶", "category": "dairy"},
    {"id": "butter", "name": "زبدة", "emoji": "🧈", "category": "dairy"},
    {"id": "cheese", "name": "جبن", "emoji": "🧀", "category": "dairy"},
    {"id": "goat_cheese", "name": "جبن ماعز", "emoji": "🧀", "category": "dairy"},
    {"id": "sugar", "name": "سكر", "emoji": "🍬", "category": "dairy"},
    {"id": "brown_sugar", "name": "سكر بني", "emoji": "🟤", "category": "dairy"},
    # ------------------------------- مخبوزات -------------------------------
    {"id": "bread", "name": "خبز", "emoji": "🍞", "category": "bakery"},
    {"id": "corn_bread", "name": "خبز ذرة", "emoji": "🌽", "category": "bakery"},
    {"id": "cookie", "name": "بسكويت", "emoji": "🍪", "category": "bakery"},
    {"id": "raspberry_muffin", "name": "مافن توت", "emoji": "🧁", "category": "bakery"},
    {"id": "blueberry_muffin", "name": "مافن توت أزرق", "emoji": "🧁", "category": "bakery"},
    {"id": "potato_bread", "name": "خبز بطاطس", "emoji": "🥔", "category": "bakery"},
    {"id": "banana_bread", "name": "خبز موز", "emoji": "🍌", "category": "bakery"},
    {"id": "pizza", "name": "بيتزا", "emoji": "🍕", "category": "bakery"},
    {"id": "garlic_bread", "name": "خبز بالثوم", "emoji": "🥖", "category": "bakery"},
    # ------------------------------ كيك وفطائر ------------------------------
    {"id": "cream_cake", "name": "كيك كريمة", "emoji": "🍰", "category": "cakes"},
    {"id": "chocolate_cake", "name": "كيك شوكولاتة", "emoji": "🎂", "category": "cakes"},
    {"id": "carrot_cake", "name": "كيك جزر", "emoji": "🥕", "category": "cakes"},
    {"id": "cheesecake", "name": "تشيز كيك", "emoji": "🍰", "category": "cakes"},
    {"id": "strawberry_cake", "name": "كيك فراولة", "emoji": "🍓", "category": "cakes"},
    {"id": "lemon_cake", "name": "كيك ليمون", "emoji": "🍋", "category": "cakes"},
    {"id": "apple_pie", "name": "فطيرة تفاح", "emoji": "🥧", "category": "cakes"},
    {"id": "pumpkin_pie", "name": "فطيرة قرع", "emoji": "🎃", "category": "cakes"},
    {"id": "carrot_pie", "name": "فطيرة جزر", "emoji": "🥕", "category": "cakes"},
    {"id": "lemon_pie", "name": "فطيرة ليمون", "emoji": "🍋", "category": "cakes"},
    {"id": "peach_tart", "name": "تارت خوخ", "emoji": "🍑", "category": "cakes"},
    {"id": "chocolate_pie", "name": "فطيرة شوكولاتة", "emoji": "🍫", "category": "cakes"},
    {"id": "shepherds_pie", "name": "فطيرة الراعي", "emoji": "🥘", "category": "cakes"},
    # -------------------------------- عصائر --------------------------------
    {"id": "apple_juice", "name": "عصير تفاح", "emoji": "🧃", "category": "juice"},
    {"id": "cherry_juice", "name": "عصير كرز", "emoji": "🍒", "category": "juice"},
    {"id": "tomato_juice", "name": "عصير طماطم", "emoji": "🍅", "category": "juice"},
    {"id": "carrot_juice", "name": "عصير جزر", "emoji": "🥕", "category": "juice"},
    {"id": "berry_juice", "name": "عصير توت", "emoji": "🫐", "category": "juice"},
    {"id": "orange_juice", "name": "عصير برتقال", "emoji": "🍊", "category": "juice"},
    {"id": "pineapple_juice", "name": "عصير أناناس", "emoji": "🍍", "category": "juice"},
    {"id": "mango_juice", "name": "عصير مانجو", "emoji": "🥭", "category": "juice"},
    {"id": "grape_juice", "name": "عصير عنب", "emoji": "🍇", "category": "juice"},
    {"id": "watermelon_juice", "name": "عصير بطيخ", "emoji": "🍉", "category": "juice"},
    {"id": "passion_fruit_juice", "name": "عصير باشن فروت", "emoji": "🍹", "category": "juice"},
    {"id": "guava_juice", "name": "عصير جوافة", "emoji": "🍈", "category": "juice"},
    # -------------------------------- مربى --------------------------------
    {"id": "apple_jam", "name": "مربى تفاح", "emoji": "🍎", "category": "jam"},
    {"id": "raspberry_jam", "name": "مربى توت", "emoji": "🫐", "category": "jam"},
    {"id": "blackberry_jam", "name": "مربى توت أسود", "emoji": "🫐", "category": "jam"},
    {"id": "cherry_jam", "name": "مربى كرز", "emoji": "🍒", "category": "jam"},
    {"id": "strawberry_jam", "name": "مربى فراولة", "emoji": "🍓", "category": "jam"},
    {"id": "peach_jam", "name": "مربى خوخ", "emoji": "🍑", "category": "jam"},
    {"id": "grape_jam", "name": "مربى عنب", "emoji": "🍇", "category": "jam"},
    {"id": "plum_jam", "name": "مربى برقوق", "emoji": "🟣", "category": "jam"},
    {"id": "passion_fruit_jam", "name": "مربى باشن فروت", "emoji": "🍹", "category": "jam"},
    # ------------------------------- آيس كريم -------------------------------
    {"id": "vanilla_icecream", "name": "آيس كريم فانيلا", "emoji": "🍦", "category": "icecream"},
    {"id": "chocolate_icecream", "name": "آيس كريم شوكولاتة", "emoji": "🍫", "category": "icecream"},
    {"id": "strawberry_icecream", "name": "آيس كريم فراولة", "emoji": "🍓", "category": "icecream"},
    {"id": "cherry_popsicle", "name": "آيس كريم كرز", "emoji": "🍒", "category": "icecream"},
    {"id": "peach_icecream", "name": "آيس كريم خوخ", "emoji": "🍑", "category": "icecream"},
    {"id": "mint_icecream", "name": "آيس كريم نعناع", "emoji": "🌿", "category": "icecream"},
    {"id": "banana_split", "name": "بانانا سبليت", "emoji": "🍌", "category": "icecream"},
    {"id": "orange_sorbet", "name": "سوربيه برتقال", "emoji": "🍊", "category": "icecream"},
    # -------------------------------- حلويات --------------------------------
    {"id": "caramel_apple", "name": "تفاح كراميل", "emoji": "🍎", "category": "candy"},
    {"id": "toffee", "name": "توفي", "emoji": "🍬", "category": "candy"},
    {"id": "chocolate", "name": "شوكولاتة", "emoji": "🍫", "category": "candy"},
    {"id": "lollipop", "name": "مصاصة", "emoji": "🍭", "category": "candy"},
    {"id": "jelly_beans", "name": "حلوى جيلي", "emoji": "🫘", "category": "candy"},
    {"id": "cotton_candy", "name": "غزل البنات", "emoji": "🍥", "category": "candy"},
    {"id": "honey_peanuts", "name": "فول سوداني بالعسل", "emoji": "🥜", "category": "candy"},
    {"id": "sesame_brittle", "name": "سمسمية", "emoji": "🍯", "category": "candy"},
    # ------------------------------ أطباق ساخنة ------------------------------
    {"id": "tomato_soup", "name": "شوربة طماطم", "emoji": "🍲", "category": "hot"},
    {"id": "pumpkin_soup", "name": "شوربة قرع", "emoji": "🎃", "category": "hot"},
    {"id": "potato_soup", "name": "شوربة بطاطس", "emoji": "🥔", "category": "hot"},
    {"id": "mushroom_soup", "name": "شوربة فطر", "emoji": "🍄", "category": "hot"},
    {"id": "noodle_soup", "name": "شوربة نودلز", "emoji": "🍜", "category": "hot"},
    {"id": "fresh_pasta", "name": "معكرونة طازجة", "emoji": "🍝", "category": "hot"},
    {"id": "pasta_carbonara", "name": "معكرونة كاربونارا", "emoji": "🍝", "category": "hot"},
    {"id": "veggie_lasagna", "name": "لازانيا خضار", "emoji": "🥘", "category": "hot"},
    {"id": "spicy_pasta", "name": "معكرونة حارة", "emoji": "🌶️", "category": "hot"},
    {"id": "mushroom_pasta", "name": "معكرونة فطر", "emoji": "🍄", "category": "hot"},
    # --------------------------- ساندويتشات وسلطات ---------------------------
    {"id": "egg_sandwich", "name": "ساندويتش بيض", "emoji": "🥪", "category": "sandwich"},
    {"id": "bacon_toast", "name": "توست لحم مقدد", "emoji": "🥓", "category": "sandwich"},
    {"id": "honey_toast", "name": "توست عسل", "emoji": "🍯", "category": "sandwich"},
    {"id": "cucumber_sandwich", "name": "ساندويتش خيار", "emoji": "🥒", "category": "sandwich"},
    {"id": "onion_melt", "name": "ساندويتش بصل", "emoji": "🧅", "category": "sandwich"},
    {"id": "hummus_wrap", "name": "راب حمص", "emoji": "🫓", "category": "sandwich"},
    {"id": "feta_salad", "name": "سلطة فيتا", "emoji": "🥗", "category": "sandwich"},
    {"id": "blt_salad", "name": "سلطة BLT", "emoji": "🥓", "category": "sandwich"},
    {"id": "fruit_salad", "name": "سلطة فواكه", "emoji": "🍑", "category": "sandwich"},
    {"id": "coleslaw", "name": "كول سلو", "emoji": "🥬", "category": "sandwich"},
    {"id": "pasta_salad", "name": "سلطة معكرونة", "emoji": "🍝", "category": "sandwich"},
    # ------------------------------ سوشي وتاكو ------------------------------
    {"id": "sushi_roll", "name": "سوشي رول", "emoji": "🍣", "category": "sushi"},
    {"id": "big_sushi_roll", "name": "سوشي رول كبير", "emoji": "🍱", "category": "sushi"},
    {"id": "egg_sushi", "name": "سوشي بيض", "emoji": "🥚", "category": "sushi"},
    {"id": "lobster_sushi", "name": "سوشي لوبستر", "emoji": "🦞", "category": "sushi"},
    {"id": "rice_ball", "name": "كرة أرز", "emoji": "🍙", "category": "sushi"},
    {"id": "taco", "name": "تاكو", "emoji": "🌮", "category": "sushi"},
    {"id": "fish_taco", "name": "تاكو سمك", "emoji": "🐟", "category": "sushi"},
    {"id": "nachos", "name": "ناتشوز", "emoji": "🧀", "category": "sushi"},
    {"id": "quesadilla", "name": "كيساديا", "emoji": "🫓", "category": "sushi"},
    # ---------------------------- مشويات ومقليات ----------------------------
    {"id": "hamburger", "name": "هامبرجر", "emoji": "🍔", "category": "grill"},
    {"id": "fish_burger", "name": "برجر سمك", "emoji": "🐟", "category": "grill"},
    {"id": "grilled_lamb_skewer", "name": "سيخ لحم مشوي", "emoji": "🍖", "category": "grill"},
    {"id": "bacon_and_eggs", "name": "بيض مع لحم مقدد", "emoji": "🥓", "category": "grill"},
    {"id": "pancake", "name": "بان كيك", "emoji": "🥞", "category": "grill"},
    {"id": "fish_and_chips", "name": "سمك وبطاطس", "emoji": "🍟", "category": "grill"},
    {"id": "grilled_onion", "name": "بصل مشوي", "emoji": "🧅", "category": "grill"},
    {"id": "stuffed_peppers", "name": "فلفل محشي", "emoji": "🌶️", "category": "grill"},
    {"id": "bacon_fries", "name": "بطاطس باللحم المقدد", "emoji": "🍟", "category": "grill"},
    {"id": "falafel", "name": "فلافل", "emoji": "🧆", "category": "grill"},
    {"id": "samosa", "name": "سمبوسة", "emoji": "🥟", "category": "grill"},
]

CATEGORY_BY_ID = {category["id"]: category for category in CATEGORIES}
PRODUCT_BY_ID = {product["id"]: product for product in PRODUCTS}
