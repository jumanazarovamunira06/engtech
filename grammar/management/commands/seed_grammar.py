from django.core.management.base import BaseCommand

from grammar.models import GrammarLevel, GrammarTopic


def ex(en, uz, situation):
    return {"en": en, "uz": uz, "situation": situation}


def t(title, summary, pattern, explanation, examples):
    return {
        "title": title,
        "summary": summary,
        "pattern": pattern,
        "explanation": explanation,
        "examples": examples,
    }


def sec(title, topics):
    return {"title": title, "topics": topics}


BEGINNER = [
    sec("Gap asoslari", [
        t(
            "Alphabet, pronunciation & basic spelling",
            "Harflar, tovushlar va so‘zni harflab aytish",
            "26 harf · unli: a, e, i, o, u",
            "Ingliz tilida 26 ta harf bor, 5 tasi unli (a, e, i, o, u). "
            "Yozilishi va o‘qilishi ko‘pincha farq qiladi. Ism yoki "
            "so‘zni harflab aytish (spelling) tanishishda va telefon "
            "orqali gaplashishda juda kerak bo‘ladi.",
            [
                ex("How do you spell your name?", "Ismingiz qanday yoziladi?", "Tanishish"),
                ex("My name is Ali — A-L-I.", "Ismim Ali — A-L-I.", "Harflab aytish"),
                ex("Can you repeat that, please?", "Iltimos, qaytara olasizmi?", "Tushunmaganda"),
            ],
        ),
        t(
            "Subject pronouns — I, you, he, she, it, we, they",
            "Ism o‘rniga keladigan olmoshlar",
            "I · you · he · she · it · we · they",
            "Olmoshlar ismni takrorlamaslik uchun ishlatiladi. Erkak — "
            "he, ayol — she, narsa yoki hayvon — it, bir nechta — they. "
            "“Aziz is my friend. He is kind.”",
            [
                ex("My father works. He is a doctor.", "Otam ishlaydi. U shifokor.", "Odam haqida"),
                ex("This is my phone. It is new.", "Bu telefonim. U yangi.", "Narsa haqida"),
                ex("Anvar and I study. We are classmates.", "Anvar bilan men o‘qiymiz. Biz sinfdoshmiz.", "O‘zi haqida"),
            ],
        ),
        t(
            "Verb to be — am / is / are",
            "“...man / ...dir” degan gaplar",
            "I am · he/she/it is · you/we/they are",
            "“Bo‘lmoq” fe’li uch xil: I bilan 'am', he/she/it bilan 'is', "
            "you/we/they bilan 'are'. Ism, kasb, holat va joyni aytganda "
            "ishlatiladi. O‘zbekchada tushib qoladi, inglizchada doim bor: "
            "“I am a student.”",
            [
                ex("I am a student.", "Men talabaman.", "O‘zini tanishtirish"),
                ex("She is my sister.", "U singlim.", "Oila"),
                ex("We are at home.", "Biz uydamiz.", "Joyni aytish"),
            ],
        ),
        t(
            "Positive, negative and questions with to be",
            "To be bilan tasdiq, inkor va savol",
            "I am / I am not / Am I? · He is / isn’t / Is he?",
            "Inkor uchun fe’ldan keyin 'not': “She is not tired.” "
            "(isn’t). Savolda 'be' gap boshiga chiqadi: “Are you ready?” "
            "Kundalik suhbatning asosiy qolipi.",
            [
                ex("I am not busy now.", "Men hozir band emasman.", "Holatni aytish"),
                ex("Is she your teacher?", "U o‘qituvchingizmi?", "Savol"),
                ex("They aren’t at work today.", "Ular bugun ishda emas.", "Inkor"),
            ],
        ),
        t(
            "Basic sentence structure — Subject + Verb + Object",
            "Ega + fe’l + to‘ldiruvchi tartibi",
            "I (ega) + like (fe’l) + tea (to‘ldiruvchi)",
            "Ingliz tilida so‘z tartibi qat’iy: avval ega, keyin fe’l, "
            "keyin to‘ldiruvchi. “I speak English.” O‘zbekchadan farqli "
            "(fe’l oxirida emas) — shuning uchun tartibga odatlanish muhim.",
            [
                ex("I drink coffee every day.", "Men har kuni kofe ichaman.", "Odat"),
                ex("She reads books.", "U kitob o‘qiydi.", "Qiziqish"),
                ex("We watch films at night.", "Biz kechqurun film ko‘ramiz.", "Dam olish"),
            ],
        ),
        t(
            "Short answers — Yes, I am / No, I don’t",
            "Qisqa javoblar",
            "Yes, I am. · No, I’m not. · Yes, I do. · No, I don’t.",
            "Savolga to‘liq gap aytmasdan qisqa javob beriladi va "
            "savoldagi yordamchi fe’l takrorlanadi: “Are you tired? — "
            "Yes, I am.”, “Do you like it? — No, I don’t.” Tabiiy suhbat "
            "uchun zarur.",
            [
                ex("Can you swim? — Yes, I can.", "Suza olasanmi? — Ha, olaman.", "Qobiliyat"),
                ex("Is it cold? — No, it isn’t.", "Sovuqmi? — Yo‘q, emas.", "Ob-havo"),
                ex("Do you work here? — Yes, I do.", "Shu yerda ishlaysizmi? — Ha.", "Tasdiq"),
            ],
        ),
    ]),
    sec("Otlar va aniqlovchilar", [
        t(
            "Singular and plural nouns",
            "Birlik va ko‘plik otlar (-s / -es)",
            "book → books · box → boxes · baby → babies",
            "Bir nechta narsa bo‘lsa oxiriga -s: two books. -s, -x, -ch, "
            "-sh bilan tugasa -es: boxes. Ba’zilari o‘zgaradi: man → men, "
            "child → children. Bozorda doim kerak.",
            [
                ex("I need three apples.", "Menga uchta olma kerak.", "Xarid"),
                ex("There are two buses.", "Ikkita avtobus bor.", "Bekatda"),
                ex("My children are at school.", "Bolalarim maktabda.", "Oila"),
            ],
        ),
        t(
            "Articles — a / an",
            "Bitta sanaladigan narsadan oldin",
            "a + undosh tovush · an + unli tovush",
            "Bitta, noaniq narsa oldiga 'a': a car. Unli tovush bilan "
            "boshlansa 'an': an apple, an hour. Do‘konda, kafeda ko‘p "
            "kerak: “I want a coffee.”",
            [
                ex("I would like a tea, please.", "Menga bitta choy bering.", "Kafeda"),
                ex("She has an umbrella.", "Uning soyaboni bor.", "Yomg‘irli kun"),
                ex("He is an engineer.", "U muhandis.", "Kasb"),
            ],
        ),
        t(
            "Demonstratives — this / that / these / those",
            "Bu / ana u / bular / anavilar",
            "this · that · these · those",
            "Yaqindagi bitta narsa — this, uzoqdagi — that. Ko‘plik: yaqin "
            "— these, uzoq — those. Do‘konda narsa ko‘rsatganda qulay: "
            "“How much is this?”",
            [
                ex("This is my bag.", "Bu mening sumkam.", "Yaqin narsa"),
                ex("That is her car.", "Ana u uning mashinasi.", "Uzoq narsa"),
                ex("How much are these shoes?", "Bu tuflilar qancha?", "Do‘konda"),
            ],
        ),
        t(
            "Possessive adjectives — my, your, his, her...",
            "Kimnikiligini bildiradi",
            "my · your · his · her · its · our · their",
            "Narsa kimnikiligini aytadi: mening — my, sening — your, uning "
            "(erkak) — his, uning (ayol) — her, bizning — our, ularning — "
            "their. “This is my house.”",
            [
                ex("My name is Dilnoza.", "Mening ismim Dilnoza.", "Tanishish"),
                ex("What is your phone number?", "Raqamingiz nechchi?", "Raqam so‘rash"),
                ex("Her bag is on the table.", "Uning sumkasi stolda.", "Joyni aytish"),
            ],
        ),
        t(
            "Possessive ’s — Ali’s book",
            "Egalik qo‘shimchasi ’s",
            "Aziz’s car · my sister’s phone · the boys’ room",
            "Odamning narsasini aytishda otga ’s qo‘shiladi: “Aziz’s "
            "car”. Ko‘plik -s bilan tugasa faqat apostrof: “my parents’ "
            "house”. Oila va narsalar haqida gapirishda ko‘p kerak.",
            [
                ex("This is my mother’s bag.", "Bu onamning sumkasi.", "Narsa egasi"),
                ex("Dilnoza’s brother is a doctor.", "Dilnozaning akasi shifokor.", "Oila"),
                ex("Where is the teacher’s book?", "O‘qituvchining kitobi qayerda?", "Savol"),
            ],
        ),
        t(
            "Whose? — Whose bag is this?",
            "Kimniki? degan savol",
            "Whose + ot + is this? · It’s mine / Ali’s",
            "Narsa kimnikiligini so‘rash uchun 'Whose': “Whose pen is "
            "this?” — “Bu kimning ruchkasi?” Javobda egalik olmoshi yoki "
            "’s ishlatiladi: “It’s hers.”",
            [
                ex("Whose keys are these?", "Bu kalitlar kimniki?", "Narsa egasini so‘rash"),
                ex("Whose turn is it?", "Navbat kimda?", "O‘yin/suhbat"),
                ex("Whose car is that? — It’s my brother’s.", "U kimning mashinasi? — Akamniki.", "Javob"),
            ],
        ),
    ]),
    sec("Present Simple", [
        t(
            "Present Simple — affirmative",
            "Har kuni, odatda qiladigan ishlar",
            "I/you/we/they work (fe’l o‘zgarmaydi)",
            "Doimo, odatda, har kuni qiladigan ishlar uchun. I/you/we/they "
            "bilan fe’l asl holida: “We live in Tashkent.” Kundalik hayot "
            "haqida gapirishning asosiy zamoni.",
            [
                ex("I drink tea every morning.", "Men har kuni choy ichaman.", "Odat"),
                ex("They play football on Sundays.", "Ular yakshanba futbol o‘ynashadi.", "Dam olish"),
                ex("We live in Tashkent.", "Biz Toshkentda yashaymiz.", "Yashash joyi"),
            ],
        ),
        t(
            "Present Simple — he/she/it + -s/-es",
            "Uchinchi shaxs birlikda fe’lga -s",
            "he works · she goes · it watches",
            "he/she/it bilan fe’lga -s qo‘shiladi: “She works.” -o, -ch, "
            "-sh, -ss bilan tugasa -es: goes, watches. Bu qoida ko‘p "
            "unutiladi, shuning uchun mashq muhim.",
            [
                ex("He works in a bank.", "U bankda ishlaydi.", "Kasb"),
                ex("She goes to the gym.", "U sport zaliga boradi.", "Odat"),
                ex("My brother watches TV a lot.", "Akam ko‘p televizor ko‘radi.", "Oila"),
            ],
        ),
        t(
            "Present Simple — negative (don’t / doesn’t)",
            "“...masman” degan inkor",
            "don’t / doesn’t + fe’l (asl shakl)",
            "Inkor uchun 'do not (don’t)', he/she/it bilan 'does not "
            "(doesn’t)' va fe’l asl holiga qaytadi: “She doesn’t like "
            "coffee.” (likes emas).",
            [
                ex("I don’t eat meat.", "Men go‘sht yemayman.", "Kafeda"),
                ex("She doesn’t like coffee.", "U kofeni yoqtirmaydi.", "Did"),
                ex("We don’t work on Fridays.", "Biz juma kuni ishlamaymiz.", "Jadval"),
            ],
        ),
        t(
            "Present Simple — questions (do / does)",
            "“...aysizmi?” degan savol",
            "Do you...? · Does he...? + fe’l (asl shakl)",
            "Savolda gap boshida 'Do', he/she/it bilan 'Does' keladi va "
            "fe’l asl holida: “Do you speak English?”, “Does she work "
            "here?” Suhbat boshlashning asosiy yo‘li.",
            [
                ex("Do you speak English?", "Inglizcha gapirasizmi?", "Tanishish"),
                ex("Does he live near here?", "U shu yaqinda yashaydimi?", "Savol"),
                ex("What do you do?", "Nima ish qilasiz?", "Kasb so‘rash"),
            ],
        ),
        t(
            "Wh- questions — what, where, who, when, why, how",
            "So‘roq so‘zlari bilan savol",
            "What · Where · Who · When · Why · How",
            "Batafsil javob so‘raydi: what (nima), where (qayerda), who "
            "(kim), when (qachon), why (nega), how (qanday). Savol so‘z "
            "oldinda, keyin do/does yoki be: “Where do you live?”",
            [
                ex("Where are you from?", "Qayerdansiz?", "Tanishish"),
                ex("When does the shop open?", "Do‘kon qachon ochiladi?", "Ma’lumot"),
                ex("Why are you late?", "Nega kechikding?", "Sabab so‘rash"),
            ],
        ),
        t(
            "Adverbs of frequency — always, usually, often, sometimes, never",
            "Qanchalik tez-tez qilinishini aytadi",
            "always · usually · often · sometimes · never (fe’ldan oldin)",
            "Ishni qanchalik tez-tez qilishni bildiradi va odatda fe’ldan "
            "oldin keladi: “I usually wake up at seven.” 'be' fe’lidan "
            "keyin: “She is always busy.”",
            [
                ex("I always brush my teeth.", "Men doim tishimni tozalayman.", "Odat"),
                ex("She sometimes goes to the gym.", "U ba’zan sport zaliga boradi.", "Dam olish"),
                ex("He never drinks cola.", "U hech qachon kola ichmaydi.", "Odat"),
            ],
        ),
    ]),
    sec("Kundalik ingliz tili", [
        t(
            "Have got / Has got",
            "“Menda ... bor” degan gaplar",
            "I/you/we/they have got · he/she/it has got",
            "Ega ekanligimizni aytish uchun 'have got', he/she/it bilan "
            "'has got': “I have got a brother.” Oila va narsalar haqida "
            "gapirganda ko‘p kerak.",
            [
                ex("I have got two brothers.", "Mening ikkita akam bor.", "Oila"),
                ex("She has got a new laptop.", "Uning yangi noutbuki bor.", "Narsa"),
                ex("Have you got a pen?", "Ruchkangiz bormi?", "So‘rash"),
            ],
        ),
        t(
            "There is / There are",
            "Biror joyda narsa borligini aytish",
            "There is + bitta · There are + ko‘plik",
            "Joyda nima borligini aytadi: bitta narsa — 'There is', bir "
            "nechta — 'There are'. Uy, xonani tasvirlashda kerak: “There "
            "is a sofa in the room.”",
            [
                ex("There is a bank near my house.", "Uyim yonida bank bor.", "Joyni tasvirlash"),
                ex("There are five people in my family.", "Oilamizda besh kishi bor.", "Oila"),
                ex("Is there a pharmacy here?", "Bu yerda dorixona bormi?", "Yo‘l so‘rash"),
            ],
        ),
        t(
            "Prepositions of place — in, on, under, behind, next to",
            "Narsa qayerda joylashganini aytadi",
            "in · on · under · behind · next to · between",
            "Narsa joyini aytadi: in (ichida), on (ustida), under "
            "(tagida), behind (orqasida), next to (yonida). “The keys are "
            "on the table.” Narsa izlaganda kerak.",
            [
                ex("The cat is under the chair.", "Mushuk stul tagida.", "Narsa izlash"),
                ex("The shop is next to the school.", "Do‘kon maktab yonida.", "Yo‘l"),
                ex("My phone is behind the TV.", "Telefonim televizor orqasida.", "Joyni aytish"),
            ],
        ),
        t(
            "Can / Can’t — ability and permission",
            "Qila olmoq va ruxsat",
            "I can swim · I can’t drive · Can I...?",
            "Qobiliyatni 'can', qila olmaslikni 'can’t' bildiradi: “She "
            "can cook.” Ruxsat so‘rash va muloyim so‘rovda ham: “Can I sit "
            "here?”, “Can you help me?”",
            [
                ex("I can speak two languages.", "Men ikki tilda gapira olaman.", "Qobiliyat"),
                ex("Can I open the window?", "Deraza ochsam bo‘ladimi?", "Ruxsat"),
                ex("Can you help me, please?", "Menga yordam bera olasizmi?", "So‘rov"),
            ],
        ),
        t(
            "Imperatives — commands and instructions",
            "Buyruq va ko‘rsatma gaplar",
            "Open the door. · Don’t worry. · Please sit down.",
            "Fe’l gap boshida keladi: “Open the window.” Inkor: “Don’t be "
            "late.” Muloyimlik uchun 'please'. Yo‘l ko‘rsatish va "
            "ko‘rsatma berishda kerak.",
            [
                ex("Turn left at the corner.", "Burchakdan chapga buriling.", "Yo‘l ko‘rsatish"),
                ex("Please close the door.", "Iltimos, eshikni yoping.", "Iltimos"),
                ex("Don’t worry.", "Xavotir olmang.", "Tinchlantirish"),
            ],
        ),
        t(
            "Object pronouns — me, him, her, us, them",
            "Fe’ldan keyin keladigan olmoshlar",
            "me · you · him · her · it · us · them",
            "Ish kimga qaratilganini aytadi va fe’l yoki predlogdan keyin "
            "keladi: meni — me, uni — him/her, bizni — us, ularni — them. "
            "“I love her.”, “Call me later.”",
            [
                ex("Can you help me?", "Menga yordam bera olasizmi?", "So‘rash"),
                ex("I will call you tonight.", "Bugun kechqurun sizga qo‘ng‘iroq qilaman.", "Kelishuv"),
                ex("I don’t know them.", "Men ularni tanimayman.", "Odamlar"),
            ],
        ),
        t(
            "Like / love / hate + -ing",
            "Nimani yoqtirishni aytish",
            "I like + -ing · I love + -ing · I hate + -ing",
            "Nimani yaxshi ko‘rishni aytish uchun like, love, hate "
            "ishlatiladi va keyin ko‘pincha fe’l-ing keladi: “I like "
            "reading.” Sabab uchun 'because' qo‘shing.",
            [
                ex("I like watching films.", "Men film ko‘rishni yoqtiraman.", "Dam olish"),
                ex("She loves cooking.", "U ovqat pishirishni yaxshi ko‘radi.", "Qiziqish"),
                ex("I don’t like waiting.", "Men kutishni yoqtirmayman.", "Fikr"),
            ],
        ),
        t(
            "Basic conjunctions — and, but, or, because",
            "Gaplarni bog‘laydigan so‘zlar",
            "and (va) · but (lekin) · or (yoki) · because (chunki)",
            "Qisqa gaplarni bog‘lab nutqni ravon qiladi: 'and' qo‘shadi, "
            "'but' zidlaydi, 'or' tanlov beradi, 'because' sabab aytadi. "
            "“I’m tired because I worked a lot.”",
            [
                ex("I like tea but not coffee.", "Choyni yoqtiraman, lekin kofeni emas.", "Fikr"),
                ex("Tea or coffee?", "Choy yoki kofe?", "Tanlov"),
                ex("I’m happy because it’s Friday.", "Xursandman, chunki juma.", "Sabab"),
            ],
        ),
        t(
            "Basic prepositions of time — in, on, at",
            "Vaqt predloglari",
            "at (soat) · on (kun/sana) · in (oy/yil)",
            "Aniq soatga 'at' (at 7), kun va sanaga 'on' (on Monday), oy "
            "va yilga 'in' (in May). “I start work at nine on Monday.” "
            "Uchrashuv belgilaganda kerak.",
            [
                ex("The lesson starts at 8 a.m.", "Dars ertalab 8 da boshlanadi.", "Jadval"),
                ex("I was born on 5th March.", "Men 5-martda tug‘ilganman.", "Tug‘ilgan kun"),
                ex("We meet in the evening.", "Biz kechqurun uchrashamiz.", "Reja"),
            ],
        ),
        t(
            "Countable and uncountable nouns",
            "Sanaladigan va sanalmaydigan otlar",
            "a cup (sanaladi) · water, rice, money (sanalmaydi)",
            "Ba’zi narsalar sanaladi (an apple, three eggs), ba’zilari yo‘q "
            "(water, rice). Sanalmaydiganlar oldiga 'a' qo‘yilmaydi va "
            "ko‘plik -s olmaydi. Oziq-ovqat haqida gapirganda muhim.",
            [
                ex("I need some bread and three eggs.", "Menga non va uchta tuxum kerak.", "Xarid"),
                ex("There is a lot of water.", "Ko‘p suv bor.", "Miqdor"),
                ex("How much rice do we have?", "Qancha guruchimiz bor?", "Oshxona"),
            ],
        ),
        t(
            "Some / any — introduction",
            "“Biroz / hech” miqdor so‘zlari",
            "some (tasdiq) · any (savol va inkor)",
            "'some' tasdiq gapda (I have some money), 'any' savol va "
            "inkorda (Do you have any money? / I don’t have any). Oziq-ovqat "
            "va narsalar haqida gapirishda kerak.",
            [
                ex("I need some water.", "Menga biroz suv kerak.", "Buyurtma"),
                ex("Do you have any questions?", "Savollaringiz bormi?", "Suhbat"),
                ex("There isn’t any milk.", "Sut yo‘q.", "Yo‘qlik"),
            ],
        ),
        t(
            "How much / How many",
            "Qancha? Nechta? degan savollar",
            "How much + sanalmaydigan · How many + sanaladigan",
            "'How many' sanaladigan narsa uchun, 'How much' sanalmaydigan "
            "yoki narx uchun: “How much is this?” — “Bu qancha turadi?” "
            "Bozorda eng kerakli savol.",
            [
                ex("How much is this shirt?", "Bu ko‘ylak qancha?", "Do‘konda"),
                ex("How many brothers do you have?", "Nechta akangiz bor?", "Tanishish"),
                ex("How much sugar do you want?", "Qancha shakar xohlaysiz?", "Mehmonda"),
            ],
        ),
        t(
            "Would like — basic polite requests",
            "“...xohlardim” — muloyim buyurtma",
            "I would like (I’d like) + ot / to + fe’l",
            "'want'dan muloyimroq: “I would like a coffee.” 'to' bilan "
            "ham: “I’d like to book a table.” Kafeda, do‘konda eng "
            "xushmuomala ibora.",
            [
                ex("I’d like a cup of tea, please.", "Menga bir piyola choy bering.", "Kafeda"),
                ex("Would you like some water?", "Suv xohlaysizmi?", "Taklif"),
                ex("I’d like to speak to the manager.", "Menejer bilan gaplashmoqchiman.", "So‘rov"),
            ],
        ),
        t(
            "Let’s — making suggestions",
            "Birgalikda ish taklif qilish",
            "Let’s + fe’l · Let’s not + fe’l",
            "Birgalikda nimadir qilishni taklif qiladi: “Let’s go!” — "
            "“Keling, ketaylik!” Inkor: “Let’s not wait.” Do‘stlar bilan "
            "reja tuzishda tabiiy.",
            [
                ex("Let’s have lunch together.", "Keling, birga tushlik qilaylik.", "Taklif"),
                ex("Let’s go to the park.", "Parkka boraylik.", "Reja"),
                ex("Let’s not be late.", "Kechikmaylik.", "Ogohlantirish"),
            ],
        ),
    ]),
]


ELEMENTARY = [
    sec("O‘tgan zamon", [
        t(
            "Past Simple — was / were",
            "“... edi” degan o‘tgan zamon",
            "I/he/she/it was · you/we/they were",
            "“Bo‘lmoq”ning o‘tgan zamoni: I/he/she/it bilan 'was', "
            "you/we/they bilan 'were'. “I was tired yesterday.” Kechagi "
            "kunni gapirishning birinchi qadami.",
            [
                ex("I was at home yesterday.", "Men kecha uyda edim.", "Kecha qayerda bo‘lgani"),
                ex("The weather was nice.", "Ob-havo yaxshi edi.", "O‘tgan kun"),
                ex("They were happy.", "Ular xursand edi.", "Holat"),
            ],
        ),
        t(
            "Past Simple — regular verbs (-ed)",
            "To‘g‘ri fe’llarga -ed",
            "work → worked · play → played · study → studied",
            "O‘tgan zamonda tugallangan ishlar uchun to‘g‘ri fe’llarga "
            "-ed qo‘shiladi: “I worked yesterday.” Kechagi kuningizni "
            "aytishda asosiy zamon.",
            [
                ex("I watched a film last night.", "Kecha film ko‘rdim.", "Kechagi ish"),
                ex("We visited our grandmother.", "Buvimiznikiga bordik.", "Dam olish kuni"),
                ex("She studied all day.", "U kun bo‘yi o‘qidi.", "Faoliyat"),
            ],
        ),
        t(
            "Past Simple — irregular verbs",
            "Qoidasiz fe’llarning o‘tgan shakli",
            "go → went · eat → ate · see → saw · have → had",
            "Ba’zi fe’llar -ed olmaydi, butunlay o‘zgaradi: go → went, "
            "buy → bought. Ularni yodlab olish kerak. Eng ko‘p "
            "ishlatiladiganlarini mashq qiling.",
            [
                ex("I went to work by bus.", "Ishga avtobusda bordim.", "Yo‘l"),
                ex("We ate plov at lunch.", "Tushlikda osh yedik.", "Ovqat"),
                ex("He bought a new shirt.", "U yangi ko‘ylak oldi.", "Xarid"),
            ],
        ),
        t(
            "Past Simple — affirmative",
            "O‘tgan zamon tasdiq gaplar",
            "I finished · She came · They saw",
            "Tugallangan ish haqida tasdiq gap: fe’l o‘tgan shaklda va "
            "barcha shaxslar uchun bir xil bo‘ladi. “She came late.” "
            "Voqeani bayon qilishda kerak.",
            [
                ex("I finished the book yesterday.", "Kitobni kecha tugatdim.", "Natija"),
                ex("He called me in the morning.", "U menga ertalab qo‘ng‘iroq qildi.", "Voqea"),
                ex("We arrived on time.", "Biz o‘z vaqtida yetib keldik.", "Hikoya"),
            ],
        ),
        t(
            "Past Simple — negative (didn’t)",
            "O‘tgan zamon inkori",
            "didn’t + fe’l (asl shakl)",
            "Inkor uchun 'did not (didn’t)' va fe’l asliga qaytadi: “I "
            "didn’t see him.” (saw emas). Barcha shaxslar uchun bir xil.",
            [
                ex("I didn’t go out yesterday.", "Men kecha tashqariga chiqmadim.", "Kechagi kun"),
                ex("She didn’t like the food.", "U ovqatni yoqtirmadi.", "Fikr"),
                ex("We didn’t have time.", "Vaqtimiz bo‘lmadi.", "Sabab"),
            ],
        ),
        t(
            "Past Simple — questions (did)",
            "O‘tgan zamon savollari",
            "Did you...? + fe’l (asl shakl)",
            "Savolda gap boshida 'Did' va fe’l asl holida: “Did you sleep "
            "well?” Wh- savollari bilan ham: “Where did you go?”",
            [
                ex("Did you have breakfast?", "Nonushta qildingizmi?", "Suhbat"),
                ex("Where did you go?", "Qayerga bordingiz?", "Savol"),
                ex("What did you do yesterday?", "Kecha nima qildingiz?", "Suhbat"),
            ],
        ),
        t(
            "Past time expressions — yesterday, last week, ago",
            "O‘tgan vaqt iboralari",
            "yesterday · last week · two days ago · in 2020",
            "O‘tgan zamon qachon bo‘lganini aytadi: yesterday (kecha), "
            "last week (o‘tgan hafta), ago (oldin): “two days ago”. "
            "Ko‘pincha gap oxirida keladi.",
            [
                ex("I saw her two days ago.", "Uni ikki kun oldin ko‘rdim.", "Vaqt"),
                ex("We moved here last year.", "O‘tgan yili bu yerga ko‘chdik.", "O‘tmish"),
                ex("He called me yesterday.", "U menga kecha qo‘ng‘iroq qildi.", "Voqea"),
            ],
        ),
    ]),
    sec("Hozirgi va kelajak", [
        t(
            "Present Continuous — affirmative",
            "Hozir davom etayotgan ish",
            "am / is / are + fe’l-ing",
            "Aynan hozir davom etayotgan ish uchun: am/is/are + fe’l-ing. "
            "“I am reading now.” Present Simple (odat) bilan "
            "aralashtirmang — bu faqat shu payt.",
            [
                ex("I am cooking dinner now.", "Hozir kechki ovqat tayyorlayapman.", "Hozirgi ish"),
                ex("She is talking on the phone.", "U telefonda gaplashyapti.", "Shu payt"),
                ex("They are playing football.", "Ular futbol o‘ynashyapti.", "Hozir"),
            ],
        ),
        t(
            "Present Continuous — negative and questions",
            "Hozirgi davomiy inkor va savol",
            "I’m not working · Are you working?",
            "Inkor: be + not + -ing (“He isn’t sleeping.”). Savol: be gap "
            "boshida (“Are you listening?”). Shu paytdagi ishni "
            "aniqlashda kerak.",
            [
                ex("I’m not working today.", "Men bugun ishlamayapman.", "Holat"),
                ex("Are you listening to me?", "Meni eshityapsizmi?", "Savol"),
                ex("What are you doing?", "Nima qilyapsan?", "Suhbat"),
            ],
        ),
        t(
            "Present Simple vs Present Continuous",
            "Odat yoki aynan hozirgi ish",
            "I work (odat) · I am working (hozir)",
            "Present Simple — odat, doimiy fakt (I work in a bank). "
            "Present Continuous — aynan hozir (I am working now). To‘g‘ri "
            "tanlash ma’noni aniq qiladi.",
            [
                ex("I usually walk, but today I’m taking a taxi.", "Odatda piyoda yuraman, bugun taksida ketyapman.", "Farq"),
                ex("She speaks English well.", "U inglizchada yaxshi gapiradi.", "Umumiy fakt"),
                ex("She is speaking to the teacher now.", "U hozir o‘qituvchi bilan gaplashyapti.", "Hozir"),
            ],
        ),
        t(
            "Future with be going to — plans and intentions",
            "Rejalashtirilgan kelajak",
            "am / is / are + going to + fe’l",
            "Oldindan rejalashtirilgan ish yoki niyat uchun: “I am going "
            "to visit my friend.” Rejalaringizni aytishda ishlatiladi.",
            [
                ex("I am going to study tonight.", "Bugun kechqurun o‘qimoqchiman.", "Reja"),
                ex("We are going to travel in summer.", "Yozda sayohat qilmoqchimiz.", "Niyat"),
                ex("She is going to buy a car.", "U mashina sotib olmoqchi.", "Reja"),
            ],
        ),
        t(
            "Will — spontaneous decisions and offers",
            "Shu zahoti qaror va taklif",
            "will + fe’l (I’ll help you)",
            "Gapirayotganda qaror qilsak yoki yordam taklif qilsak 'will': "
            "“I’ll help you.”, “I’ll have a coffee.” Oldindan "
            "o‘ylanmagan, shu ondagi qaror.",
            [
                ex("I’ll call you later.", "Keyinroq qo‘ng‘iroq qilaman.", "Qaror"),
                ex("Don’t worry, I’ll help.", "Xavotir olmang, yordam beraman.", "Taklif"),
                ex("I think I’ll have tea.", "Menimcha, choy ichaman.", "Buyurtma"),
            ],
        ),
        t(
            "Will — predictions",
            "Kelajak haqida taxmin",
            "will / won’t + fe’l (I think it will...)",
            "Kelajak haqidagi taxmin yoki bashorat uchun 'will': “I think "
            "it will rain.” Ko‘pincha 'I think', 'maybe', 'probably' "
            "bilan keladi.",
            [
                ex("I think it will rain tomorrow.", "Menimcha, ertaga yomg‘ir yog‘adi.", "Ob-havo"),
                ex("You’ll pass the exam, don’t worry.", "Imtihondan o‘tasiz, xavotir olmang.", "Dalda"),
                ex("Maybe he won’t come.", "Balki u kelmas.", "Ehtimol"),
            ],
        ),
        t(
            "Present Continuous for future arrangements",
            "Kelishilgan kelajak uchrashuvi",
            "am / is / are + fe’l-ing (ertaga, soat 5 da)",
            "Aniq kelishilgan, vaqti belgilangan kelajak ishi uchun "
            "present continuous: “I’m meeting him at five.” Kundalikdagi "
            "rejalashtirilgan uchrashuvlar uchun tabiiy.",
            [
                ex("I’m seeing the doctor tomorrow.", "Ertaga shifokorga boraman.", "Uchrashuv"),
                ex("We’re having dinner with friends tonight.", "Bugun kechqurun do‘stlar bilan ovqatlanamiz.", "Reja"),
                ex("She’s flying to Dubai on Monday.", "U dushanba Dubayga uchadi.", "Sayohat"),
            ],
        ),
    ]),
    sec("Taqqoslash va tasvirlash", [
        t(
            "Adjectives — basic order and usage",
            "Sifatlarning o‘rni",
            "a nice big house (fikr + o‘lcham + ot)",
            "Sifat otdan oldin keladi: “a beautiful dress”. Bir nechta "
            "sifat bo‘lsa, tartib bor: fikr → o‘lcham → yosh → rang: “a "
            "nice small old car”.",
            [
                ex("She has a beautiful red dress.", "Uning chiroyli qizil ko‘ylagi bor.", "Tasvirlash"),
                ex("It’s a big modern house.", "Bu katta zamonaviy uy.", "Uy haqida"),
                ex("He is a tall young man.", "U baland bo‘yli yosh yigit.", "Odam"),
            ],
        ),
        t(
            "Comparative adjectives — bigger, more interesting",
            "Ikki narsani solishtirish (...roq)",
            "qisqa + -er + than · uzun: more + sifat + than",
            "Qisqa sifatlarga -er va 'than': “cheaper than”. Uzunlarga "
            "'more': “more expensive”. Xarid qilganda, tanlaganda kerak.",
            [
                ex("The metro is faster than the bus.", "Metro avtobusdan tezroq.", "Transport"),
                ex("This phone is more expensive.", "Bu telefon qimmatroq.", "Do‘konda"),
                ex("Today is colder than yesterday.", "Bugun kechagidan sovuqroq.", "Ob-havo"),
            ],
        ),
        t(
            "Superlative adjectives — the biggest, the most interesting",
            "Eng ... (uch yoki undan ko‘p)",
            "the + -est · the most + sifat",
            "Bir nechtadan birini ajratsak 'the' + -est: “the cheapest”. "
            "Uzunlarga 'the most': “the most beautiful”. “This is the best "
            "cafe here.”",
            [
                ex("This is the cheapest option.", "Bu eng arzon variant.", "Xarid"),
                ex("He is the tallest in our group.", "U guruhimizda eng novcha.", "Solishtirish"),
                ex("It is the most popular film.", "Bu eng mashhur film.", "Tavsiya"),
            ],
        ),
        t(
            "Irregular comparison — better, worse, farther",
            "Qoidasiz qiyosiy shakllar",
            "good → better → best · bad → worse → worst",
            "Ba’zi sifatlar qoidasiz: good → better → the best, bad → "
            "worse → the worst, far → farther. Ularni yodlab olish kerak: "
            "“This is better than that.”",
            [
                ex("This restaurant is better than that one.", "Bu restoran undan yaxshiroq.", "Tanlov"),
                ex("My headache is worse today.", "Boshim bugun battar og‘riyapti.", "Holat"),
                ex("It’s the best day of my life.", "Bu hayotimdagi eng yaxshi kun.", "His"),
            ],
        ),
        t(
            "As ... as — equal comparison",
            "Ikki narsa teng darajada",
            "as + sifat + as · not as ... as",
            "Ikki narsa teng ekanini aytadi: “She is as tall as me.” "
            "Inkor 'not as ... as' — kamroq: “It’s not as cold as "
            "yesterday.”",
            [
                ex("He is as strong as his brother.", "U akasidek kuchli.", "Solishtirish"),
                ex("This film isn’t as good as the first one.", "Bu film birinchisichalik emas.", "Baho"),
                ex("Come as soon as possible.", "Imkon qadar tezroq kel.", "Iltimos"),
            ],
        ),
        t(
            "Adverbs of manner — slowly, carefully, well",
            "Ishni qanday bajarishni aytadi (-ly)",
            "slow → slowly · careful → carefully · good → well",
            "Ish qanday bajarilganini aytadi, odatda sifatga -ly: “She "
            "speaks slowly.” Istisno: good → well. Fe’ldan keyin keladi.",
            [
                ex("Please speak slowly.", "Iltimos, sekin gapiring.", "Iltimos"),
                ex("He drives carefully.", "U ehtiyotkorlik bilan haydaydi.", "Odat"),
                ex("She sings well.", "U yaxshi kuylaydi.", "Maqtash"),
            ],
        ),
    ]),
    sec("Modal fe’llar va vazifalar", [
        t(
            "Should / Shouldn’t — advice",
            "Maslahat berish",
            "should / shouldn’t + fe’l (asl shakl)",
            "Maslahat uchun 'should' (kerak), inkor 'shouldn’t' (kerak "
            "emas). Fe’l o‘zgarmaydi: “You should rest.”, “You shouldn’t "
            "eat so late.”",
            [
                ex("You should drink more water.", "Ko‘proq suv ichishing kerak.", "Sog‘liq"),
                ex("You shouldn’t work so much.", "Bunchalik ko‘p ishlamasliging kerak.", "Ogohlantirish"),
                ex("Should I call her?", "Unga qo‘ng‘iroq qilaymi?", "Maslahat so‘rash"),
            ],
        ),
        t(
            "Must / Mustn’t — rules and prohibition",
            "Qoida va taqiq",
            "must (shart) · mustn’t (taqiq)",
            "'must' — kuchli majburiyat, qoida (You must wear a seatbelt). "
            "'mustn’t' — taqiq, qilmaslik shart (You mustn’t smoke here). "
            "Qoidalarni aytishda kerak.",
            [
                ex("You must show your ticket.", "Chiptangizni ko‘rsatishingiz shart.", "Qoida"),
                ex("You mustn’t be late.", "Kechikmaslik kerak.", "Taqiq"),
                ex("Students must be quiet in the library.", "Talabalar kutubxonada jim bo‘lishi shart.", "Qoida"),
            ],
        ),
        t(
            "Have to / Don’t have to — obligation and absence of obligation",
            "Shart va shart emas",
            "have to / has to (shart) · don’t have to (shart emas)",
            "'have to' — majburiyat, shart (I have to work). 'don’t have "
            "to' — shart emas, lekin xohlasang qilsang bo‘ladi (You don’t "
            "have to come). 'mustn’t' (taqiq) bilan adashtirmang.",
            [
                ex("I have to wake up early.", "Erta turishim shart.", "Majburiyat"),
                ex("She has to study tonight.", "U bugun kechqurun o‘qishi kerak.", "Zarurat"),
                ex("You don’t have to pay now.", "Hozir to‘lashingiz shart emas.", "Erkinlik"),
            ],
        ),
        t(
            "Could — past ability and polite requests",
            "O‘tmishdagi qobiliyat va muloyim so‘rov",
            "could / couldn’t + fe’l · Could you...?",
            "O‘tmishda qila olishni 'could', olmaslikni 'couldn’t': “I "
            "could swim at five.” Muloyim so‘rovda: “Could you help me?” "
            "— 'can'dan xushmuomalaroq.",
            [
                ex("I could read when I was four.", "To‘rt yoshimda o‘qiy olardim.", "Bolalik"),
                ex("She couldn’t come yesterday.", "U kecha kelolmadi.", "Sabab"),
                ex("Could you open the window?", "Deraza ocha olasizmi?", "So‘rov"),
            ],
        ),
        t(
            "Would like — requests, offers and wishes",
            "Muloyim so‘rov, taklif va xohish",
            "would like + ot / to + fe’l · Would you like...?",
            "Muloyim xohish va taklif uchun: “I’d like a coffee.”, “Would "
            "you like to join us?” Kafeda, mehmonda va rasmiy muloqotda "
            "xushmuomala shakl.",
            [
                ex("I’d like to order, please.", "Buyurtma bermoqchiman.", "Kafeda"),
                ex("Would you like some tea?", "Choy xohlaysizmi?", "Taklif"),
                ex("She’d like to learn French.", "U fransuzchani o‘rganmoqchi.", "Xohish"),
            ],
        ),
    ]),
    sec("Gap tuzish va so‘zlar", [
        t(
            "Some / any / much / many / a lot of",
            "Miqdorni ifodalash",
            "some · any · much (sanalmas) · many (sanaladi) · a lot of",
            "'some' tasdiqda, 'any' savol/inkorda. 'many' sanaladigan "
            "(many books), 'much' sanalmaydigan (much water), 'a lot of' "
            "ikkalasi bilan ham ishlaydi.",
            [
                ex("I don’t have much time.", "Vaqtim ko‘p emas.", "Vaqt"),
                ex("There are many people here.", "Bu yerda ko‘p odam bor.", "Joy"),
                ex("We have a lot of work today.", "Bugun ko‘p ishimiz bor.", "Ish"),
            ],
        ),
        t(
            "A few / a little",
            "Ozgina miqdor",
            "a few + sanaladigan · a little + sanalmaydigan",
            "'a few' sanaladigan narsa uchun (a few friends), 'a little' "
            "sanalmaydigan uchun (a little money). Ikkalasi ham “ozgina, "
            "biroz” ma’nosini beradi.",
            [
                ex("I have a few questions.", "Bir nechta savolim bor.", "Suhbat"),
                ex("Add a little salt.", "Bir oz tuz qo‘shing.", "Oshxona"),
                ex("We have a little time left.", "Bir oz vaqtimiz qoldi.", "Vaqt"),
            ],
        ),
        t(
            "Too / enough",
            "Ortiqcha va yetarli",
            "too + sifat · (not) + sifat + enough",
            "'too' — haddan ortiq, salbiy (too hot — juda issiq). "
            "'enough' — yetarli, sifatdan keyin (big enough). Inkor: “not "
            "warm enough”. Shikoyat va fikrni aytishda kerak.",
            [
                ex("This tea is too hot.", "Bu choy juda issiq.", "Shikoyat"),
                ex("I’m not tall enough.", "Men yetarlicha novcha emasman.", "Kamchilik"),
                ex("Is the room big enough?", "Xona yetarlicha kattami?", "Savol"),
            ],
        ),
        t(
            "Infinitive of purpose — to do something",
            "Maqsad uchun 'to'",
            "... to + fe’l (I went out to buy bread)",
            "Nima maqsadda qilganini aytadi: “I came here to learn "
            "English.” 'Why?' savoliga javob berishning tabiiy yo‘li.",
            [
                ex("I went to the shop to buy milk.", "Sut olish uchun do‘konga bordim.", "Sabab"),
                ex("She called to say thank you.", "U rahmat aytish uchun qo‘ng‘iroq qildi.", "Maqsad"),
                ex("We stopped to rest.", "Dam olish uchun to‘xtadik.", "Sayohat"),
            ],
        ),
        t(
            "Verb + to infinitive — want to, need to, decide to",
            "Fe’l + to + fe’l qolipi",
            "want / need / decide / hope + to + fe’l",
            "Ba’zi fe’llardan keyin 'to + fe’l' keladi: want to, need to, "
            "decide to, hope to. “I want to go.”, “She decided to stay.” "
            "Reja va niyat haqida gapirishda ko‘p kerak.",
            [
                ex("I want to learn Spanish.", "Ispanchani o‘rganmoqchiman.", "Reja"),
                ex("We need to leave now.", "Hozir ketishimiz kerak.", "Zarurat"),
                ex("She decided to move abroad.", "U chet elga ko‘chishga qaror qildi.", "Qaror"),
            ],
        ),
        t(
            "Verb + -ing — enjoy, finish, avoid",
            "Fe’l + -ing qolipi",
            "enjoy / finish / avoid / mind + -ing",
            "Ba’zi fe’llardan keyin -ing keladi: enjoy, finish, avoid, "
            "mind, keep. “I enjoy reading.”, “She finished working.” "
            "Yodlab borish kerak.",
            [
                ex("I enjoy cooking.", "Ovqat pishirishni yoqtiraman.", "Qiziqish"),
                ex("He finished reading the book.", "U kitobni o‘qib tugatdi.", "Natija"),
                ex("Avoid eating too much sugar.", "Ko‘p shakar yeyishdan saqlaning.", "Maslahat"),
            ],
        ),
        t(
            "Basic phrasal verbs",
            "Asosiy iboraviy fe’llar",
            "get up · turn on · look for · give up",
            "Fe’lga kichik so‘z qo‘shilib yangi ma’no beradi: get up "
            "(turmoq), turn on (yoqmoq), look for (izlamoq). Butun ibora "
            "sifatida yodlang. Kundalik nutqda ko‘p uchraydi.",
            [
                ex("I get up at seven.", "Men soat yettida turaman.", "Tartib"),
                ex("Can you turn on the light?", "Chiroqni yoqa olasizmi?", "Iltimos"),
                ex("I’m looking for my keys.", "Kalitimni qidiryapman.", "Izlash"),
            ],
        ),
        t(
            "Prepositions of movement — into, out of, across, through, along",
            "Harakat yo‘nalishi predloglari",
            "into · out of · across · through · along",
            "Harakat yo‘nalishini aytadi: into (ichiga), out of "
            "(ichidan), across (kesib o‘tib), through (orasidan), along "
            "(bo‘ylab). “I walked into the room.”",
            [
                ex("He walked into the office.", "U ofisga kirib keldi.", "Harakat"),
                ex("We drove across the bridge.", "Ko‘prikdan o‘tib ketdik.", "Yo‘l"),
                ex("She came out of the shop.", "U do‘kondan chiqdi.", "Yo‘nalish"),
            ],
        ),
        t(
            "Zero Conditional — facts and general truths",
            "Umumiy haqiqat sharti",
            "If + present simple, present simple",
            "Har doim to‘g‘ri bo‘ladigan fakt uchun: “If you heat water, "
            "it boils.” Ikkala qism ham present simple. 'if' o‘rniga "
            "ko‘pincha 'when' ishlatiladi.",
            [
                ex("If you don’t water plants, they die.", "O‘simlikni sug‘ormasang, qurib qoladi.", "Haqiqat"),
                ex("When it rains, the roads get wet.", "Yomg‘ir yog‘sa, yo‘llar ho‘l bo‘ladi.", "Qoida"),
                ex("If you press this, it turns on.", "Buni bossang, yonadi.", "Ko‘rsatma"),
            ],
        ),
        t(
            "First Conditional — real future possibility",
            "Kelajakdagi real shart",
            "If + present simple, will + fe’l",
            "Kelajakda yuz berishi mumkin bo‘lgan real shart uchun: “If it "
            "rains, I will stay home.” Shart qismi present, natija 'will'. "
            "Reja va ogohlantirishda kerak.",
            [
                ex("If you study, you will pass.", "O‘qisang, o‘tasan.", "Maslahat"),
                ex("If it rains, we will stay home.", "Yomg‘ir yog‘sa, uyda qolamiz.", "Reja"),
                ex("I’ll call you if I’m late.", "Kechiksam, qo‘ng‘iroq qilaman.", "Va’da"),
            ],
        ),
        t(
            "Connectors — so, because, when, before, after",
            "Sabab va vaqtni bog‘lash",
            "so (natija) · because (sabab) · when / before / after (vaqt)",
            "Gaplarni bog‘laydi: 'because' sabab, 'so' natija, 'when, "
            "before, after' vaqt tartibini aytadi. “I was tired, so I "
            "slept.”, “Call me before you leave.”",
            [
                ex("I stayed home because I was ill.", "Kasal bo‘lganim uchun uyda qoldim.", "Sabab"),
                ex("It was late, so we went home.", "Kech bo‘ldi, shuning uchun uyga ketdik.", "Natija"),
                ex("Call me after you arrive.", "Yetib borgach, menga qo‘ng‘iroq qil.", "Vaqt"),
            ],
        ),
    ]),
]


PRE_INTERMEDIATE = [
    sec("Zamonlarni rivojlantirish", [
        t(
            "Present Perfect — have / has + V3",
            "Tajriba va natijasi hozir muhim ish",
            "have / has + past participle (V3)",
            "Hayotiy tajriba yoki natijasi hozir muhim bo‘lgan ish uchun: "
            "“I have finished my homework.” Aniq vaqt aytilmaydi. he/she/it "
            "bilan 'has'.",
            [
                ex("I have finished my homework.", "Uy vazifamni tugatdim.", "Natija"),
                ex("She has lost her keys.", "U kalitini yo‘qotib qo‘ydi.", "Hozirgi holat"),
                ex("We have cleaned the house.", "Uyni tozaladik.", "Tugallangan ish"),
            ],
        ),
        t(
            "Present Perfect — ever / never",
            "Hayotiy tajriba haqida",
            "Have you ever...? · I have never...",
            "Hayot davomidagi tajribani so‘raydi: “Have you ever been "
            "abroad?” Inkor 'never': “I have never tried sushi.” Aniq vaqt "
            "muhim emas.",
            [
                ex("Have you ever been to London?", "Londonda bo‘lganmisiz?", "Tajriba"),
                ex("I have never eaten sushi.", "Men hech qachon sushi yemaganman.", "Tajriba"),
                ex("She has never driven a car.", "U hech qachon mashina haydamagan.", "Tajriba"),
            ],
        ),
        t(
            "Present Perfect — already / yet / just",
            "Allaqachon / hali / endigina",
            "already (tasdiq) · yet (savol/inkor, oxirida) · just (endigina)",
            "'already' — allaqachon bo‘ldi, 'yet' — hali (savol va inkorda, "
            "oxirida), 'just' — endigina. “I have just arrived.”, “Have you "
            "finished yet?”",
            [
                ex("I have already done it.", "Buni allaqachon qildim.", "Natija"),
                ex("Have you eaten yet?", "Ovqatlandingmi hali?", "Savol"),
                ex("She has just left.", "U endigina ketdi.", "Yaqin o‘tmish"),
            ],
        ),
        t(
            "Present Perfect vs Past Simple",
            "Aniq vaqt bo‘lsa Past Simple",
            "I have seen it · I saw it yesterday",
            "Aniq o‘tgan vaqt aytilsa (yesterday) Past Simple. Vaqt "
            "aytilmasa yoki natijasi hozir muhim bo‘lsa Present Perfect. "
            "Bu farq ko‘p xatoga sabab bo‘ladi.",
            [
                ex("I have been to Dubai.", "Men Dubayda bo‘lganman.", "Tajriba"),
                ex("I went to Dubai last year.", "O‘tgan yili Dubayga bordim.", "Aniq vaqt"),
                ex("She has lost her phone.", "U telefonini yo‘qotdi.", "Hozirgi natija"),
            ],
        ),
        t(
            "Present Perfect Continuous — introduction",
            "Qancha vaqtdan beri davom etayotgan ish",
            "have / has been + fe’l-ing",
            "O‘tmishda boshlanib hozir ham davom etayotgan ish uchun: “I "
            "have been working all day.” Ko‘pincha 'for' va 'since' bilan. "
            "Davomiylikka urg‘u beradi.",
            [
                ex("I have been studying English for two years.", "Ikki yildan beri ingliz tili o‘rganyapman.", "Davomiylik"),
                ex("She has been waiting since morning.", "U ertalabdan beri kutyapti.", "Qachondan beri"),
                ex("It has been raining all day.", "Kun bo‘yi yomg‘ir yog‘yapti.", "Davomiy"),
            ],
        ),
        t(
            "Past Continuous — was / were + V-ing",
            "O‘tmishda davom etayotgan ish",
            "was / were + fe’l-ing",
            "O‘tmishning bir paytida davom etayotgan ish uchun: “At 8 p.m. "
            "I was watching TV.” Fonni, davom etayotgan harakatni "
            "tasvirlaydi.",
            [
                ex("I was sleeping at midnight.", "Yarim tunda uxlayotgandim.", "Holat"),
                ex("They were playing in the garden.", "Ular bog‘da o‘ynashayotgandi.", "Fon"),
                ex("What were you doing at 9?", "Soat 9 da nima qilayotganding?", "Savol"),
            ],
        ),
        t(
            "Past Simple vs Past Continuous",
            "Uzoq ish davomida qisqa ish",
            "was/were + -ing (uzun) · past simple (qisqa)",
            "Uzoq, davom etayotgan ish — Past Continuous; uning o‘rtasida "
            "bo‘lgan qisqa ish — Past Simple: “I was cooking when he "
            "called.” 'when' va 'while' bilan keladi.",
            [
                ex("I was reading when you called.", "Qo‘ng‘iroq qilganingda o‘qiyotgandim.", "Ikki ish"),
                ex("While we were walking, it started to rain.", "Yurib ketayotganimizda yomg‘ir boshlandi.", "Voqea"),
                ex("She was cooking when the guests arrived.", "Mehmonlar kelganda u ovqat pishirayotgandi.", "Fon"),
            ],
        ),
        t(
            "Used to — past habits and states",
            "Ilgari bor edi, endi yo‘q",
            "used to + fe’l (asl shakl)",
            "Ilgari odat bo‘lgan, hozir yo‘q ishlar uchun 'used to': “I "
            "used to smoke.” Bolalik va o‘tmish haqida gapirganda qulay. "
            "Inkor: “I didn’t use to...”",
            [
                ex("I used to play football every day.", "Ilgari har kuni futbol o‘ynardim.", "Bolalik"),
                ex("She used to live in a village.", "U ilgari qishloqda yashardi.", "O‘tmish"),
                ex("We didn’t use to have a car.", "Bizda ilgari mashina yo‘q edi.", "Inkor"),
            ],
        ),
    ]),
    sec("Kelajak shakllari", [
        t(
            "Will vs be going to",
            "Qaysi kelajak qachon",
            "will (shu ondagi qaror/taxmin) · going to (reja)",
            "'will' — gapirayotganda qilingan qaror yoki taxmin; 'going "
            "to' — oldindan o‘ylangan reja: “I’m going to start a "
            "course.”, “I think it will be fine.”",
            [
                ex("I think it’ll be sunny.", "Menimcha, quyoshli bo‘ladi.", "Taxmin"),
                ex("I’m going to start a course.", "Kurs boshlamoqchiman.", "Reja"),
                ex("The phone is ringing — I’ll get it.", "Telefon jiringlayapti — men olaman.", "Shu ondagi qaror"),
            ],
        ),
        t(
            "Present Continuous for future arrangements",
            "Kelishilgan uchrashuv",
            "am / is / are + fe’l-ing (aniq vaqt bilan)",
            "Vaqti aniq kelishilgan kelajak ishi uchun present "
            "continuous: “I’m meeting him at five.” Odatda vaqt yoki joy "
            "aytiladi.",
            [
                ex("I’m seeing the doctor tomorrow.", "Ertaga shifokorga boraman.", "Uchrashuv"),
                ex("We’re having a meeting at 3.", "Soat 3 da majlisimiz bor.", "Reja"),
                ex("She’s flying to Dubai on Monday.", "U dushanba Dubayga uchadi.", "Sayohat"),
            ],
        ),
        t(
            "Future time clauses — when, before, after, as soon as",
            "Kelajak vaqt ergash gaplari",
            "when / before / after / as soon as + present (will emas)",
            "Kelajak haqida bo‘lsa ham, vaqt bog‘lovchilaridan keyin "
            "present simple ishlatiladi: “I’ll call you when I arrive.” "
            "(when I will arrive emas).",
            [
                ex("I’ll call you when I get home.", "Uyga yetganimda qo‘ng‘iroq qilaman.", "Reja"),
                ex("Wait here until I come back.", "Men qaytguncha shu yerda kut.", "Ko‘rsatma"),
                ex("As soon as it stops raining, we’ll go.", "Yomg‘ir to‘xtagach, ketamiz.", "Shart"),
            ],
        ),
        t(
            "Future plans, intentions and predictions",
            "Reja, niyat va taxminni ajratish",
            "going to (reja) · will (taxmin) · present continuous (kelishuv)",
            "Niyat va reja — 'going to'; taxmin va bashorat — 'will'; aniq "
            "kelishilgan ish — present continuous. To‘g‘ri tanlash "
            "ma’noni aniq qiladi.",
            [
                ex("I’m going to save money this year.", "Bu yil pul yig‘moqchiman.", "Niyat"),
                ex("Prices will probably rise.", "Narxlar ehtimol oshadi.", "Taxmin"),
                ex("We’re leaving on Friday.", "Juma kuni jo‘naymiz.", "Kelishilgan"),
            ],
        ),
    ]),
    sec("Shart gaplar", [
        t(
            "Zero Conditional — review and extension",
            "Umumiy haqiqatlar (takror)",
            "If + present, present",
            "Doimo to‘g‘ri bo‘ladigan qoida va faktlar: “If you mix blue "
            "and yellow, you get green.” Ko‘rsatma va qoidalarni aytishda "
            "ham ishlatiladi.",
            [
                ex("If you don’t sleep, you feel tired.", "Uxlamasang, charchaysan.", "Haqiqat"),
                ex("If you click here, the file opens.", "Bu yerga bossang, fayl ochiladi.", "Ko‘rsatma"),
                ex("Water freezes if it gets cold enough.", "Yetarlicha sovusa, suv muzlaydi.", "Fakt"),
            ],
        ),
        t(
            "First Conditional — review and extension",
            "Real kelajak sharti (takror)",
            "If + present, will / can / should + fe’l",
            "Real kelajak shartida natija qismida 'will' dan tashqari "
            "'can', 'should', 'may' ham bo‘lishi mumkin: “If you finish "
            "early, you can go home.”",
            [
                ex("If it’s sunny, we can go to the park.", "Quyoshli bo‘lsa, parkka borsak bo‘ladi.", "Imkoniyat"),
                ex("If you feel ill, you should rest.", "Kasal bo‘lsang, dam olishing kerak.", "Maslahat"),
                ex("If he calls, I’ll tell him.", "Qo‘ng‘iroq qilsa, aytaman.", "Va’da"),
            ],
        ),
        t(
            "Second Conditional — unreal or hypothetical situations",
            "Xayoliy, haqiqatga zid holat",
            "If + past simple, would + fe’l",
            "Hozirgi haqiqatga zid yoki ehtimoli kam holat: “If I were "
            "rich, I would travel.” Orzu, taxmin va maslahat berishda "
            "ishlatiladi (If I were you...).",
            [
                ex("If I had time, I would help you.", "Vaqtim bo‘lsa, yordam berardim.", "Xayol"),
                ex("If I were you, I would rest.", "Sening o‘rningda bo‘lsam, dam olardim.", "Maslahat"),
                ex("What would you do if you won?", "Yutsang, nima qilarding?", "Savol"),
            ],
        ),
    ]),
    sec("Modal fe’llar va iboralar", [
        t(
            "Should / ought to — advice",
            "Maslahat (ikki shakl)",
            "should + fe’l · ought to + fe’l",
            "Ikkalasi ham maslahat beradi va ma’nosi bir xil: “You should "
            "rest.” = “You ought to rest.” 'ought to' biroz rasmiyroq "
            "eshitiladi.",
            [
                ex("You should see a doctor.", "Shifokorga ko‘rinishing kerak.", "Maslahat"),
                ex("You ought to apologise.", "Kechirim so‘rashing kerak.", "Tavsiya"),
                ex("We should leave soon.", "Tez orada ketishimiz kerak.", "Maslahat"),
            ],
        ),
        t(
            "Must / have to / should — differences",
            "Majburiyat darajalari",
            "must / have to (kuchli) · should (maslahat)",
            "'must' va 'have to' — kuchli majburiyat (shart), 'should' — "
            "maslahat (kerak). 'must' ichki/shaxsiy, 'have to' tashqi "
            "qoidadan kelib chiqadi.",
            [
                ex("I must finish this today.", "Buni bugun tugatishim shart.", "Majburiyat"),
                ex("I have to wear a uniform at work.", "Ishda forma kiyishim shart.", "Qoida"),
                ex("You should drink more water.", "Ko‘proq suv ichishing kerak.", "Maslahat"),
            ],
        ),
        t(
            "May / might / could — possibility",
            "Ehtimollik",
            "may / might / could + fe’l (asl shakl)",
            "Ehtimolni aytadi: “It might rain.”, “She may be at home.”, "
            "“He could be right.” Hammasi “balki” ma’nosida, ishonch 100% "
            "emas.",
            [
                ex("I might go to the party.", "Balki bazmga boraman.", "Noaniq reja"),
                ex("She may not know about it.", "U bilmasligi mumkin.", "Ehtimol"),
                ex("It could be true.", "Bu rost bo‘lishi mumkin.", "Taxmin"),
            ],
        ),
        t(
            "Could — requests and suggestions",
            "Muloyim so‘rov va taklif",
            "Could you...? · We could + fe’l",
            "Muloyim so‘rovda: “Could you help me?” Taklif berishda: “We "
            "could watch a film.” — 'can'dan yumshoqroq va "
            "xushmuomalaroq.",
            [
                ex("Could you pass the salt?", "Tuzni uzatib yubora olasizmi?", "So‘rov"),
                ex("We could meet on Friday.", "Juma kuni uchrashsak bo‘ladi.", "Taklif"),
                ex("Could I ask you something?", "Bir narsa so‘rasam bo‘ladimi?", "Muloyim savol"),
            ],
        ),
        t(
            "Would — polite requests and preferences",
            "Muloyim so‘rov va afzallik",
            "Would you...? · I’d prefer / I’d rather",
            "Muloyim so‘rov va xohish uchun 'would': “Would you mind "
            "waiting?” Afzallikni aytishda: “I’d prefer tea.”, “I’d rather "
            "stay home.”",
            [
                ex("Would you like to join us?", "Bizga qo‘shilmoqchimisiz?", "Taklif"),
                ex("I’d prefer to sit outside.", "Tashqarida o‘tirishni afzal ko‘raman.", "Afzallik"),
                ex("Would you mind closing the door?", "Eshikni yopsangiz, malol kelmaydimi?", "Muloyim so‘rov"),
            ],
        ),
    ]),
    sec("Gap tuzilmalari", [
        t(
            "Defining Relative Clauses — who / which / that",
            "Odam yoki narsani aniqlaydi",
            "who (odam) · which (narsa) · that (ikkalasi)",
            "Gap ichida qaysi odam yoki narsa ekanini aniqlaydi: “The man "
            "who lives here is a doctor.” Narsani aniqroq aytishda kerak.",
            [
                ex("This is the book that I like.", "Bu men yoqtiradigan kitob.", "Narsa"),
                ex("She is the woman who helped me.", "U menga yordam bergan ayol.", "Odam"),
                ex("I bought a phone which has a good camera.", "Yaxshi kamerali telefon oldim.", "Xarid"),
            ],
        ),
        t(
            "Relative clauses — where / whose",
            "Joy va egalik nisbiy gaplari",
            "where (joy) · whose (egalik)",
            "'where' joyni aniqlaydi (the house where I live), 'whose' "
            "egalikni (the man whose car is red). Tasvirni aniqroq va "
            "boyroq qiladi.",
            [
                ex("This is the café where we met.", "Bu biz uchrashgan kafe.", "Joy"),
                ex("That’s the boy whose father is a pilot.", "U otasi uchuvchi bo‘lgan bola.", "Egalik"),
                ex("I know a place where you can relax.", "Dam oladigan joyni bilaman.", "Tavsiya"),
            ],
        ),
        t(
            "Subject questions vs Object questions",
            "Kim? (ega) va kimni? (to‘ldiruvchi)",
            "Who called you? (ega) · Who did you call? (to‘ldiruvchi)",
            "Savol so‘z ega bo‘lsa 'do/did' ishlatilmaydi: “Who broke "
            "it?” To‘ldiruvchi bo‘lsa odatdagidek: “Who did you see?” Bu "
            "farq savolni to‘g‘ri tuzadi.",
            [
                ex("Who wants tea?", "Kim choy xohlaydi?", "Ega savoli"),
                ex("What happened?", "Nima bo‘ldi?", "Voqea"),
                ex("Who did you meet?", "Kim bilan uchrashding?", "To‘ldiruvchi"),
            ],
        ),
        t(
            "Direct and indirect questions — introduction",
            "To‘g‘ri va muloyim (bilvosita) savol",
            "Where is it? · Could you tell me where it is?",
            "Bilvosita savol muloyimroq va so‘z tartibi odatiy gap kabi "
            "bo‘ladi: “Can you tell me where the bank is?” (where is the "
            "bank emas). Rasmiy vaziyatda qulay.",
            [
                ex("Could you tell me where the station is?", "Bekat qayerdaligini ayta olasizmi?", "Yo‘l so‘rash"),
                ex("Do you know what time it is?", "Soat nechaligini bilasizmi?", "Muloyim savol"),
                ex("I wonder if she is coming.", "U kelarmikan deb o‘ylayapman.", "Noaniqlik"),
            ],
        ),
        t(
            "Gerunds and infinitives — common verb patterns",
            "Fe’ldan keyin -ing yoki to",
            "enjoy/finish + -ing · want/decide + to",
            "Ba’zi fe’llardan keyin -ing (enjoy, avoid), ba’zilaridan "
            "keyin 'to' (want, hope, decide). “I enjoy reading.” ammo “I "
            "want to go.” Yodlab borish kerak.",
            [
                ex("I enjoy swimming.", "Suzishni yoqtiraman.", "Qiziqish"),
                ex("She hopes to travel soon.", "U tez orada sayohat qilishni umid qiladi.", "Umid"),
                ex("Avoid making the same mistake.", "Xuddi shu xatoni qaytarmang.", "Maslahat"),
            ],
        ),
        t(
            "Make / let / allow — introduction",
            "Majbur qilish va ruxsat berish",
            "make sb do · let sb do · allow sb to do",
            "'make' — majbur qilmoq (made me wait), 'let' — ruxsat bermoq "
            "(let me go). make/let dan keyin 'to' yo‘q, 'allow' dan keyin "
            "'to' bor (allowed me to stay).",
            [
                ex("My parents let me travel alone.", "Ota-onam yolg‘iz sayohatga ruxsat berishdi.", "Ruxsat"),
                ex("The teacher made us repeat it.", "O‘qituvchi takrorlashga majbur qildi.", "Majbur"),
                ex("They don’t allow smoking here.", "Bu yerda chekishga ruxsat berishmaydi.", "Qoida"),
            ],
        ),
        t(
            "Reflexive pronouns — myself, yourself, himself...",
            "O‘zim, o‘zing: ish o‘ziga qaytadi",
            "myself · yourself · himself · herself · ourselves · themselves",
            "Ega va to‘ldiruvchi bir xil odam bo‘lsa: “I hurt myself.” 'by "
            "myself' — yolg‘iz o‘zim. Ta’kid uchun ham: “I did it "
            "myself.”",
            [
                ex("I taught myself to cook.", "O‘zim ovqat pishirishni o‘rgandim.", "Mustaqillik"),
                ex("She lives by herself.", "U yolg‘iz yashaydi.", "Holat"),
                ex("Help yourself to some food.", "Marhamat, ovqatdan oling.", "Mehmondo‘stlik"),
            ],
        ),
        t(
            "Both / either / neither",
            "Ikkitadan tanlov",
            "both (ikkalasi) · either (biri) · neither (hech biri)",
            "'both' ikkalasi ham, 'either' ikkisidan biri, 'neither' "
            "ikkalasi ham emas: “Both are good.”, “Neither of them came.” "
            "Tanlov va rad etishda kerak.",
            [
                ex("Both of them are my friends.", "Ikkalasi ham do‘stlarim.", "Ikkisi haqida"),
                ex("You can take either one.", "Istalganini olishing mumkin.", "Tanlov"),
                ex("Neither answer is correct.", "Ikkala javob ham noto‘g‘ri.", "Rad etish"),
            ],
        ),
        t(
            "Quantifiers — a few, a little, plenty of, too much, too many",
            "Miqdor darajalari",
            "a few / a little · plenty of · too much / too many",
            "'a few/a little' — ozgina, 'plenty of' — yetarlicha ko‘p, "
            "'too much/too many' — haddan ortiq. “We have plenty of "
            "time.”, “Too much sugar is bad.”",
            [
                ex("We have plenty of time.", "Vaqtimiz yetarlicha.", "Vaqt"),
                ex("There’s too much noise here.", "Bu yerda shovqin juda ko‘p.", "Shikoyat"),
                ex("I have a little money left.", "Bir oz pulim qoldi.", "Miqdor"),
            ],
        ),
        t(
            "Linking words — although, however, while",
            "Zidlikni bog‘lash",
            "although + gap · however (alohida) · while (taqqoslash)",
            "Qarama-qarshi fikrni bog‘laydi: 'although' bir gapda "
            "(although it was cold), 'however' alohida gapda, 'while' "
            "taqqoslashda. Fikrni nozik ifodalaydi.",
            [
                ex("Although it was late, we continued.", "Kech bo‘lsa-da, davom etdik.", "Zidlik"),
                ex("The plan was good. However, it failed.", "Reja yaxshi edi. Ammo barbod bo‘ldi.", "Qarshi fikr"),
                ex("I like tea, while she prefers coffee.", "Men choyni yoqtiraman, u esa kofeni.", "Taqqoslash"),
            ],
        ),
        t(
            "Prepositions after common verbs and adjectives",
            "Fe’l va sifatdan keyingi predlog",
            "listen to · wait for · afraid of · good at",
            "Ba’zi fe’l va sifatlar o‘zidan keyin aniq predlog talab "
            "qiladi: listen to, wait for, depend on, good at, afraid of. "
            "Ularni juftligi bilan yodlang.",
            [
                ex("I’m waiting for the bus.", "Avtobusni kutyapman.", "Kutish"),
                ex("She’s good at drawing.", "U rasm chizishda mohir.", "Qobiliyat"),
                ex("He’s afraid of dogs.", "U itlardan qo‘rqadi.", "His"),
            ],
        ),
        t(
            "Common phrasal verbs — extended",
            "Ko‘p ishlatiladigan iboraviy fe’llar",
            "find out · give up · look after · take off",
            "Kundalik nutqdagi iboraviy fe’llar: find out (bilib olmoq), "
            "give up (voz kechmoq), look after (qaramoq), take off "
            "(uchmoq / yechmoq). Ma’nosini butun ibora sifatida yodlang.",
            [
                ex("I need to find out the price.", "Narxini bilib olishim kerak.", "Ma’lumot"),
                ex("Don’t give up!", "Taslim bo‘lma!", "Rag‘bat"),
                ex("She looks after her little brother.", "U ukasiga qaraydi.", "G‘amxo‘rlik"),
            ],
        ),
        t(
            "Adjective + preposition",
            "Sifat + predlog birikmalari",
            "interested in · proud of · worried about · keen on",
            "Ko‘p sifatlar maxsus predlog bilan keladi: interested in, "
            "proud of, worried about, good at. “I’m interested in music.” "
            "Juftligi bilan o‘rganing.",
            [
                ex("I’m interested in history.", "Men tarixga qiziqaman.", "Qiziqish"),
                ex("She’s proud of her work.", "U ishidan faxrlanadi.", "His"),
                ex("We’re worried about the exam.", "Imtihondan xavotirdamiz.", "Tashvish"),
            ],
        ),
        t(
            "Verb + preposition",
            "Fe’l + predlog birikmalari",
            "depend on · believe in · apologise for · agree with",
            "Ko‘p fe’llar aniq predlog talab qiladi: depend on, believe "
            "in, apologise for, agree with. “It depends on the weather.” "
            "Juftligi bilan yodlang.",
            [
                ex("It depends on you.", "Bu senga bog‘liq.", "Qaror"),
                ex("I agree with you.", "Men siz bilan roziman.", "Rozilik"),
                ex("He apologised for being late.", "U kechikkani uchun uzr so‘radi.", "Uzr"),
            ],
        ),
    ]),
]


INTERMEDIATE = [
    sec("Perfect zamonlar", [
        t(
            "Present Perfect vs Past Simple — deeper comparison",
            "Tugagan vaqt yoki hozirga bog‘liq ish",
            "I have done (bog‘liq) · I did (tugagan vaqt)",
            "Past Simple — aniq, tugagan o‘tmish (I saw him in 2020). "
            "Present Perfect — vaqt tugamagan yoki natijasi hozir muhim (I "
            "have seen him today). Kontekst zamon tanlashni belgilaydi.",
            [
                ex("I’ve finished — let’s go.", "Tugatdim — ketaylik.", "Hozirgi natija"),
                ex("I finished at 6 yesterday.", "Kecha soat 6 da tugatdim.", "Aniq vaqt"),
                ex("Have you seen this film?", "Bu filmni ko‘rganmisiz?", "Tajriba"),
            ],
        ),
        t(
            "Present Perfect — for / since",
            "Qancha vaqtdan beri",
            "for + davomiylik · since + boshlanish nuqtasi",
            "'for' — qancha muddat (for three years), 'since' — qachondan "
            "beri (since 2020). “I have lived here for five years.” Hozir "
            "ham davom etayotgan holat.",
            [
                ex("I have known her for ten years.", "Uni o‘n yildan beri bilaman.", "Tanishlik"),
                ex("He has worked here since 2019.", "U 2019 yildan beri shu yerda ishlaydi.", "Ish"),
                ex("We’ve been friends since childhood.", "Bolalikdan beri do‘stmiz.", "Do‘stlik"),
            ],
        ),
        t(
            "Present Perfect Continuous",
            "Davomiylikka urg‘u",
            "have / has been + fe’l-ing",
            "O‘tmishda boshlanib hozir ham davom etayotgan yoki yaqqol "
            "natijasi ko‘rinib turgan ish: “I’ve been working all day.” "
            "'for' va 'since' bilan ko‘p keladi.",
            [
                ex("I’ve been studying since morning.", "Ertalabdan beri o‘qiyapman.", "Davomiylik"),
                ex("Why are you tired? — I’ve been running.", "Nega charchagansan? — Yugurgandim.", "Sabab"),
                ex("It’s been raining for hours.", "Soatlab yomg‘ir yog‘yapti.", "Davom etayotgan"),
            ],
        ),
        t(
            "Present Perfect vs Present Perfect Continuous",
            "Natija yoki jarayon",
            "have done (natija) · have been doing (jarayon)",
            "Present Perfect — tugagan natija va miqdor (I’ve written "
            "three letters). Continuous — jarayon va davomiylik (I’ve been "
            "writing letters). Urg‘u farq qiladi.",
            [
                ex("I’ve read three books this month.", "Bu oy uchta kitob o‘qidim.", "Natija/miqdor"),
                ex("I’ve been reading all afternoon.", "Tushdan beri o‘qiyapman.", "Jarayon"),
                ex("She’s painted the room.", "U xonani bo‘yab bo‘ldi.", "Tugagan natija"),
            ],
        ),
        t(
            "Past Perfect — had + V3",
            "O‘tmishdan oldingi o‘tmish",
            "had + past participle (V3)",
            "O‘tmishdagi bir ishdan oldin bo‘lgan boshqa ish uchun: “When "
            "I arrived, the train had already left.” Voqealar tartibini "
            "aniq ko‘rsatadi.",
            [
                ex("She had left before I called.", "Qo‘ng‘iroq qilishimdan oldin u ketgandi.", "Tartib"),
                ex("I had never seen snow before that.", "Bungacha hech qachon qor ko‘rmagandim.", "Tajriba"),
                ex("They had eaten when we arrived.", "Kelganimizda ular ovqatlangandi.", "Tartib"),
            ],
        ),
        t(
            "Past Perfect vs Past Simple",
            "Qaysi ish oldin bo‘lgan",
            "had done (oldinroq) · did (keyin)",
            "Ikki o‘tmish ishdan oldinrog‘i — Past Perfect, keyingisi — "
            "Past Simple: “The film had started when we arrived.” 'before' "
            "va 'after' bilan tartibni aniqlaydi.",
            [
                ex("When we got there, the shop had closed.", "Yetib borganimizda do‘kon yopilgandi.", "Tartib"),
                ex("He had finished before the meeting began.", "Majlis boshlanishidan oldin u tugatgandi.", "Ketma-ketlik"),
                ex("I felt better after I had slept.", "Uxlaganimdan keyin o‘zimni yaxshi his qildim.", "Natija"),
            ],
        ),
        t(
            "Narrative tenses — storytelling",
            "Voqeani hikoya qilish zamonlari",
            "Past Simple + Past Continuous + Past Perfect",
            "Hikoyada zamonlar birga ishlaydi: fon — Past Continuous, "
            "asosiy voqealar — Past Simple, oldingi ish — Past Perfect. "
            "Birga ishlatib ravon hikoya quriladi.",
            [
                ex("It was raining when I left home.", "Uydan chiqqanimda yomg‘ir yog‘ayotgandi.", "Fon"),
                ex("I had locked the door, so I felt safe.", "Eshikni qulflagandim, shuning uchun xotirjam edim.", "Oldingi ish"),
                ex("Suddenly, the phone rang.", "To‘satdan telefon jiringladi.", "Voqea"),
            ],
        ),
    ]),
    sec("O‘tmish va kelajak tuzilmalari", [
        t(
            "Past Continuous — advanced usage",
            "Fon, bir vaqtdagi ishlar, muloyimlik",
            "was / were + -ing (while / as)",
            "Past Continuous fonni, bir vaqtda ketgan ikki ishni (While I "
            "cooked, he watched TV) va muloyim ohangni bildiradi (I was "
            "wondering if...). Hikoyada keng ishlatiladi.",
            [
                ex("While I was cooking, he was setting the table.", "Men ovqat qilayotganimda u dasturxon yozardi.", "Bir vaqtda"),
                ex("I was wondering if you could help.", "Yordam bera olarmikansiz deb o‘ylayotgandim.", "Muloyimlik"),
                ex("The sun was shining and birds were singing.", "Quyosh charaqlar, qushlar sayrardi.", "Fon"),
            ],
        ),
        t(
            "Past Perfect Continuous — introduction",
            "O‘tmishgacha davom etgan jarayon",
            "had been + fe’l-ing",
            "O‘tmishning bir nuqtasigacha davom etib kelgan ish uchun: "
            "“She was tired because she had been working all day.” Sabab "
            "va davomiylikni ko‘rsatadi.",
            [
                ex("He had been driving for hours before he stopped.", "To‘xtashidan oldin soatlab haydab kelayotgandi.", "Davomiylik"),
                ex("I was wet because it had been raining.", "Yomg‘ir yog‘ib turgani uchun ho‘l bo‘lgandim.", "Sabab"),
                ex("They had been waiting for an hour.", "Ular bir soatdan beri kutayotgandi.", "Jarayon"),
            ],
        ),
        t(
            "Future forms — will / going to / Present Continuous",
            "Uchta kelajak shaklini birga ishlatish",
            "will (taxmin) · going to (reja) · present continuous (kelishuv)",
            "Suhbatda uch shakl birga keladi: taxmin — will, niyat/reja — "
            "going to, aniq kelishilgan uchrashuv — present continuous. "
            "To‘g‘ri tanlash tabiiy nutq beradi.",
            [
                ex("I’m meeting Ali at 6, so I’ll be busy.", "6 da Ali bilan uchrashaman, shuning uchun band bo‘laman.", "Reja + natija"),
                ex("I think they’ll win.", "Menimcha, ular yutadi.", "Taxmin"),
                ex("We’re going to paint the house.", "Uyni bo‘yamoqchimiz.", "Niyat"),
            ],
        ),
        t(
            "Future Continuous — introduction",
            "Kelajakda davom etayotgan ish",
            "will be + fe’l-ing",
            "Kelajakning bir paytida davom etayotgan ish uchun: “This time "
            "tomorrow I’ll be flying to Dubai.” Rejadagi vaqtli ishni "
            "tasvirlaydi.",
            [
                ex("This time next week I’ll be resting.", "Keyingi hafta shu payt dam olayotgan bo‘laman.", "Reja"),
                ex("Don’t call at 8 — I’ll be driving.", "8 da qo‘ng‘iroq qilma — haydab ketayotgan bo‘laman.", "Holat"),
                ex("They’ll be waiting for us.", "Ular bizni kutayotgan bo‘lishadi.", "Taxmin"),
            ],
        ),
    ]),
    sec("Shart gaplar", [
        t(
            "Zero Conditional — advanced application",
            "Qoida, ko‘rsatma va avtomatik natija",
            "If / When + present, present",
            "Umumiy haqiqatdan tashqari texnik ko‘rsatma va qoidalarda "
            "ham: “If the light turns red, you stop.” Avtomatik, "
            "doimiy natijani bildiradi.",
            [
                ex("If you don’t save the file, you lose it.", "Faylni saqlamasang, yo‘qotasan.", "Ko‘rsatma"),
                ex("When you heat metal, it expands.", "Metalni qizdirsang, kengayadi.", "Fakt"),
                ex("If customers complain, we apologise.", "Mijozlar shikoyat qilsa, uzr so‘raymiz.", "Qoida"),
            ],
        ),
        t(
            "First Conditional — advanced application",
            "Ogohlantirish, va’da, shart-taklif",
            "If + present, will / might / imperative",
            "Real shart natijasida 'will' dan tashqari 'might', buyruq "
            "ham bo‘ladi: “If you see him, tell him to call me.” "
            "Ogohlantirish va va’dada keng.",
            [
                ex("If you don’t hurry, you’ll miss the bus.", "Shoshilmasang, avtobusga kechikasan.", "Ogohlantirish"),
                ex("If it rains, we might stay in.", "Yomg‘ir yog‘sa, uyda qolishimiz mumkin.", "Ehtimol"),
                ex("If you need help, call me.", "Yordam kerak bo‘lsa, qo‘ng‘iroq qil.", "Taklif"),
            ],
        ),
        t(
            "Second Conditional — deeper usage",
            "Orzu, maslahat va xayoliy holat",
            "If + past simple, would / could / might + fe’l",
            "Xayoliy holatda natija qismida 'would' dan tashqari 'could', "
            "'might' ham keladi: “If I had more money, I could travel.” "
            "Orzu va maslahatda kuchli.",
            [
                ex("If I spoke French, I could work in Paris.", "Fransuzcha gapirsam, Parijda ishlay olardim.", "Imkoniyat"),
                ex("If I were you, I’d accept the offer.", "Sening o‘rningda bo‘lsam, taklifni qabul qilardim.", "Maslahat"),
                ex("If we left now, we might catch the train.", "Hozir chiqsak, poyezdga ulgurishimiz mumkin.", "Ehtimol"),
            ],
        ),
        t(
            "Third Conditional — introduction",
            "O‘tmishdagi afsus",
            "If + had + V3, would have + V3",
            "O‘tmishda bo‘lmagan ish haqida afsus yoki taxmin: “If I had "
            "studied, I would have passed.” Endi o‘zgartirib bo‘lmaydigan "
            "holat.",
            [
                ex("If I had known, I would have helped.", "Bilganimda, yordam bergan bo‘lardim.", "Afsus"),
                ex("She would have come if you had invited her.", "Taklif qilganingda, u kelgan bo‘lardi.", "Taxmin"),
                ex("If we had left earlier, we wouldn’t have missed it.", "Ertaroq chiqqanimizda, kechikmasdik.", "Tahlil"),
            ],
        ),
        t(
            "Conditional sentences with unless",
            "“...masa” sharti",
            "unless + present = if not",
            "'unless' = if not (agar ...masa): “I won’t go unless you "
            "come.” — “Sen kelmasang, bormayman.” Shartni teskari tomondan "
            "ifodalaydi.",
            [
                ex("I won’t help unless you ask.", "So‘ramasang, yordam bermayman.", "Shart"),
                ex("You’ll be late unless you hurry.", "Shoshilmasang, kechikasan.", "Ogohlantirish"),
                ex("We’ll stay unless it rains.", "Yomg‘ir yog‘masa, qolamiz.", "Reja"),
            ],
        ),
    ]),
    sec("Modal fe’llar", [
        t(
            "Must / can’t / might — deduction",
            "Taxminni ishonch darajasiga ko‘ra",
            "must be (aniq) · might be (ehtimol) · can’t be (imkonsiz)",
            "'must be' — deyarli aniq (U charchagan bo‘lsa kerak), 'might/"
            "could be' — ehtimol, 'can’t be' — bo‘lishi mumkin emas. "
            "Hozirgi holat haqida mantiqiy taxmin.",
            [
                ex("He must be tired after work.", "Ishdan keyin u charchagan bo‘lsa kerak.", "Ishonchli taxmin"),
                ex("She might be at home.", "U uyda bo‘lishi mumkin.", "Ehtimol"),
                ex("That can’t be true.", "Bu rost bo‘lishi mumkin emas.", "Rad etish"),
            ],
        ),
        t(
            "Should / must / have to — differences",
            "Maslahat va majburiyat farqi",
            "should (maslahat) · must / have to (majburiyat)",
            "'should' — maslahat (yaxshi bo‘lardi), 'must' — ichki kuchli "
            "zarurat, 'have to' — tashqi qoidadan majburiyat. Darajani "
            "to‘g‘ri tanlash muhim.",
            [
                ex("You should call her.", "Unga qo‘ng‘iroq qilganing ma’qul.", "Maslahat"),
                ex("I must see a doctor — the pain is bad.", "Shifokorga ko‘rinishim shart — og‘riq kuchli.", "Ichki zarurat"),
                ex("We have to submit the form by Friday.", "Juma kungacha forma topshirishimiz shart.", "Qoida"),
            ],
        ),
        t(
            "Should have — introduction to past advice",
            "O‘tmishdagi afsus va tanqid",
            "should have + V3",
            "O‘tmishda qilish kerak bo‘lgan, lekin qilinmagan ish uchun: "
            "“You should have called.” — “Qo‘ng‘iroq qilishing kerak edi.” "
            "Yumshoq tanqid va afsus bildiradi.",
            [
                ex("You should have told me.", "Menga aytishing kerak edi.", "Tanqid"),
                ex("I should have studied harder.", "Ko‘proq o‘qishim kerak edi.", "Afsus"),
                ex("We shouldn’t have left so late.", "Bunchalik kech chiqmasligimiz kerak edi.", "Afsus"),
            ],
        ),
        t(
            "Could have / might have — past possibility",
            "O‘tmishdagi imkoniyat va ehtimol",
            "could have / might have + V3",
            "'could have' — qila olardi (lekin qilmadi), 'might/may have' "
            "— bo‘lgan bo‘lishi mumkin (taxmin): “He might have forgotten.” "
            "O‘tmishdagi imkoniyat va ehtimolni ifodalaydi.",
            [
                ex("I could have helped you.", "Senga yordam bera olardim.", "Imkoniyat"),
                ex("He might have missed the bus.", "U avtobusga kechikkan bo‘lishi mumkin.", "Taxmin"),
                ex("She could have won, but she gave up.", "Yutishi mumkin edi, lekin taslim bo‘ldi.", "Imkoniyat"),
            ],
        ),
    ]),
    sec("Grammatik tuzilmalar", [
        t(
            "Passive Voice — Present Simple and Past Simple",
            "Majhul nisbat: hozirgi va o‘tgan",
            "is / are + V3 · was / were + V3",
            "Ishni kim qilgani muhim bo‘lmaganda: “English is spoken "
            "here.”, “The house was built in 1990.” Fe’l 'be' + 3-shaklda "
            "bo‘ladi.",
            [
                ex("Coffee is grown in Brazil.", "Kofe Braziliyada yetishtiriladi.", "Fakt"),
                ex("This house was built in 1990.", "Bu uy 1990 yilda qurilgan.", "Tarix"),
                ex("My car was stolen yesterday.", "Mashinam kecha o‘g‘irlandi.", "Voqea"),
            ],
        ),
        t(
            "Passive Voice — introduction to other tenses",
            "Majhul nisbat boshqa zamonlarda",
            "will be + V3 · has been + V3 · is being + V3",
            "Majhul har zamonda 'be' ning shu zamondagi shakli + 3-shakl: "
            "future (will be done), present perfect (has been done), "
            "continuous (is being done). Rasmiy tilda ko‘p.",
            [
                ex("The report will be sent tomorrow.", "Hisobot ertaga yuboriladi.", "Kelajak"),
                ex("The bridge has been repaired.", "Ko‘prik ta’mirlandi.", "Natija"),
                ex("The road is being built now.", "Yo‘l hozir qurilmoqda.", "Jarayon"),
            ],
        ),
        t(
            "Reported Speech — statements",
            "Gapni yetkazish",
            "say / tell + (that) + gap",
            "Birovning gapini yetkazganda 'say' yoki 'tell' ishlatiladi: "
            "“He said (that) he was busy.” 'tell' dan keyin odam keladi "
            "(told me).",
            [
                ex("He said he was tired.", "U charchaganini aytdi.", "Yetkazish"),
                ex("She told me she liked it.", "U yoqqanini aytdi.", "Yetkazish"),
                ex("They said they would come.", "Ular kelishini aytishdi.", "Va’da"),
            ],
        ),
        t(
            "Reported Speech — tense changes",
            "Zamon bir qadam orqaga suriladi",
            "present → past · will → would · can → could",
            "Gapni yetkazganda zamon bir qadam orqaga suriladi: “I am "
            "tired” → “He said he was tired.” 'will → would', 'can → "
            "could'. Vaqt va joy so‘zlari ham o‘zgaradi.",
            [
                ex("“I am busy” → He said he was busy.", "“Men bandman” → U band ekanini aytdi.", "Zamon o‘zgarishi"),
                ex("“I will call” → She said she would call.", "“Qo‘ng‘iroq qilaman” → U qo‘ng‘iroq qilishini aytdi.", "will→would"),
                ex("“I can swim” → He said he could swim.", "“Suza olaman” → U suza olishini aytdi.", "can→could"),
            ],
        ),
        t(
            "Reported Questions",
            "Savolni yetkazish",
            "asked + if/whether · asked + wh- + odatiy tartib",
            "Savolni yetkazganda tartib odatiy gapga aylanadi (do/did "
            "tushadi): “Where do you live?” → “She asked where I lived.” "
            "Ha/yo‘q savoli uchun 'if/whether'.",
            [
                ex("He asked where I worked.", "U qayerda ishlashimni so‘radi.", "Yetkazish"),
                ex("She asked if I was free.", "U bo‘shligimni so‘radi.", "Ha/yo‘q"),
                ex("They asked when the train would leave.", "Poyezd qachon jo‘nashini so‘rashdi.", "Ma’lumot"),
            ],
        ),
        t(
            "Gerunds and infinitives — expanded verb patterns",
            "Kengaytirilgan fe’l qoliplari",
            "verb + -ing · verb + to · verb + sb + to",
            "Qoliplar kengayadi: “stop + -ing/to”, “ask sb to do”, “let sb "
            "do”. Ba’zi fe’llar ikkala shaklni ham oladi, lekin ma’no "
            "o‘zgaradi. Yodlab borish kerak.",
            [
                ex("I want you to be happy.", "Baxtli bo‘lishingni istayman.", "verb+sb+to"),
                ex("She suggested going by train.", "U poyezdda borishni taklif qildi.", "verb+-ing"),
                ex("We decided to wait.", "Kutishga qaror qildik.", "verb+to"),
            ],
        ),
        t(
            "Relative clauses — defining and non-defining",
            "Aniqlovchi va qo‘shimcha nisbiy gaplar",
            "defining (vergulsiz) · non-defining (, who/which ,)",
            "Aniqlovchi — zarur ma’lumot, vergulsiz (The man who called...). "
            "Qo‘shimcha — zarur emas, vergul bilan (My boss, who is kind, "
            "...). Qo‘shimchada 'that' ishlatilmaydi.",
            [
                ex("The man who called is my uncle.", "Qo‘ng‘iroq qilgan odam amakim.", "Aniqlovchi"),
                ex("My boss, who is very kind, helped me.", "Juda mehribon bo‘lgan boshlig‘im menga yordam berdi.", "Qo‘shimcha"),
                ex("Samarkand, which is ancient, is beautiful.", "Qadimiy bo‘lgan Samarqand go‘zal.", "Qo‘shimcha"),
            ],
        ),
        t(
            "Relative pronouns — omission of who / which / that",
            "Nisbiy olmoshni tushirish",
            "the book (that) I read · the man (who) I met",
            "Nisbiy olmosh to‘ldiruvchi bo‘lsa, uni tushirib qoldirish "
            "mumkin: “the book I read” (that tushirilgan). Ega bo‘lsa "
            "tushirilmaydi.",
            [
                ex("The film I saw was great.", "Men ko‘rgan film zo‘r edi.", "Tushirilgan"),
                ex("The people we met were kind.", "Biz uchrashgan odamlar mehribon edi.", "Tushirilgan"),
                ex("The house I live in is old.", "Men yashaydigan uy eski.", "Tushirilgan"),
            ],
        ),
        t(
            "Question tags",
            "Gap oxiridagi kichik savol",
            "You are tired, aren’t you? · He works, doesn’t he?",
            "Tasdiq so‘rash uchun gap oxiriga qo‘shiladi: tasdiqdan keyin "
            "inkor tag, inkordan keyin tasdiq tag. “It’s cold, isn’t it?” "
            "Suhbatda tasdiq olishga yordam beradi.",
            [
                ex("You’re from Tashkent, aren’t you?", "Siz Toshkentdansiz, shundaymi?", "Tasdiq"),
                ex("She doesn’t eat meat, does she?", "U go‘sht yemaydi, shundaymi?", "Aniqlashtirish"),
                ex("It’s a nice day, isn’t it?", "Kun yaxshi, shundaymi?", "Suhbat"),
            ],
        ),
        t(
            "Verb + object + infinitive",
            "Kimnidir biror ishga undash",
            "want / ask / tell / advise + sb + to + fe’l",
            "Kimdandir ish qilishni so‘rash yoki istash: “I want you to "
            "come.”, “She asked me to wait.” Fe’l + odam + 'to' + fe’l "
            "tartibi. Iltimos va ko‘rsatmada ko‘p kerak.",
            [
                ex("I want you to listen carefully.", "Diqqat bilan tinglashingni istayman.", "Istak"),
                ex("She told me to wait outside.", "U menga tashqarida kutishni aytdi.", "Ko‘rsatma"),
                ex("The doctor advised him to rest.", "Shifokor unga dam olishni maslahat berdi.", "Maslahat"),
            ],
        ),
        t(
            "Make / let / allow — differences",
            "Majbur, ruxsat va yo‘l qo‘yish farqi",
            "make sb do · let sb do · allow sb to do",
            "'make' — majbur qilmoq (to siz), 'let' — ruxsat bermoq (to "
            "siz, norasmiy), 'allow' — ruxsat bermoq (to bilan, "
            "rasmiyroq). Majhul shaklda 'make' to oladi: was made to "
            "wait.",
            [
                ex("They made him apologise.", "Uni kechirim so‘rashga majbur qilishdi.", "Majbur"),
                ex("Let me explain.", "Tushuntirishimga ruxsat bering.", "Ruxsat"),
                ex("Visitors are allowed to take photos.", "Mehmonlarga suratga olishga ruxsat.", "Rasmiy ruxsat"),
            ],
        ),
        t(
            "Used to vs be used to — introduction",
            "Ilgari qilardim yoki ko‘nikkanman",
            "used to + fe’l (o‘tmish odati) · be used to + -ing (ko‘nikish)",
            "'used to + fe’l' — ilgari qilardim, endi yo‘q. 'be used to + "
            "-ing' — ko‘nikkanman, o‘rganib qolganman: “I’m used to "
            "waking up early.” Ma’nolar butunlay farq qiladi.",
            [
                ex("I used to live in a village.", "Ilgari qishloqda yashardim.", "O‘tmish odati"),
                ex("I’m used to the cold now.", "Endi sovuqqa ko‘nikkanman.", "Ko‘nikish"),
                ex("She isn’t used to driving here.", "U bu yerda haydashga ko‘nikmagan.", "Ko‘nikmaslik"),
            ],
        ),
        t(
            "Would — past habits",
            "O‘tmishdagi takroriy odat",
            "would + fe’l (takroriy o‘tmish ishi)",
            "O‘tmishdagi takroriy odatlar uchun 'would': “Every summer we "
            "would visit grandma.” Holat fe’llari (be, have) bilan "
            "ishlatilmaydi — u yerda faqat 'used to'.",
            [
                ex("On Fridays he would take us fishing.", "Juma kunlari u bizni baliq oviga olib borardi.", "Xotira"),
                ex("We would play outside all day.", "Kun bo‘yi tashqarida o‘ynardik.", "Bolalik"),
                ex("She would always sing in the morning.", "U doim ertalab kuylardi.", "Odat"),
            ],
        ),
        t(
            "So / such",
            "Darajani kuchaytirish",
            "so + sifat/ravish · such + (a) + ot",
            "'so' sifat yoki ravish bilan (so hot), 'such' ot bilan (such "
            "a nice day). Ko‘pincha natija bilan: “It was so cold that I "
            "stayed home.”",
            [
                ex("It was so cold that I stayed home.", "Shunchalik sovuq ediki, uyda qoldim.", "Natija"),
                ex("It’s such a good idea.", "Bu shunday ajoyib fikr.", "Maqtash"),
                ex("She’s so kind.", "U juda mehribon.", "Baho"),
            ],
        ),
        t(
            "Too / enough — advanced usage",
            "Ortiqcha va yetarli (kengaytirilgan)",
            "too + sifat + to · (not) + sifat + enough + to",
            "'too ... to' — shunchalik ...ki, qila olmaydi (too tired to "
            "walk). 'enough ... to' — qilishga yetarli (old enough to "
            "drive). Imkoniyat va cheklovni ifodalaydi.",
            [
                ex("It’s too late to call her.", "Unga qo‘ng‘iroq qilish uchun juda kech.", "Cheklov"),
                ex("He’s old enough to decide.", "U qaror qilishga yetarli yoshda.", "Imkoniyat"),
                ex("I’m not strong enough to lift it.", "Uni ko‘tarishga kuchim yetmaydi.", "Cheklov"),
            ],
        ),
        t(
            "Quantifiers — all / most / each / every / none",
            "Guruhdagi miqdor",
            "all · most · each · every · none",
            "Guruh haqida: 'all' hammasi, 'most' ko‘pchiligi, 'each/every' "
            "har biri, 'none' hech biri. “Most of my friends work.”, “None "
            "of them came.”",
            [
                ex("Most of the students passed.", "Talabalarning ko‘pchiligi o‘tdi.", "Natija"),
                ex("None of us knew the answer.", "Hech birimiz javobni bilmasdik.", "Holat"),
                ex("Each room has a window.", "Har bir xonada deraza bor.", "Tasvirlash"),
            ],
        ),
        t(
            "Comparatives — much / far / a lot / a bit",
            "Qiyos farqini kuchaytirish/yumshatish",
            "much / far / a lot + qiyosiy · a bit / slightly + qiyosiy",
            "Farqni kuchaytirish uchun 'much', 'far', 'a lot' (much "
            "cheaper), yumshatish uchun 'a bit', 'slightly' (a bit "
            "colder). Taqqoslashni aniqroq qiladi.",
            [
                ex("This laptop is much faster.", "Bu noutbuk ancha tezroq.", "Kuchaytirish"),
                ex("Today is a bit warmer.", "Bugun biroz iliqroq.", "Yumshatish"),
                ex("The new office is far bigger.", "Yangi ofis ancha katta.", "O‘zgarish"),
            ],
        ),
        t(
            "Linking words — despite / in spite of / therefore / whereas",
            "Zidlik, natija va taqqoslash bog‘lovchilari",
            "despite / in spite of + ot/-ing · therefore (natija) · whereas (zid)",
            "'despite/in spite of' ot yoki -ing bilan (despite the rain), "
            "'therefore' natija, 'whereas' ikki fikrni zidlaydi. Rasmiy va "
            "yozma uslubda keng ishlatiladi.",
            [
                ex("Despite the rain, we went out.", "Yomg‘irga qaramay, chiqdik.", "Qarshilik"),
                ex("He was ill; therefore, he stayed home.", "U kasal edi; shuning uchun uyda qoldi.", "Natija"),
                ex("I like tea, whereas she prefers coffee.", "Men choyni yoqtiraman, u esa kofeni.", "Taqqoslash"),
            ],
        ),
    ]),
]


UPPER_INTERMEDIATE = [
    sec("Murakkab zamon tuzilmalari", [
        t(
            "Present Perfect vs Present Perfect Continuous — advanced",
            "Natija yoki jarayon va davomiylik",
            "have done (natija/miqdor) · have been doing (jarayon)",
            "Present Perfect tugagan natija va miqdorga urg‘u beradi, "
            "Continuous esa davom etgan jarayon va uning ta’siriga. “I’ve "
            "written five emails” ≠ “I’ve been writing emails.”",
            [
                ex("I’ve fixed three bugs today.", "Bugun uchta xatoni tuzatdim.", "Natija/miqdor"),
                ex("I’ve been fixing bugs all day.", "Kun bo‘yi xatolarni tuzatyapman.", "Jarayon"),
                ex("Your eyes are red — have you been crying?", "Ko‘zlaring qizargan — yig‘layotganmiding?", "Ta’sir"),
            ],
        ),
        t(
            "Past Perfect vs Past Perfect Continuous",
            "Tugagan ish yoki davom etgan jarayon",
            "had done (tugagan) · had been doing (davomiy)",
            "Past Perfect o‘tmishdan oldingi tugagan ishni, Continuous esa "
            "o‘sha nuqtagacha davom etib kelgan jarayonni bildiradi. "
            "“She had cooked” ≠ “She had been cooking.”",
            [
                ex("He was tired; he had been working all night.", "U charchagandi; tun bo‘yi ishlagandi.", "Davomiylik"),
                ex("By 9, she had finished the report.", "9 ga kelib u hisobotni tugatgandi.", "Tugagan"),
                ex("The ground was wet; it had been raining.", "Yer ho‘l edi; yomg‘ir yog‘ib turgandi.", "Sabab"),
            ],
        ),
        t(
            "Narrative tenses — storytelling in detail",
            "Batafsil hikoya qilish",
            "Past Simple + Continuous + Perfect + Perfect Continuous",
            "To‘liq hikoyada to‘rt zamon birga ishlaydi: fon (was doing), "
            "oldingi ish (had done), davomiylik (had been doing), asosiy "
            "voqealar (did). Ravon, jonli bayon beradi.",
            [
                ex("I had been walking for an hour when it started to rain.", "Bir soat yurgan edim, yomg‘ir boshlandi.", "Davomiylik + voqea"),
                ex("She had left before we arrived.", "Biz kelishimizdan oldin u ketgandi.", "Oldingi ish"),
                ex("The sun was setting as we reached the top.", "Cho‘qqiga yetganimizda quyosh botayotgandi.", "Fon"),
            ],
        ),
        t(
            "Future Perfect — will have + V3",
            "Kelajakdagi paytga tugagan ish",
            "will have + past participle (by + vaqt)",
            "Kelajakning muayyan nuqtasiga qadar tugaydigan ish uchun: “By "
            "2030 I will have graduated.” Ko‘pincha 'by' bilan muddat "
            "aytiladi.",
            [
                ex("By Friday I’ll have finished the project.", "Juma kungacha loyihani tugatgan bo‘laman.", "Muddat"),
                ex("She’ll have left by the time we arrive.", "Biz yetib borguncha u ketgan bo‘ladi.", "Tartib"),
                ex("In a year I’ll have saved enough.", "Bir yilda yetarli jamg‘argan bo‘laman.", "Maqsad"),
            ],
        ),
        t(
            "Future Continuous — will be + V-ing",
            "Kelajakda davom etayotgan ish",
            "will be + fe’l-ing",
            "Kelajakning bir paytida davom etayotgan ishni bildiradi: "
            "“This time tomorrow I’ll be flying.” Muloyim savolda ham: "
            "“Will you be using the car?”",
            [
                ex("This time next week I’ll be resting.", "Keyingi hafta shu payt dam olayotgan bo‘laman.", "Reja"),
                ex("Will you be joining us tonight?", "Bugun kechqurun bizga qo‘shilasizmi?", "Muloyim savol"),
                ex("They’ll be waiting at the station.", "Ular bekatda kutayotgan bo‘lishadi.", "Taxmin"),
            ],
        ),
        t(
            "Future Perfect Continuous — introduction",
            "Kelajak paytigacha davom etgan jarayon",
            "will have been + fe’l-ing (for + muddat)",
            "Kelajakdagi bir nuqtaga qadar qancha vaqt davom etayotganini "
            "aytadi: “By June I’ll have been working here for ten years.” "
            "Uzoq davomiylikka urg‘u beradi.",
            [
                ex("By next month I’ll have been studying for a year.", "Keyingi oyga bir yildan beri o‘qiyotgan bo‘laman.", "Davomiylik"),
                ex("She’ll have been driving for six hours by then.", "Ungacha u olti soatdan beri haydab kelayotgan bo‘ladi.", "Muddat"),
                ex("They’ll have been living here for a decade.", "Ular bu yerda o‘n yildan beri yashayotgan bo‘lishadi.", "Uzoq muddat"),
            ],
        ),
        t(
            "Future in the past — was/were going to",
            "O‘tmishda rejalashtirilgan kelajak",
            "was / were going to · would + fe’l",
            "O‘tmishning bir nuqtasidan kelajakka qarab aytilgan reja: “I "
            "was going to call you, but I forgot.” Ko‘pincha reja amalga "
            "oshmaganini bildiradi.",
            [
                ex("We were going to travel, but it rained.", "Sayohat qilmoqchi edik, lekin yomg‘ir yog‘di.", "Buzilgan reja"),
                ex("She said she would help later.", "U keyinroq yordam berishini aytgandi.", "Va’da"),
                ex("I thought it was going to work.", "Men ishlaydi deb o‘ylagandim.", "Kutilgan natija"),
            ],
        ),
        t(
            "Mixed tense usage in context",
            "Kontekstda zamonlarni aralash ishlatish",
            "har bir gap o‘z zamonida, mantiqqa mos",
            "Tabiiy nutqda zamonlar kontekstga qarab aralashadi: o‘tmish, "
            "hozir va kelajak bir suhbatda uchraydi. Asosiysi — har bir "
            "ishning vaqtini to‘g‘ri aks ettirish.",
            [
                ex("I’ve lived here for years, and I’m moving next month.", "Yillar beri shu yerda yashayman, keyingi oy ko‘chaman.", "Hozir + kelajak"),
                ex("I was tired, so now I feel better after resting.", "Charchagandim, dam olgach endi yaxshiman.", "O‘tmish + hozir"),
                ex("She had studied law before she became a writer.", "Yozuvchi bo‘lishdan oldin u huquqni o‘qigandi.", "Tartib"),
            ],
        ),
    ]),
    sec("Murakkab shart gaplar", [
        t(
            "Third Conditional — full usage",
            "O‘tmishdagi afsus va taxmin (to‘liq)",
            "If + had + V3, would / could / might have + V3",
            "O‘tmishda bo‘lmagan ish uchun natija qismida 'would have' dan "
            "tashqari 'could have', 'might have' ham: “If I had studied, I "
            "could have passed.” Afsus va imkoniyatni ifodalaydi.",
            [
                ex("If I had known, I would have told you.", "Bilganimda, senga aytgan bo‘lardim.", "Afsus"),
                ex("If we had left earlier, we might have caught it.", "Ertaroq chiqqanimizda, ulgurgan bo‘lardik.", "Ehtimol"),
                ex("She could have helped if you had asked.", "So‘raganingda, u yordam bera olardi.", "Imkoniyat"),
            ],
        ),
        t(
            "Mixed Conditionals — past/present combinations",
            "O‘tmish shart, hozirgi natija",
            "If + had + V3, would + fe’l (hozir)",
            "O‘tmishdagi shart hozirgi natijaga bog‘lanadi: “If I had "
            "studied medicine, I would be a doctor now.” Vaqt qatlamlari "
            "aralashadi.",
            [
                ex("If I had saved money, I’d be rich now.", "Pul yiqqanimda, hozir boy bo‘lardim.", "O‘tmish → hozir"),
                ex("If she had slept, she wouldn’t be tired now.", "Uxlaganda, hozir charchamagan bo‘lardi.", "Natija"),
                ex("If I were braver, I would have said it.", "Jasurroq bo‘lganimda, aytgan bo‘lardim.", "Hozirgi xususiyat → o‘tmish"),
            ],
        ),
        t(
            "Unless / provided that / as long as",
            "Shartning turli ifodalari",
            "unless (…masa) · provided that / as long as (…sa, bo‘ladi)",
            "'unless' = if not. 'provided that / as long as' — shart "
            "bajarilsa ruxsat: “You can stay as long as you’re quiet.” "
            "Shartni aniq va rasmiy ifodalaydi.",
            [
                ex("I won’t go unless you come.", "Sen kelmasang, bormayman.", "Shart"),
                ex("You can borrow it provided that you return it.", "Qaytarsang, olib turishing mumkin.", "Ruxsat sharti"),
                ex("It’s fine as long as everyone agrees.", "Hamma rozi bo‘lsa, yaxshi.", "Kelishuv"),
            ],
        ),
        t(
            "Conditional inversion — introduction",
            "“If”siz shart (teskari tartib)",
            "Were I ... · Had I known ... · Should you ...",
            "Rasmiy uslubda 'if' tushirilib, yordamchi fe’l oldinga "
            "chiqadi: “Had I known, I would have helped.” (= If I had "
            "known). Rasmiy va ta’sirli ohang beradi.",
            [
                ex("Were I in charge, I would change it.", "Rahbar bo‘lsam, o‘zgartirardim.", "Rasmiy"),
                ex("Had they asked, we would have agreed.", "So‘raganlarida, rozi bo‘lardik.", "O‘tmish"),
                ex("Should you need help, let me know.", "Yordam kerak bo‘lsa, ayting.", "Rasmiy xat"),
            ],
        ),
    ]),
    sec("Modal va o‘tmish taxmini", [
        t(
            "Must / may / might / can’t — deduction",
            "Ishonch darajasiga ko‘ra taxmin",
            "must (aniq) · may/might (ehtimol) · can’t (imkonsiz)",
            "Hozirgi holat haqida mantiqiy taxmin: 'must' deyarli aniq, "
            "'may/might/could' ehtimol, 'can’t' imkonsiz. “She must be "
            "home — the lights are on.”",
            [
                ex("He must be very rich.", "U juda boy bo‘lsa kerak.", "Ishonchli taxmin"),
                ex("They might be stuck in traffic.", "Ular tirbandlikda qolgan bo‘lishi mumkin.", "Ehtimol"),
                ex("She can’t be serious!", "U jiddiy bo‘lishi mumkin emas!", "Rad etish"),
            ],
        ),
        t(
            "Should have / could have / might have",
            "O‘tmish haqida afsus, imkoniyat, taxmin",
            "should have (afsus) · could have (imkoniyat) · might have (taxmin)",
            "'should have' — qilish kerak edi (afsus/tanqid), 'could have' "
            "— qila olardi, 'might/may have' — qilgan bo‘lishi mumkin. "
            "O‘tmishga turlicha qarashni beradi.",
            [
                ex("You should have told me earlier.", "Menga oldinroq aytishing kerak edi.", "Tanqid"),
                ex("I could have gone, but I was tired.", "Borishim mumkin edi, lekin charchagandim.", "Imkoniyat"),
                ex("He might have forgotten.", "U unutgan bo‘lishi mumkin.", "Taxmin"),
            ],
        ),
        t(
            "Needn’t have vs didn’t need to",
            "Keraksiz qilingan va kerak bo‘lmagan ish",
            "needn’t have done (behuda qildi) · didn’t need to (kerak emasdi)",
            "'needn’t have + V3' — ish qilindi, lekin kerak emas edi. "
            "'didn’t need to' — kerak bo‘lmagani uchun qilinmadi (ko‘pincha "
            "qilinmagan). Nozik, lekin muhim farq.",
            [
                ex("You needn’t have cooked — we ate already.", "Ovqat qilishing shart emasdi — biz yegandik.", "Behuda qilingan"),
                ex("I didn’t need to buy milk, so I didn’t.", "Sut olish kerak emasdi, shuning uchun olmadim.", "Qilinmagan"),
                ex("She needn’t have worried.", "U behuda xavotirlanibdi.", "Keraksiz tashvish"),
            ],
        ),
        t(
            "Had better / would rather",
            "Kuchli tavsiya va afzallik",
            "had better + fe’l · would rather + fe’l",
            "'had better' — kuchli maslahat, ogohlantirish (You’d better "
            "hurry). 'would rather' — afzal ko‘rish (I’d rather stay). "
            "Ikkalasidan keyin 'to'siz fe’l keladi.",
            [
                ex("You’d better see a doctor.", "Shifokorga ko‘ringaning ma’qul.", "Ogohlantirish"),
                ex("I’d rather walk than drive.", "Haydashdan ko‘ra piyoda yuraman.", "Afzallik"),
                ex("We’d better leave now.", "Hozir ketganimiz ma’qul.", "Maslahat"),
            ],
        ),
        t(
            "Modal verbs for probability and certainty",
            "Ehtimol va aniqlik darajalari",
            "will / must (aniq) · should (kutilgan) · may / might (ehtimol)",
            "Ishonch darajasini ifodalaydi: 'will/must' deyarli aniq, "
            "'should' kutilgan natija, 'may/might/could' ehtimol. “The "
            "parcel should arrive today.”",
            [
                ex("The train should be here soon.", "Poyezd tez orada keladi (kutilgan).", "Kutilgan"),
                ex("That’ll be the postman.", "Bu pochtachi bo‘lsa kerak.", "Aniq taxmin"),
                ex("It may snow tonight.", "Bugun kechqurun qor yog‘ishi mumkin.", "Ehtimol"),
            ],
        ),
    ]),
    sec("Murakkab grammatika", [
        t(
            "Passive Voice — all major tenses",
            "Majhul nisbat barcha zamonlarda",
            "be (har zamonda) + V3",
            "Majhul har zamonda 'be' ning shu zamondagi shakli + 3-shakl: "
            "is done, was done, has been done, will be done, is being "
            "done. Rasmiy va ilmiy tilda keng.",
            [
                ex("The results have been published.", "Natijalar e’lon qilindi.", "Present perfect"),
                ex("The road is being repaired.", "Yo‘l ta’mirlanmoqda.", "Continuous"),
                ex("The decision will be made tomorrow.", "Qaror ertaga qabul qilinadi.", "Future"),
            ],
        ),
        t(
            "Advanced Passive — reporting structures",
            "Rasmiy, manbasiz xabar berish",
            "It is said that ... · He is believed to ...",
            "Umumiy fikr yoki xabarni manbasiz, rasmiy aytish: “He is said "
            "to be very rich.” — “Uni juda boy deyishadi.” Yangilik va "
            "rasmiy matnlarda ko‘p uchraydi.",
            [
                ex("He is believed to be innocent.", "Uni aybsiz deb hisoblashadi.", "Rasmiy fikr"),
                ex("The company is said to be growing.", "Kompaniya o‘smoqda deyishadi.", "Xabar"),
                ex("She is thought to have left.", "U ketgan deb o‘ylashadi.", "Taxmin"),
            ],
        ),
        t(
            "Causative — have / get something done",
            "Ishni boshqaga qildirish",
            "have / get + narsa + V3",
            "Ishni o‘zing emas, boshqa odam qilsa: “I had my car "
            "repaired.” — “Mashinamni tuzattirdim.” (usta qildi). Xizmat "
            "haqida gapirganda kerak.",
            [
                ex("I had my hair cut yesterday.", "Kecha sochimni oldirdim.", "Xizmat"),
                ex("We’re getting our house painted.", "Uyimizni bo‘yattiryapmiz.", "Ta’mirlash"),
                ex("She had her phone fixed.", "U telefonini tuzattirdi.", "Ta’mir"),
            ],
        ),
        t(
            "Reported Speech — questions, commands and requests",
            "Savol, buyruq va iltimosni yetkazish",
            "asked if/wh- · told sb to do · asked sb to do",
            "Savolni 'asked if/wh-' bilan, buyruq va iltimosni 'told/asked "
            "+ to + fe’l' bilan yetkazamiz: “She told me to wait.”, “He "
            "asked if I was ready.”",
            [
                ex("He asked where I lived.", "U qayerda yashashimni so‘radi.", "Savol"),
                ex("The teacher told us to be quiet.", "O‘qituvchi jim bo‘lishimizni aytdi.", "Buyruq"),
                ex("She asked me to help her.", "U mendan yordam so‘radi.", "Iltimos"),
            ],
        ),
        t(
            "Gerunds vs infinitives — meaning changes",
            "Ma’no o‘zgaradigan fe’llar",
            "stop doing ≠ stop to do · try doing ≠ try to do",
            "Ba’zi fe’llarda -ing va 'to' ma’noni o‘zgartiradi: “stop "
            "smoking” (tashlamoq) ≠ “stop to smoke” (chekish uchun "
            "to‘xtamoq). “try doing” (sinab ko‘rmoq) ≠ “try to do” "
            "(urinmoq).",
            [
                ex("I stopped eating sugar.", "Shakar yeyishni tashladim.", "Odatni tashlash"),
                ex("He stopped to tie his shoes.", "U poyabzalini bog‘lash uchun to‘xtadi.", "Maqsad"),
                ex("Try adding more salt.", "Ko‘proq tuz qo‘shib ko‘ring.", "Sinab ko‘rish"),
            ],
        ),
        t(
            "Stop / remember / forget / regret + -ing or to",
            "Xotira va ma’no farqi",
            "remember doing (o‘tmish) · remember to do (vazifa)",
            "“remember doing” — qilganini eslamoq (o‘tmish), “remember to "
            "do” — qilishni unutmaslik (kelajak vazifa). “regret doing” — "
            "qilganidan afsus; “regret to say” — rasmiy afsus.",
            [
                ex("Remember to lock the door.", "Eshikni qulflashni unutma.", "Vazifa"),
                ex("I remember meeting her once.", "Uni bir marta uchratganimni eslayman.", "Xotira"),
                ex("I regret telling him.", "Unga aytganimdan afsusdaman.", "Afsus"),
            ],
        ),
        t(
            "Relative clauses — advanced forms",
            "Nisbiy gaplarning murakkab shakllari",
            "some of whom · all of which · the reason why",
            "Rasmiy uslubda miqdor va sabab bilan: “many friends, some of "
            "whom live abroad”, “the reason why...”. Fikrni aniq va boy "
            "ifodalaydi.",
            [
                ex("She wrote books, all of which sold well.", "U kitoblar yozdi, hammasi yaxshi sotildi.", "Miqdor"),
                ex("That’s the reason why I left.", "Ketganimning sababi shu.", "Sabab"),
                ex("We met ten people, most of whom were students.", "O‘n kishi uchratdik, aksariyati talaba edi.", "Guruh"),
            ],
        ),
        t(
            "Relative clauses with prepositions",
            "Predlogli nisbiy gaplar",
            "the person I spoke to · the man to whom I spoke",
            "Predlog oddiy nutqda gap oxirida (the person I spoke to), "
            "rasmiy uslubda olmosh oldida (to whom I spoke) keladi. "
            "Ikkala shakl ham to‘g‘ri.",
            [
                ex("The man I was talking to is a lawyer.", "Men gaplashgan odam advokat.", "Oddiy"),
                ex("This is the house in which she grew up.", "Bu u o‘sgan uy.", "Rasmiy"),
                ex("The topic we discussed was complex.", "Biz muhokama qilgan mavzu murakkab edi.", "Tushirilgan"),
            ],
        ),
        t(
            "Non-defining relative clauses — advanced usage",
            "Qo‘shimcha nisbiy gaplar (kengaytirilgan)",
            ", which ... , (butun gapga izoh)",
            "Qo‘shimcha gap butun bir fikrga ham izoh berishi mumkin: “He "
            "was late, which annoyed everyone.” Bu yerda 'which' oldingi "
            "butun gapni anglatadi.",
            [
                ex("He passed the exam, which pleased his parents.", "U imtihondan o‘tdi, bu ota-onasini quvontirdi.", "Butun gapga izoh"),
                ex("She didn’t call, which was strange.", "U qo‘ng‘iroq qilmadi, bu g‘alati edi.", "Izoh"),
                ex("They cancelled the trip, which upset us.", "Ular sayohatni bekor qilishdi, bu bizni xafa qildi.", "Natija-izoh"),
            ],
        ),
        t(
            "Wish / If only — present and past regrets",
            "Hozirgi va o‘tmish afsusi",
            "wish + past (hozir) · wish + had + V3 (o‘tmish)",
            "Hozirgi holatga afsus: “I wish I had more time.” O‘tmishga "
            "afsus: “I wish I had studied.” 'If only' kuchliroq ohang "
            "beradi.",
            [
                ex("I wish I could speak French.", "Koshki fransuzcha gapira olsam.", "Hozirgi orzu"),
                ex("I wish I had saved money.", "Koshki pul yiqqan bo‘lsam.", "O‘tmish afsusi"),
                ex("If only I had listened!", "Koshki quloq solganimda!", "Kuchli afsus"),
            ],
        ),
        t(
            "Wish + would — complaints and desired changes",
            "Boshqaning odatidan norozilik",
            "wish + somebody + would + fe’l",
            "Boshqa odamning takroriy xatti-harakatidan norozilik yoki "
            "o‘zgarish istagini bildiradi: “I wish you would listen.” O‘z "
            "harakatimiz uchun ishlatilmaydi.",
            [
                ex("I wish it would stop raining.", "Koshki yomg‘ir to‘xtasa.", "Noqulaylik"),
                ex("I wish he would call back.", "Koshki u qayta qo‘ng‘iroq qilsa.", "Kutish"),
                ex("I wish they would be quiet.", "Koshki ular jim bo‘lishsa.", "Norozilik"),
            ],
        ),
        t(
            "Would / used to — past habits",
            "O‘tmishdagi odat (ikki shakl)",
            "used to + fe’l · would + fe’l (takroriy)",
            "Ikkalasi ham o‘tmish odatini bildiradi, lekin holat fe’llari "
            "(be, have, know) bilan faqat 'used to' ishlatiladi, 'would' "
            "emas. “We used to live...” / “We would visit...”",
            [
                ex("We used to have a dog.", "Bizda ilgari it bor edi.", "Holat (used to)"),
                ex("Every summer we would go camping.", "Har yozda cho‘l sayohatiga borardik.", "Takroriy ish"),
                ex("She used to be very shy.", "U ilgari juda uyatchan edi.", "Holat"),
            ],
        ),
    ]),
    sec("Murakkab gap qurish", [
        t(
            "Articles — a / an / the / zero article",
            "Artikllarni to‘g‘ri tanlash",
            "a/an (noaniq) · the (aniq) · zero (umumiy/mavhum)",
            "'a/an' — noaniq bitta narsa, 'the' — aniq, ma’lum narsa, "
            "artikl yo‘q — umumiy ko‘plik yoki mavhum tushuncha (Dogs are "
            "loyal; Life is short).",
            [
                ex("The book on the table is mine.", "Stol ustidagi kitob meniki.", "Aniq"),
                ex("Dogs are loyal animals.", "Itlar sodiq hayvonlar.", "Umumiy"),
                ex("Honesty is important.", "Halollik muhim.", "Mavhum"),
            ],
        ),
        t(
            "Quantifiers — all, both, either, neither, none",
            "Guruh miqdori va tanlov",
            "all / both · either / neither · none",
            "'all' hammasi (uch+), 'both' ikkisi ham, 'either' ikkisidan "
            "biri, 'neither' hech biri, 'none' hech qaysi. Fe’l soni "
            "diqqat talab qiladi (neither is / none of them are).",
            [
                ex("Both options are good.", "Ikkala variant ham yaxshi.", "Ikkisi"),
                ex("Neither of them agreed.", "Ikkalasi ham rozi bo‘lmadi.", "Rad etish"),
                ex("All of us were tired.", "Hammamiz charchagandik.", "Hammasi"),
            ],
        ),
        t(
            "Although / even though / despite / in spite of",
            "Zidlikni ifodalash shakllari",
            "although / even though + gap · despite / in spite of + ot/-ing",
            "'although/even though' gap bilan (although it was cold), "
            "'despite/in spite of' ot yoki -ing bilan (despite the cold). "
            "'even though' kuchliroq ta’kid beradi.",
            [
                ex("Although he was tired, he kept working.", "Charchagan bo‘lsa-da, ishlashda davom etdi.", "Zidlik"),
                ex("Despite the noise, she slept well.", "Shovqinga qaramay, u yaxshi uxladi.", "Qarshilik"),
                ex("Even though it’s expensive, I’ll buy it.", "Qimmat bo‘lsa ham, sotib olaman.", "Kuchli ta’kid"),
            ],
        ),
        t(
            "Whereas / while — contrast",
            "Ikki fikrni qarama-qarshi qo‘yish",
            "..., whereas ... · ..., while ...",
            "Ikki holatni taqqoslab zidlaydi: “He likes coffee, whereas I "
            "prefer tea.” Rasmiy va yozma uslubda fikrlarni solishtirishda "
            "ishlatiladi.",
            [
                ex("Some save, whereas others spend.", "Ba’zilar jamg‘aradi, boshqalari sarflaydi.", "Taqqoslash"),
                ex("My sister is quiet, while I am talkative.", "Singlim jimgina, men esa gapdon.", "Farq"),
                ex("The first plan was cheap, whereas this is costly.", "Birinchi reja arzon edi, bu esa qimmat.", "Variant"),
            ],
        ),
        t(
            "Linking words — however, therefore, moreover, nevertheless",
            "Rasmiy bog‘lovchi so‘zlar",
            "however (zid) · therefore (natija) · moreover (qo‘shimcha) · nevertheless (shunga qaramay)",
            "Yozma va rasmiy nutqda fikrlarni bog‘laydi: 'however' zid, "
            "'therefore' natija, 'moreover' qo‘shimcha dalil, "
            "'nevertheless' kutilmagan natija. Odatda vergul bilan "
            "ajratiladi.",
            [
                ex("The plan was risky. Nevertheless, it worked.", "Reja xavfli edi. Shunga qaramay, ishladi.", "Kutilmagan"),
                ex("Sales fell; therefore, prices rose.", "Savdo tushdi; shuning uchun narx oshdi.", "Natija"),
                ex("It’s cheap. Moreover, it’s reliable.", "U arzon. Bundan tashqari, ishonchli.", "Qo‘shimcha"),
            ],
        ),
        t(
            "Adjective order",
            "Sifatlarning tartibi",
            "fikr → o‘lcham → yosh → shakl → rang → kelib chiqish → material",
            "Bir nechta sifat bir otni aniqlasa, tartib bor: fikr, "
            "o‘lcham, yosh, rang, material. “a lovely small old round "
            "brown wooden table.” Tabiiy eshitilishi uchun muhim.",
            [
                ex("a beautiful old Italian car", "chiroyli eski italyan mashinasi", "Tartib"),
                ex("a small round wooden table", "kichik dumaloq yog‘och stol", "Tartib"),
                ex("an expensive black leather bag", "qimmat qora charm sumka", "Tartib"),
            ],
        ),
        t(
            "Gradable and non-gradable adjectives",
            "Darajalanadigan va darajalanmaydigan sifatlar",
            "very + gradable · absolutely + non-gradable",
            "Oddiy (gradable) sifatlar 'very' bilan (very big). Kuchli "
            "(non-gradable) sifatlar 'absolutely' bilan (absolutely huge, "
            "not very huge). To‘g‘ri juftlik nutqni tabiiy qiladi.",
            [
                ex("It was absolutely freezing.", "Juda ayozli edi.", "Non-gradable"),
                ex("The soup is very hot.", "Sho‘rva juda issiq.", "Gradable"),
                ex("The view was completely breathtaking.", "Manzara nihoyatda maftunkor edi.", "Non-gradable"),
            ],
        ),
        t(
            "Intensifying adverbs — absolutely, completely, highly, extremely",
            "Kuchaytiruvchi ravishlar",
            "absolutely / completely (non-gradable) · highly / extremely",
            "Sifatni kuchaytiradi, lekin juftligiga qarab tanlanadi: "
            "'absolutely sure', 'highly likely', 'extremely important'. "
            "Noto‘g‘ri juftlik g‘aliz eshitiladi.",
            [
                ex("I’m absolutely certain.", "Men mutlaqo aminman.", "Ishonch"),
                ex("It’s highly unlikely.", "Bu juda ham ehtimoldan yiroq.", "Ehtimol"),
                ex("She was extremely kind.", "U nihoyatda mehribon edi.", "Baho"),
            ],
        ),
        t(
            "Comparatives — far, much, considerably, slightly",
            "Qiyos farqini aniq ifodalash",
            "far / much / considerably (katta farq) · slightly / a bit (kichik)",
            "Farq hajmini aniqlaydi: 'far/much/considerably' katta farq, "
            "'slightly/a bit' kichik farq. “considerably more expensive”, "
            "“slightly better”. Rasmiy uslubda aniqlik beradi.",
            [
                ex("This is considerably more expensive.", "Bu ancha qimmatroq.", "Katta farq"),
                ex("The second version is slightly better.", "Ikkinchi variant sal yaxshiroq.", "Kichik farq"),
                ex("Prices are much higher now.", "Narxlar hozir ancha baland.", "Katta farq"),
            ],
        ),
        t(
            "Verb patterns — verb + object + infinitive",
            "Fe’l + to‘ldiruvchi + infinitiv",
            "want / expect / allow / force + sb + to + fe’l",
            "Ko‘p fe’llar odam + 'to' + fe’l qolipini oladi: “I expect you "
            "to arrive on time.”, “They forced him to leave.” Rasmiy va "
            "aniq ko‘rsatmada ishlatiladi.",
            [
                ex("We expect everyone to participate.", "Hammadan ishtirok etishini kutamiz.", "Kutish"),
                ex("The rules require us to wear ID.", "Qoidalar bizdan tanishuv taqishni talab qiladi.", "Talab"),
                ex("She encouraged me to apply.", "U meni ariza berishga undadi.", "Rag‘bat"),
            ],
        ),
        t(
            "Complex prepositions and dependent prepositions",
            "Murakkab va bog‘liq predloglar",
            "according to · in terms of · responsible for · capable of",
            "Murakkab predloglar bir necha so‘zdan iborat (according to, "
            "in spite of, in terms of). Bog‘liq predloglar fe’l/sifatga "
            "biriktirilgan (responsible for, capable of). Juftligi bilan "
            "yodlang.",
            [
                ex("According to the report, sales rose.", "Hisobotga ko‘ra, savdo oshdi.", "Murakkab predlog"),
                ex("He’s responsible for the team.", "U jamoa uchun javobgar.", "Bog‘liq predlog"),
                ex("In terms of cost, it’s cheaper.", "Narx jihatidan u arzonroq.", "Rasmiy ibora"),
            ],
        ),
    ]),
]


ADVANCED = [
    sec("Murakkab shartlar va subjunktiv", [
        t(
            "Advanced Conditional structures",
            "Aralash va kengaytirilgan shartlar",
            "mixed · implied · continuous conditionals",
            "Murakkab shartlar vaqt qatlamlarini aralashtiradi va 'if'siz, "
            "ishora orqali ham ifodalanadi: “But for your help, I would "
            "have failed.” Fikrni nozik va aniq beradi.",
            [
                ex("Had it not been for you, I’d have given up.", "Sen bo‘lmaganingda, taslim bo‘lardim.", "O‘tmish sharti"),
                ex("Were it not for the rain, we’d be outside.", "Yomg‘ir bo‘lmaganida, tashqarida bo‘lardik.", "Hozirgi natija"),
                ex("Supposing you won, what would you do?", "Faraz qilaylik, yutding — nima qilarding?", "Faraz"),
            ],
        ),
        t(
            "Conditional inversion — Had I known...",
            "“If”siz teskari tartibli shart",
            "Had I ... · Were I ... · Should you ...",
            "Rasmiy uslubda 'if' tushirilib yordamchi fe’l oldinga "
            "chiqadi: “Had I known, I would have helped.” Adabiy va rasmiy "
            "nutqda ta’sirli ohang beradi.",
            [
                ex("Had I known, I’d have acted differently.", "Bilganimda, boshqacha ish tutardim.", "O‘tmish"),
                ex("Were she here, she’d agree.", "U shu yerda bo‘lsa, rozi bo‘lardi.", "Hozir"),
                ex("Should anything change, let me know.", "Biror narsa o‘zgarsa, xabar bering.", "Rasmiy"),
            ],
        ),
        t(
            "Were to / Should / Had in formal conditionals",
            "Rasmiy shart konstruksiyalari",
            "If I were to ... · Should you ... · Had I ...",
            "'were to' — ehtimoli kam farazni ta’kidlaydi (If I were to "
            "lose my job...). 'should' — kam ehtimolli kelajak, 'had' — "
            "o‘tmish. Rasmiy xat va nutqda qo‘llanadi.",
            [
                ex("If I were to accept, what then?", "Faraz, rozi bo‘lsam — keyinchi?", "Faraz"),
                ex("Should you require help, call us.", "Yordam kerak bo‘lsa, qo‘ng‘iroq qiling.", "Rasmiy taklif"),
                ex("Had they agreed, we’d have signed.", "Rozi bo‘lishganda, imzolagan bo‘lardik.", "O‘tmish"),
            ],
        ),
        t(
            "Subjunctive — It is essential that he be...",
            "Talab va tavsiya subjunktivi",
            "suggest / insist / essential + that + asl fe’l",
            "Talab, tavsiya va zarurat bildiruvchi fe’l/sifatdan keyin "
            "fe’l asl shaklda qoladi (shaxs o‘zgarmaydi): “It is essential "
            "that he be present.”, “I suggest that she apply.” Rasmiy "
            "uslub belgisi.",
            [
                ex("The board insists that he resign.", "Kengash uning iste’foga chiqishini talab qiladi.", "Talab"),
                ex("It’s vital that everyone be informed.", "Hammaning xabardor bo‘lishi juda muhim.", "Zarurat"),
                ex("I recommend that she take the exam early.", "Imtihonni erta topshirishini tavsiya qilaman.", "Tavsiya"),
            ],
        ),
        t(
            "Wish / If only — advanced structures",
            "Afsus va istakning nozik shakllari",
            "wish + past / had + V3 / would",
            "Afsusning uch shakli: hozirgi holat (wish + past), o‘tmish "
            "(wish + had + V3), boshqaning odati (wish + would). 'If only' "
            "ohangni kuchaytiradi.",
            [
                ex("If only I had taken that chance.", "Koshki o‘sha imkoniyatdan foydalanganimda.", "O‘tmish"),
                ex("I wish things were different.", "Koshki hammasi boshqacha bo‘lsa.", "Hozir"),
                ex("I wish you wouldn’t interrupt.", "Koshki gapimni bo‘lmasang.", "Odat"),
            ],
        ),
        t(
            "As if / As though",
            "Go‘yo — haqiqatga zid taqqoslash",
            "as if / as though + past (noreal)",
            "Narsa qanday ko‘rinishini yoki noreal taqqoslashni bildiradi: "
            "“He talks as if he knew everything.” Noreal holatda o‘tgan "
            "zamon shakli ishlatiladi.",
            [
                ex("She looks as if she had seen a ghost.", "U go‘yo arvoh ko‘rganday ko‘rinadi.", "Taassurot"),
                ex("He acts as though he owned the place.", "U go‘yo bu yer o‘ziniki bo‘lganday.", "Xulq"),
                ex("It feels as if winter will never end.", "Go‘yo qish hech tugamaydiganday.", "His"),
            ],
        ),
        t(
            "Would rather / It’s time + past forms",
            "Afzallik va turtki (noreal o‘tmish)",
            "I’d rather you + past · It’s time we + past",
            "Hozirgi istak va turtkini o‘tgan zamon shakli bilan "
            "ifodalaydi: “I’d rather you didn’t smoke.”, “It’s time we "
            "left.” Noreal ma’no (hozirni anglatadi).",
            [
                ex("I’d rather you called me later.", "Keyinroq qo‘ng‘iroq qilganingni afzal ko‘raman.", "Xohish"),
                ex("It’s time you found a job.", "Ish topadigan vaqting bo‘ldi.", "Turtki"),
                ex("It’s high time we started.", "Boshlaydigan payt allaqachon bo‘ldi.", "Shoshirish"),
            ],
        ),
    ]),
    sec("Murakkab gap tuzilmalari", [
        t(
            "Cleft sentences — It is / It was ... that",
            "Bir qismni ajratib ta’kidlash",
            "It is / It was + ajratilgan qism + that ...",
            "Gapdagi muhim qismni ajratib ko‘rsatadi: “It was Ali who "
            "called.” — aynan Ali. Fikrni ta’kidlashda kuchli vosita.",
            [
                ex("It was you who helped me.", "Menga aynan sen yordam berding.", "Ta’kid"),
                ex("It was in 2020 that we met.", "Biz aynan 2020 yilda tanishdik.", "Vaqt ta’kidi"),
                ex("It is practice that makes you fluent.", "Ravon qiladigan narsa — mashq.", "Asosiy fikr"),
            ],
        ),
        t(
            "What-cleft sentences — What I need is...",
            "“Menga keragi — ...” ta’kidi",
            "What + gap + is / was + ...",
            "Gapning muhim qismini 'What...' bilan boshlab ta’kidlaydi: "
            "“What I need is rest.” — “Menga keragi — dam.” Istak va "
            "fikrni kuchli ifodalaydi.",
            [
                ex("What I really want is peace.", "Menga chindan kerak bo‘lgani — tinchlik.", "Istak"),
                ex("What surprised me was his calm.", "Meni hayron qoldirgani — uning xotirjamligi.", "Ta’kid"),
                ex("What we need now is a plan.", "Hozir bizga keragi — reja.", "Zarurat"),
            ],
        ),
        t(
            "Inversion — Never have I...",
            "Inkor so‘z bilan teskari tartib",
            "Never / Rarely / Seldom + yordamchi + ega",
            "Kuchli ta’kid uchun inkor/cheklov so‘zi gap boshiga chiqadi "
            "va tartib teskari bo‘ladi: “Never have I seen such a thing.” "
            "Rasmiy va adabiy ohang beradi.",
            [
                ex("Never have I been so happy.", "Men hech qachon bunchalik baxtli bo‘lmaganman.", "Kuchli ta’kid"),
                ex("Rarely do we see such talent.", "Bunday iqtidorni kam ko‘ramiz.", "Kamdan-kam"),
                ex("Seldom had she felt so proud.", "U kamdan-kam bunchalik faxrlanardi.", "Adabiy"),
            ],
        ),
        t(
            "Inversion — Hardly / No sooner / Scarcely",
            "Ketma-ketlikni ta’kidlovchi inversiya",
            "Hardly ... when · No sooner ... than",
            "Bir ish tugashi bilan boshqasi bo‘lgani ta’kidlanadi: “No "
            "sooner had I arrived than it started.”, “Hardly had she left "
            "when he came.” Rasmiy va hikoya uslubida.",
            [
                ex("Hardly had I sat down when the phone rang.", "Endi o‘tirgandim, telefon jiringladi.", "Ketma-ketlik"),
                ex("No sooner had we left than it rained.", "Endi chiqqandik, yomg‘ir yog‘di.", "Darhol keyin"),
                ex("Scarcely had he spoken when they laughed.", "U endi gapirgandi, ular kulib yuborishdi.", "Adabiy"),
            ],
        ),
        t(
            "Fronting — emphasis by moving elements",
            "Muhim qismni oldinga chiqarish",
            "Down the street came ... · Such was his anger that ...",
            "Ta’kidlash uchun gapning bir qismi (joy, holat, to‘ldiruvchi) "
            "boshiga chiqariladi: “Into the room walked the director.” "
            "Adabiy va rasmiy uslubda ta’sirchanlik beradi.",
            [
                ex("Down the hill rolled the ball.", "Tepalikdan pastga to‘p dumalab ketdi.", "Adabiy"),
                ex("Such was the noise that we couldn’t sleep.", "Shovqin shunday ediki, uxlay olmadik.", "Natija"),
                ex("This book I really recommend.", "Bu kitobni chindan tavsiya qilaman.", "To‘ldiruvchi ta’kidi"),
            ],
        ),
        t(
            "Emphasis with do / does / did",
            "Fe’lni 'do' bilan ta’kidlash",
            "I do like it · He did call",
            "Gapni kuchaytirish uchun fe’l oldiga 'do/does/did' qo‘yiladi: "
            "“I do understand.” — “Men chindan tushunaman.” E’tiroz yoki "
            "ishontirishda ta’sirli.",
            [
                ex("I do appreciate your help.", "Yordamingizni chindan qadrlayman.", "Minnatdorchilik"),
                ex("He did warn you.", "U sizni ogohlantirgan edi-ku.", "Eslatib ta’kidlash"),
                ex("We do need to talk.", "Bizga gaplashish chindan kerak.", "Zarurlik"),
            ],
        ),
        t(
            "Ellipsis — omitting unnecessary words",
            "Keraksiz takrorni tushirish",
            "I can swim and she can (swim) too",
            "Takrorlanadigan so‘zlar tushiriladi, ma’no saqlanadi: “She "
            "likes tea and I do too.” Nutqni ixcham va tabiiy qiladi.",
            [
                ex("I haven’t finished, but she has.", "Men tugatmadim, lekin u tugatdi.", "Tushirish"),
                ex("Some left early, others (left) late.", "Ba’zilar erta ketdi, boshqalari kech.", "Tushirish"),
                ex("He can help if he wants to.", "Istasa, u yordam bera oladi.", "Infinitiv tushirish"),
            ],
        ),
        t(
            "Substitution — do so / one / ones / so / not",
            "So‘z o‘rniga qisqa almashtirish",
            "one / ones (ot) · do so (fe’l) · so / not (butun gap)",
            "Takror o‘rniga qisqa so‘z qo‘yiladi: 'one/ones' ot o‘rniga "
            "(the red one), 'do so' fe’l o‘rniga, 'so/not' butun fikr "
            "o‘rniga (I think so / I hope not). Ixchamlik beradi.",
            [
                ex("Do you want the big one or the small one?", "Kattasini xohlaysizmi, kichkinasini?", "Ot almashtirish"),
                ex("Is he coming? — I think so.", "U kelyaptimi? — Menimcha, ha.", "Gap almashtirish"),
                ex("She asked me to wait, so I did so.", "U kutishimni so‘radi, shunday qildim.", "Fe’l almashtirish"),
            ],
        ),
        t(
            "Reduced Relative Clauses",
            "Qisqartirilgan nisbiy gaplar",
            "the man standing there · the car parked outside",
            "Nisbiy gap 'who is / which was'siz qisqartiriladi: “the woman "
            "who is living next door” → “the woman living next door”. "
            "Tabiiy va ixcham ohang beradi.",
            [
                ex("The woman living next door is a nurse.", "Yonma-yon yashaydigan ayol — hamshira.", "Qisqartirish"),
                ex("The documents sent yesterday arrived.", "Kecha yuborilgan hujjatlar yetib keldi.", "-ed shakl"),
                ex("Anyone wanting tickets should queue.", "Chipta xohlovchilar navbatga tursin.", "-ing shakl"),
            ],
        ),
        t(
            "Participle Clauses — -ing / -ed",
            "Qisqartirilgan ergash gaplar",
            "Feeling tired, I ... · Built in 1900, it ...",
            "Ikki gapni qisqartirib birlashtiradi: “Because I felt tired, "
            "I slept” → “Feeling tired, I slept.” -ed shakl majhul ma’no "
            "beradi. Rasmiy va yozma uslubda ixcham.",
            [
                ex("Opening the door, she saw a letter.", "Eshikni ochib, u xat ko‘rdi.", "Bir vaqtdagi ish"),
                ex("Written in a hurry, the report had errors.", "Shoshib yozilgani uchun hisobotda xato bor edi.", "Sabab"),
                ex("Not knowing the way, we asked for help.", "Yo‘lni bilmaganimiz uchun yordam so‘radik.", "Vaziyat"),
            ],
        ),
        t(
            "Advanced Relative Clauses — prepositions and complex structures",
            "Predlogli va murakkab nisbiy gaplar",
            "the person to whom · some of which · in which",
            "Rasmiy uslubda predlog olmosh oldida keladi: “the man to whom "
            "I spoke”, “a point about which we disagreed”. Aniq va rasmiy "
            "ohang beradi.",
            [
                ex("The committee, to whom we wrote, replied.", "Biz yozgan qo‘mita javob berdi.", "Predlog oldida"),
                ex("He made claims, none of which were true.", "U da’volar qildi, hech biri rost emasdi.", "Miqdor"),
                ex("This is the method by which it works.", "Bu — uning ishlash usuli.", "Rasmiy"),
            ],
        ),
        t(
            "Whatever / Whoever / Whichever / However",
            "“Har qanday, kim bo‘lsa ham” so‘zlari",
            "whatever · whoever · whichever · however · whenever",
            "“Farqi yo‘q” ma’nosini beradi: “Whatever you decide, I "
            "support you.”, “Whoever calls, I’m busy.” Keng, umumlashgan "
            "ma’no uchun ishlatiladi.",
            [
                ex("Whatever happens, stay calm.", "Nima bo‘lsa ham, xotirjam bo‘l.", "Dalda"),
                ex("You can invite whoever you like.", "Kimni xohlasang, taklif qilaver.", "Erkinlik"),
                ex("However hard it is, don’t give up.", "Qanchalik qiyin bo‘lsa ham, taslim bo‘lma.", "Rag‘bat"),
            ],
        ),
        t(
            "Nominalisation — verbs and adjectives into nouns",
            "Fe’l va sifatni otga aylantirish",
            "decide → the decision · fail → the failure",
            "Fe’l yoki sifatni otga aylantirib, rasmiy va ixcham ifoda "
            "beradi: “They decided quickly” → “Their quick decision...” "
            "Ilmiy va akademik matnning asosiy belgisi.",
            [
                ex("The decision was difficult.", "Qaror qiyin edi.", "Rasmiy ifoda"),
                ex("His failure taught him a lot.", "Muvaffaqiyatsizligi unga ko‘p narsa o‘rgatdi.", "Umumlashtirish"),
                ex("The improvement in quality is clear.", "Sifatdagi yaxshilanish aniq.", "Akademik"),
            ],
        ),
    ]),
    sec("Murakkab zamon va fe’l tuzilmalari", [
        t(
            "Future Perfect vs Future Perfect Continuous",
            "Kelajakdagi natija yoki davomiylik",
            "will have done (natija) · will have been doing (davomiylik)",
            "Future Perfect kelajak paytigacha tugaydigan ishni (natija), "
            "Continuous esa o‘sha paytgacha qancha davom etganini "
            "(davomiylik) bildiradi. “I’ll have finished” ≠ “I’ll have "
            "been working for hours.”",
            [
                ex("By 6 I’ll have written the report.", "6 ga kelib hisobotni yozib bo‘laman.", "Natija"),
                ex("By 6 I’ll have been writing for five hours.", "6 ga kelib besh soatdan beri yozayotgan bo‘laman.", "Davomiylik"),
                ex("She’ll have graduated by next year.", "U kelasi yilga bitirgan bo‘ladi.", "Natija"),
            ],
        ),
        t(
            "Advanced aspect and tense combinations",
            "Murakkab aspekt va zamon birikmalari",
            "perfect + continuous aspektlarini birga ishlatish",
            "Murakkab matnda perfect va continuous aspektlar birga keladi "
            "va har biri aniq ma’no tashiydi. Zamon tanlovi vaqt, "
            "davomiylik va natijaga nozik ishora beradi.",
            [
                ex("I’ll have been living here for a decade by 2030.", "2030 ga o‘n yildan beri shu yerda yashayotgan bo‘laman.", "Davomiylik"),
                ex("She had been hoping to travel before the news.", "Xabardan oldin u sayohatni umid qilayotgandi.", "O‘tmish davomiyligi"),
                ex("They have been meaning to call for weeks.", "Haftalardan beri qo‘ng‘iroq qilmoqchi bo‘lishyapti.", "Niyat"),
            ],
        ),
        t(
            "Advanced passive structures",
            "Murakkab majhul tuzilmalari",
            "having been done · being done · to be done",
            "Majhul infinitiv va participlelarda ham ishlaydi: “having "
            "been informed, she left”, “the issue to be discussed”. "
            "Rasmiy va ixcham yozma uslub beradi.",
            [
                ex("Having been warned, they prepared.", "Ogohlantirilgach, ular tayyorlandi.", "Perfect participle"),
                ex("The matter needs to be resolved.", "Masala hal qilinishi kerak.", "Infinitiv majhul"),
                ex("The house, being renovated, is empty.", "Ta’mirlanayotgan uy bo‘sh turibdi.", "Continuous majhul"),
            ],
        ),
        t(
            "Passive reporting structures — It is believed / He is said to...",
            "Majhul xabar berish tuzilmalari",
            "It is believed that ... · He is said to + fe’l",
            "Manbasiz umumiy fikrni rasmiy yetkazadi: “It is believed that "
            "...”, “He is said to have left.” Yangilik va akademik tilda "
            "keng qo‘llanadi.",
            [
                ex("It is believed that prices will rise.", "Narxlar oshadi deb hisoblanadi.", "Umumiy fikr"),
                ex("He is said to have founded the company.", "Kompaniyani u asos solgan deyishadi.", "Xabar"),
                ex("The talks are reported to be positive.", "Muzokaralar ijobiy deb xabar qilinmoqda.", "Yangilik"),
            ],
        ),
        t(
            "Advanced causative — have / get something done",
            "Murakkab kauzativ tuzilmalar",
            "have / get sth done · have sb do · get sb to do",
            "Ishni boshqaga qildirishning turli shakllari: 'have "
            "something done' (xizmat), 'have someone do' / 'get someone to "
            "do' (kimnidir undash). Nozik ma’no farqlari bor.",
            [
                ex("I had the mechanic check the car.", "Ustaga mashinani tekshirtirdim.", "Have sb do"),
                ex("We got them to lower the price.", "Ularni narxni tushirishga ko‘ndirdik.", "Get sb to do"),
                ex("She’s having a new house built.", "U yangi uy qurdiryapti.", "Have sth done"),
            ],
        ),
        t(
            "Complex verb patterns",
            "Murakkab fe’l qoliplari",
            "verb + sb + -ing · verb + that + clause · verb + wh- + to",
            "Ilg‘or fe’llar turli qoliplarni oladi: “I caught him "
            "cheating”, “She admitted that she was wrong”, “I don’t know "
            "what to say.” Qolipni fe’l bilan birga yodlang.",
            [
                ex("I caught him copying my work.", "Uni ishimdan ko‘chirayotganini ushladim.", "verb+sb+-ing"),
                ex("She admitted making a mistake.", "U xato qilganini tan oldi.", "verb+-ing"),
                ex("I’m not sure what to do next.", "Keyin nima qilishni bilmayman.", "wh- + to"),
            ],
        ),
        t(
            "Advanced gerunds and infinitives",
            "Ilg‘or gerund va infinitiv qoliplari",
            "perfect gerund (having done) · passive infinitive (to be done)",
            "Ilg‘or shakllar: 'having done' (oldingi ish), 'to be done' "
            "(majhul), 'to have done' (o‘tmish). “He’s proud of having "
            "won.”, “She hopes to be chosen.”",
            [
                ex("He’s proud of having finished first.", "Birinchi tugatgani bilan faxrlanadi.", "Perfect gerund"),
                ex("She hopes to be promoted.", "U lavozimi ko‘tarilishini umid qiladi.", "Passive infinitive"),
                ex("I’m glad to have met you.", "Siz bilan tanishganimdan xursandman.", "Perfect infinitive"),
            ],
        ),
    ]),
    sec("Ma’no, aniqlik va uslub", [
        t(
            "Hedging — may, might, appears to, tends to...",
            "Ehtiyotkor, yumshoq til",
            "tend to · appear to · it seems that · somewhat",
            "Fikrni qat’iy emas, yumshoq aytish uchun: “Prices tend to "
            "rise.”, “It appears to be true.” Ilmiy va muloyim muloqotda "
            "muhim.",
            [
                ex("People tend to forget names.", "Odamlar ismlarni unutishga moyil.", "Umumlashma"),
                ex("It seems that he was right.", "U haq bo‘lganga o‘xshaydi.", "Ehtiyotkor xulosa"),
                ex("The results are somewhat surprising.", "Natijalar biroz kutilmagan.", "Yumshatish"),
            ],
        ),
        t(
            "Intensifiers and mitigators",
            "Kuchaytiruvchi va yumshatuvchi so‘zlar",
            "kuchaytirish: utterly, highly · yumshatish: rather, fairly, a little",
            "Kuchaytiruvchilar fikrni kuchli qiladi (utterly, highly), "
            "yumshatuvchilar esa yengillashtiradi (rather, fairly, kind "
            "of). Ohang va darajani boshqaradi.",
            [
                ex("The idea is utterly ridiculous.", "Bu fikr mutlaqo kulgili.", "Kuchaytirish"),
                ex("It’s rather expensive.", "U ancha qimmatroq.", "Yumshatish"),
                ex("She was highly critical of the plan.", "U rejani qattiq tanqid qildi.", "Kuchaytirish"),
            ],
        ),
        t(
            "Gradable vs non-gradable language",
            "Darajalanadigan va darajalanmaydigan til",
            "very + gradable · absolutely + non-gradable",
            "Gradable so‘zlar daraja oladi (very cold), non-gradable "
            "so‘zlar esa chegaraviy (freezing — absolutely freezing). "
            "To‘g‘ri juftlik tabiiy nutq beradi.",
            [
                ex("It was absolutely terrifying.", "Bu mutlaqo dahshatli edi.", "Non-gradable"),
                ex("The water is quite warm.", "Suv ancha iliq.", "Gradable"),
                ex("The film was totally brilliant.", "Film butunlay ajoyib edi.", "Non-gradable"),
            ],
        ),
        t(
            "Formal vs informal English",
            "Rasmiy va norasmiy uslub",
            "rasmiy: request, require · norasmiy: ask, need",
            "Rasmiy tilda to‘liq shakllar va “lug‘aviyroq” so‘zlar "
            "(require, assist), norasmiyda qisqartma va phrasal verblar "
            "(get, help out). Vaziyatga mos uslub tanlash muhim.",
            [
                ex("I would like to request assistance.", "Yordam so‘ramoqchi edim.", "Rasmiy"),
                ex("Can you give me a hand?", "Yordam bera olasanmi?", "Norasmiy"),
                ex("We regret to inform you...", "Afsuski, sizni xabardor qilamiz...", "Rasmiy xat"),
            ],
        ),
        t(
            "Academic English structures",
            "Akademik til tuzilmalari",
            "nominalisation · passive · hedging · it-cleft",
            "Akademik yozuvda nominalizatsiya, majhul nisbat, ehtiyotkor "
            "til va aniq bog‘lovchilar birga ishlaydi: “It could be argued "
            "that...”, “The data suggest that...” Obyektiv ohang beradi.",
            [
                ex("The findings indicate a clear trend.", "Natijalar aniq tendensiyani ko‘rsatadi.", "Obyektiv"),
                ex("It could be argued that the method is flawed.", "Usul kamchilikka ega deb da’vo qilish mumkin.", "Ehtiyotkor da’vo"),
                ex("Further research is required.", "Qo‘shimcha tadqiqot talab etiladi.", "Akademik majhul"),
            ],
        ),
        t(
            "Discourse markers",
            "Nutq bog‘lovchilari",
            "actually · anyway · on the other hand · as a result",
            "Nutqni tartiblaydi va fikrlar orasidagi munosabatni "
            "ko‘rsatadi: 'anyway' (xullas), 'on the other hand' (boshqa "
            "tomondan), 'as a result' (natijada). Ravonlik va mantiq "
            "beradi.",
            [
                ex("Anyway, let’s get back to the point.", "Xullas, asosiy mavzuga qaytaylik.", "Mavzuga qaytish"),
                ex("On the other hand, it’s cheaper.", "Boshqa tomondan, u arzonroq.", "Qarshi fikr"),
                ex("As a result, sales improved.", "Natijada savdo yaxshilandi.", "Natija"),
            ],
        ),
        t(
            "Linking words for argumentation",
            "Dalil keltirish bog‘lovchilari",
            "firstly · furthermore · consequently · in conclusion",
            "Dalilni tartibli bayon qiladi: 'firstly' (birinchidan), "
            "'furthermore' (bundan tashqari), 'consequently' (natijada), "
            "'in conclusion' (xulosa). Insho va nutqni ishonarli qiladi.",
            [
                ex("Firstly, it saves time.", "Birinchidan, u vaqtni tejaydi.", "Dalil"),
                ex("Furthermore, it reduces cost.", "Bundan tashqari, xarajatni kamaytiradi.", "Qo‘shimcha dalil"),
                ex("In conclusion, the plan is effective.", "Xulosa qilib aytganda, reja samarali.", "Yakun"),
            ],
        ),
        t(
            "Concession and contrast — although, notwithstanding, whereas",
            "Yon berish va zidlik (rasmiy)",
            "although · notwithstanding · whereas · albeit",
            "Rasmiy zidlik va yon berish bog‘lovchilari: 'notwithstanding' "
            "(qaramay), 'albeit' (garchi), 'whereas' (esa). Rasmiy va "
            "yozma matnga nozik ohang beradi.",
            [
                ex("Notwithstanding the risks, they proceeded.", "Xavf-xatarga qaramay, ular davom etishdi.", "Rasmiy yon berish"),
                ex("The plan, albeit costly, succeeded.", "Reja, qimmat bo‘lsa-da, muvaffaqiyatli bo‘ldi.", "Garchi"),
                ex("Profits rose, whereas costs fell.", "Foyda oshdi, xarajat esa tushdi.", "Zidlik"),
            ],
        ),
        t(
            "Cause, effect and result structures",
            "Sabab, oqibat va natija tuzilmalari",
            "due to · owing to · thereby · as a consequence",
            "Sabab va natijani rasmiy bog‘laydi: 'due to / owing to' "
            "(sababli), 'thereby' (shu orqali), 'as a consequence' "
            "(oqibatida). Tahliliy va rasmiy matnda keng.",
            [
                ex("The delay was due to bad weather.", "Kechikish yomon ob-havo sababli edi.", "Sabab"),
                ex("Costs rose, thereby reducing profit.", "Xarajat oshdi, bu orqali foyda kamaydi.", "Natija"),
                ex("As a consequence, the project stopped.", "Oqibatda loyiha to‘xtadi.", "Oqibat"),
            ],
        ),
        t(
            "The more... the more...",
            "Qanchalik ... shunchalik ...",
            "The more ..., the more ... · The sooner, the better",
            "Ikki narsaning birga o‘zgarishini bog‘laydi: “The more you "
            "practise, the better you get.” Har ikki qism ham 'the + "
            "qiyosiy daraja' bilan boshlanadi.",
            [
                ex("The more I learn, the less I know.", "Qancha ko‘p o‘rgansam, shuncha kam bilaman.", "Mulohaza"),
                ex("The sooner we start, the better.", "Qancha erta boshlasak, shuncha yaxshi.", "Tavsiya"),
                ex("The harder you work, the more you earn.", "Qancha mehnat qilsang, shuncha ko‘p topasan.", "Qoida"),
            ],
        ),
        t(
            "Advanced collocations",
            "Ilg‘or so‘z birikmalari",
            "make a decision · take responsibility · heavy rain",
            "Ingliz tilida ba’zi so‘zlar birga keladi: 'make a decision' "
            "(do a decision emas), 'heavy rain', 'strong coffee'. "
            "Birikmalarni tayyor holda yodlash tabiiy nutq beradi.",
            [
                ex("We need to make a decision.", "Qaror qabul qilishimiz kerak.", "Birikma"),
                ex("She takes responsibility for the team.", "U jamoa uchun javobgarlikni oladi.", "Birikma"),
                ex("There was heavy rain last night.", "Kecha kuchli yomg‘ir yog‘di.", "Birikma"),
            ],
        ),
        t(
            "Dependent prepositions",
            "Bog‘liq predloglar",
            "depend on · consist of · responsible for · aware of",
            "Ko‘p fe’l, sifat va otlar aniq predlog talab qiladi: depend "
            "on, consist of, responsible for, aware of. Noto‘g‘ri predlog "
            "g‘aliz eshitiladi — juftligi bilan yodlang.",
            [
                ex("Success depends on hard work.", "Muvaffaqiyat mehnatga bog‘liq.", "Fe’l + on"),
                ex("The team consists of five people.", "Jamoa besh kishidan iborat.", "consist of"),
                ex("I wasn’t aware of the rule.", "Qoidadan xabarim yo‘q edi.", "aware of"),
            ],
        ),
        t(
            "Advanced phrasal verbs",
            "Ilg‘or iboraviy fe’llar",
            "put up with · come up with · look down on · get around to",
            "Uch qismli va ko‘chma ma’noli iboraviy fe’llar: 'put up with' "
            "(chidamoq), 'come up with' (o‘ylab topmoq), 'look down on' "
            "(mensimaslik). Tabiiy, idiomatik nutq beradi.",
            [
                ex("I can’t put up with the noise.", "Shovqinga chiday olmayman.", "Chidash"),
                ex("She came up with a great idea.", "U ajoyib fikr o‘ylab topdi.", "Topish"),
                ex("Don’t look down on others.", "Boshqalarni mensimaslik qilma.", "Munosabat"),
            ],
        ),
        t(
            "Register and tone",
            "Uslub va ohangni boshqarish",
            "formal · neutral · informal · diplomatic",
            "Vaziyatga qarab til tanlanadi: rasmiy, neytral yoki norasmiy. "
            "Diplomatik ohang tanqidni yumshatadi (I’m afraid that... / "
            "Perhaps we could...). To‘g‘ri uslub ta’sirni oshiradi.",
            [
                ex("I’m afraid that won’t be possible.", "Afsuski, bu iloji bo‘lmaydi.", "Diplomatik rad"),
                ex("Perhaps we could consider another option.", "Balki boshqa variantni ko‘rib chiqarmiz.", "Yumshoq taklif"),
                ex("With respect, I disagree.", "Hurmat bilan aytaman, roziman emas.", "Muloyim e’tiroz"),
            ],
        ),
        t(
            "Cohesion and coherence in complex writing",
            "Matn bog‘lanishi va izchilligi",
            "referencing · linking · paragraphing",
            "Yaxshi matnda fikrlar olmoshlar, bog‘lovchilar va mantiqiy "
            "tartib orqali bog‘lanadi (this, such, as mentioned above). "
            "Kohezija — so‘z bog‘lanishi, kogerentlik — umumiy mantiq.",
            [
                ex("This approach, however, has limits.", "Bu yondashuvning, biroq, chegaralari bor.", "Bog‘lash"),
                ex("As mentioned earlier, costs matter.", "Avval aytilganidek, xarajat muhim.", "Ichki havola"),
                ex("Such problems require careful planning.", "Bunday muammolar puxta rejani talab qiladi.", "Referens"),
            ],
        ),
    ]),
]


LEVELS = [
    (1, "Beginner", "A1 — oddiy gaplar, savollar va kundalik hayot.", BEGINNER),
    (2, "Elementary", "A2 — o‘tmish, kelajak, taqqoslash va modal fe’llar.", ELEMENTARY),
    (3, "Pre-Intermediate", "A2/B1 — perfect zamonlar, shartlar va bog‘lovchilar.", PRE_INTERMEDIATE),
    (4, "Intermediate", "B1 — majhul nisbat, ko‘chirma gap va murakkab zamonlar.", INTERMEDIATE),
    (5, "Upper-Intermediate", "B2 — aralash shartlar, nozik ma’no va formal til.", UPPER_INTERMEDIATE),
    (6, "Advanced", "C1/C2 — ta’kid, inversiya, akademik va tabiiy uslub.", ADVANCED),
]


class Command(BaseCommand):
    help = "Grammatika darajalari, bo‘limlari va mavzularini yaratadi."

    def handle(self, *args, **options):
        for number, name, description, sections in LEVELS:
            level, _ = GrammarLevel.objects.update_or_create(
                number=number,
                defaults={
                    "name": name,
                    "description": description,
                    "is_active": True,
                },
            )

            topic_number = 0

            for section_number, section in enumerate(sections, start=1):
                for item in section["topics"]:
                    topic_number += 1
                    GrammarTopic.objects.update_or_create(
                        level=level,
                        number=topic_number,
                        defaults={
                            "section_number": section_number,
                            "section_title": section["title"],
                            "title": item["title"],
                            "summary": item["summary"],
                            "pattern": item["pattern"],
                            "explanation": item["explanation"],
                            "examples": item["examples"],
                            "is_active": True,
                        },
                    )

            # Oldingi (endi ro'yxatda yo'q) mavzular yashiriladi
            GrammarTopic.objects.filter(
                level=level, number__gt=topic_number
            ).update(is_active=False)

            self.stdout.write(
                f"{name}: {topic_number} ta mavzu tayyor."
            )

        self.stdout.write(
            self.style.SUCCESS("Grammatika bo‘limi yaratildi.")
        )
