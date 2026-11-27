from django.core.management.base import BaseCommand

from grammar.models import GrammarLevel, GrammarTopic


def topic(number, title, summary, pattern, explanation, examples):
    return {
        "number": number,
        "title": title,
        "summary": summary,
        "pattern": pattern,
        "explanation": explanation,
        "examples": examples,
    }


def ex(en, uz, situation):
    return {"en": en, "uz": uz, "situation": situation}


BEGINNER = [
    topic(
        1, "To be — am / is / are",
        "“Men ... man”, “U ... dir” degan gaplar",
        "I am · you/we/they are · he/she/it is",
        "Ingliz tilida “bo‘lmoq” fe’li uch xil: I bilan 'am', "
        "he/she/it bilan 'is', you/we/they bilan 'are'. Bu fe’l "
        "ismni, kasbni, holatni, joyni aytganda ishlatiladi. "
        "O‘zbekchada ko‘pincha tushib qoladi (“Men talabaman”), "
        "inglizchada esa doim bor bo‘ladi: “I am a student.”",
        [
            ex("I am a student.", "Men talabaman.", "O‘zini tanishtirish"),
            ex("She is my sister.", "U mening singlim.", "Oilani tanishtirish"),
            ex("We are at home.", "Biz uydamiz.", "Qayerdaligini aytish"),
            ex("They are tired.", "Ular charchagan.", "Holatni aytish"),
        ],
    ),
    topic(
        2, "Subject pronouns — I, you, he, she, it, we, they",
        "Ism o‘rniga keladigan olmoshlar",
        "I · you · he · she · it · we · they",
        "Olmoshlar ismni takrorlamaslik uchun ishlatiladi. Erkak "
        "— he, ayol — she, narsa yoki hayvon — it, bir nechta "
        "odam yoki narsa — they. “Aziz is my friend. He is kind.”",
        [
            ex("My father works. He is a doctor.", "Otam ishlaydi. U shifokor.", "Odam haqida gapirish"),
            ex("This is my phone. It is new.", "Bu mening telefonim. U yangi.", "Narsa haqida gapirish"),
            ex("Anvar and I study. We are classmates.", "Anvar bilan men o‘qiymiz. Biz sinfdoshmiz.", "O‘zi va boshqalar haqida"),
        ],
    ),
    topic(
        3, "Articles — a / an",
        "Bitta sanaladigan narsadan oldin",
        "a + undosh tovush · an + unli tovush (a, e, i, o, u)",
        "Bitta, noaniq narsa haqida gapirsak, oldiga 'a' qo‘yamiz: "
        "a car. Agar so‘z unli tovush bilan boshlansa 'an': an "
        "apple, an hour. Bu — do‘konda, kafeda juda ko‘p kerak "
        "bo‘ladi: “I want a coffee.”",
        [
            ex("I would like a tea, please.", "Menga bitta choy bering.", "Kafeda buyurtma"),
            ex("She has an umbrella.", "Uning soyaboni bor.", "Yomg‘irli kun"),
            ex("He is an engineer.", "U muhandis.", "Kasbni aytish"),
        ],
    ),
    topic(
        4, "Plural nouns — ko‘plik (-s / -es)",
        "Bir nechta narsa: -s yoki -es",
        "book → books · box → boxes · baby → babies",
        "Bir nechta narsa bo‘lsa, so‘z oxiriga -s qo‘shiladi: two "
        "books. Agar so‘z -s, -x, -ch, -sh bilan tugasa, -es: "
        "boxes, watches. Ba’zilari o‘zgaradi: man → men, child → "
        "children. Bozorda, do‘konda doim kerak bo‘ladi.",
        [
            ex("I need three apples.", "Menga uchta olma kerak.", "Bozorda xarid"),
            ex("There are two buses.", "Ikkita avtobus bor.", "Bekatda"),
            ex("My children are at school.", "Bolalarim maktabda.", "Oila haqida"),
        ],
    ),
    topic(
        5, "This / That / These / Those",
        "Bu / ana u / bular / anavilar",
        "this (yaqin, bitta) · that (uzoq, bitta) · these · those",
        "Yaqindagi bitta narsa — this, uzoqdagi bitta narsa — "
        "that. Ko‘plik bo‘lsa: yaqin — these, uzoq — those. "
        "Do‘konda narsa ko‘rsatganda juda qulay: “How much is "
        "this?” — “Bu qancha turadi?”",
        [
            ex("This is my bag.", "Bu mening sumkam.", "Yaqindagi narsa"),
            ex("That is her car.", "Ana u uning mashinasi.", "Uzoqdagi narsa"),
            ex("How much are these shoes?", "Bu tuflilar qancha turadi?", "Do‘konda"),
        ],
    ),
    topic(
        6, "Possessive adjectives — my, your, his, her...",
        "Kimnikiligini bildiradi",
        "my · your · his · her · its · our · their",
        "Narsa kimnikiligini aytish uchun: mening — my, sening — "
        "your, uning (erkak) — his, uning (ayol) — her, bizning — "
        "our, ularning — their. “This is my house.”",
        [
            ex("My name is Dilnoza.", "Mening ismim Dilnoza.", "Tanishish"),
            ex("What is your phone number?", "Telefon raqamingiz nechchi?", "Raqam so‘rash"),
            ex("Her bag is on the table.", "Uning sumkasi stol ustida.", "Narsa joyini aytish"),
        ],
    ),
    topic(
        7, "Have got / Has got — ega bo‘lmoq",
        "“Menda ... bor” degan gaplar",
        "I/you/we/they have got · he/she/it has got",
        "Biror narsaga ega ekanligimizni aytish uchun 'have got', "
        "he/she/it bilan 'has got' ishlatiladi. “I have got a "
        "brother.” — “Mening akam bor.” Oila, narsalar haqida "
        "gapirganda ko‘p kerak bo‘ladi.",
        [
            ex("I have got two brothers.", "Mening ikkita akam bor.", "Oila haqida"),
            ex("She has got a new laptop.", "Uning yangi noutbuki bor.", "Narsalar haqida"),
            ex("We have got a big family.", "Bizning katta oilamiz bor.", "Oilani tasvirlash"),
        ],
    ),
    topic(
        8, "Present Simple — hozirgi oddiy zamon (tasdiq)",
        "Har kuni, odatda qiladigan ishlar",
        "I/you/we/they work · he/she/it works (-s qo‘shiladi)",
        "Doimo, odatda, har kuni qiladigan ishlar uchun. I/you/we/"
        "they bilan fe’l o‘zgarmaydi, lekin he/she/it bilan fe’lga "
        "-s qo‘shiladi: “She works.” Kundalik hayot haqida "
        "gapirishning asosiy zamoni.",
        [
            ex("I drink tea every morning.", "Men har kuni ertalab choy ichaman.", "Kundalik odat"),
            ex("He works in a bank.", "U bankda ishlaydi.", "Kasb haqida"),
            ex("We live in Tashkent.", "Biz Toshkentda yashaymiz.", "Qayerda yashashini aytish"),
        ],
    ),
    topic(
        9, "Present Simple — inkor va savol (do / does)",
        "“...masman” va “...aysizmi?”",
        "don't / doesn't (inkor) · Do...? / Does...? (savol)",
        "Inkor uchun 'do not (don't)', he/she/it bilan 'does not "
        "(doesn't)' ishlatiladi va fe’l o‘zgarmaydi: “She doesn't "
        "like coffee.” Savolda gap boshida Do/Does keladi: “Do "
        "you speak English?”",
        [
            ex("I don't eat meat.", "Men go‘sht yemayman.", "Kafeda o‘zini tushuntirish"),
            ex("She doesn't like coffee.", "U kofeni yoqtirmaydi.", "Did’siz inkor"),
            ex("Do you speak English?", "Siz inglizcha gapirasizmi?", "Savol berish"),
        ],
    ),
    topic(
        10, "Adverbs of frequency — qanchalik tez-tez",
        "always, usually, sometimes, never",
        "always · usually · often · sometimes · never (fe’ldan oldin)",
        "Biror ishni qanchalik tez-tez qilishimizni bildiradi: "
        "always (doim), usually (odatda), sometimes (ba’zan), "
        "never (hech qachon). Ular odatda fe’ldan oldin keladi: "
        "“I usually wake up at seven.”",
        [
            ex("I always brush my teeth.", "Men doim tishimni tozalayman.", "Kundalik odat"),
            ex("She sometimes goes to the gym.", "U ba’zan sport zaliga boradi.", "Dam olish"),
            ex("He never drinks cola.", "U hech qachon kola ichmaydi.", "Odatni aytish"),
        ],
    ),
    topic(
        11, "There is / There are — ... bor",
        "Biror joyda narsa borligini aytish",
        "There is + bitta · There are + ko‘plik",
        "Biror joyda nima borligini aytish uchun: bitta narsa "
        "bo‘lsa 'There is', bir nechta bo‘lsa 'There are'. Uyni, "
        "xonani tasvirlashda juda kerak: “There is a sofa in the "
        "room.”",
        [
            ex("There is a bank near my house.", "Uyim yonida bank bor.", "Joyni tasvirlash"),
            ex("There are five people in my family.", "Oilamizda besh kishi bor.", "Oila haqida"),
            ex("Is there a pharmacy here?", "Bu yerda dorixona bormi?", "Yo‘l so‘rash"),
        ],
    ),
    topic(
        12, "Prepositions of place — joy predloglari",
        "in, on, under, next to, between",
        "in (ichida) · on (ustida) · under (ostida) · next to · between",
        "Narsa qayerda joylashganini aytadi: in (ichida), on "
        "(ustida), under (tagida), next to (yonida), between "
        "(orasida). “The keys are on the table.” Uyni "
        "tasvirlaganda yoki narsa izlaganda kerak.",
        [
            ex("The cat is under the chair.", "Mushuk stul tagida.", "Narsa izlash"),
            ex("The shop is next to the school.", "Do‘kon maktab yonida.", "Yo‘l ko‘rsatish"),
            ex("My phone is in my bag.", "Telefonim sumkamning ichida.", "Narsa joyini aytish"),
        ],
    ),
    topic(
        13, "Can / Can't — qila olmoq",
        "Qobiliyat va muloyim so‘rov",
        "I can swim · I can't drive · Can you help me?",
        "Biror ishni qila olishimizni 'can', qila olmasligimizni "
        "'can't' bildiradi. Fe’l o‘zgarmaydi: “She can cook.” "
        "Can bilan muloyim so‘rov ham qilinadi: “Can you help "
        "me?” — “Menga yordam bera olasizmi?”",
        [
            ex("I can speak two languages.", "Men ikki tilda gapira olaman.", "Qobiliyat haqida"),
            ex("He can't swim.", "U suzolmaydi.", "Nimani qila olmasligini aytish"),
            ex("Can you repeat that, please?", "Iltimos, qaytara olasizmi?", "Muloyim so‘rov"),
        ],
    ),
    topic(
        14, "Present Continuous — hozir davom etayotgan ish",
        "“Hozir ... yapman” degan gaplar",
        "am / is / are + fe’l-ing (I am working)",
        "Aynan hozir, shu daqiqada davom etayotgan ish uchun: "
        "am/is/are + fe’l-ing. “I am reading now.” — “Men hozir "
        "o‘qiyapman.” Present Simple (odat) bilan aralashtirmang: "
        "bu faqat shu payt.",
        [
            ex("I am cooking dinner now.", "Men hozir kechki ovqat tayyorlayapman.", "Hozirgi ish"),
            ex("She is talking on the phone.", "U telefonda gaplashyapti.", "Shu paytdagi ish"),
            ex("They are playing football.", "Ular futbol o‘ynashyapti.", "Hozir nima qilayotganini aytish"),
        ],
    ),
    topic(
        15, "Past Simple of be — was / were",
        "“... edi” degan o‘tgan zamon gaplari",
        "I/he/she/it was · you/we/they were",
        "“Bo‘lmoq” fe’lining o‘tgan zamoni: I/he/she/it bilan "
        "'was', you/we/they bilan 'were'. “I was tired "
        "yesterday.” — “Men kecha charchagan edim.” Kechagi "
        "kunni gapirishning birinchi qadami.",
        [
            ex("I was at home yesterday.", "Men kecha uyda edim.", "Kecha qayerda bo‘lganini aytish"),
            ex("The weather was nice.", "Ob-havo yaxshi edi.", "O‘tgan kunni tasvirlash"),
            ex("They were happy.", "Ular xursand edi.", "Holatni aytish"),
        ],
    ),
    topic(
        16, "Question words — so‘roq so‘zlari",
        "what, where, who, when, why, how",
        "What · Where · Who · When · Why · How",
        "Savol berishda ishlatiladi: what (nima), where (qayerda), "
        "who (kim), when (qachon), why (nega), how (qanday). "
        "“Where do you live?” Tanishganda, yo‘l so‘raganda doim "
        "kerak.",
        [
            ex("Where are you from?", "Siz qayerdansiz?", "Tanishish"),
            ex("What is your job?", "Kasbingiz nima?", "Suhbat"),
            ex("How much is this?", "Bu qancha turadi?", "Do‘konda"),
        ],
    ),
    topic(
        17, "Like / love / hate + -ing",
        "Nimani yoqtirishni aytish",
        "I like + -ing · I love + noun · I hate + -ing",
        "Nimani yaxshi ko‘rishni aytish uchun like (yoqtirmoq), "
        "love (juda yaxshi ko‘rmoq), hate (yomon ko‘rmoq) "
        "ishlatiladi. Keyin ko‘pincha fe’l-ing keladi: “I like "
        "reading.” Sabab uchun 'because' qo‘shing.",
        [
            ex("I like watching films.", "Men film ko‘rishni yoqtiraman.", "Dam olish haqida"),
            ex("She loves cooking.", "U ovqat pishirishni juda yaxshi ko‘radi.", "Qiziqish haqida"),
            ex("I don't like waiting.", "Men kutishni yoqtirmayman.", "Fikr bildirish"),
        ],
    ),
    topic(
        18, "Imperatives — buyruq gaplar",
        "Ko‘rsatma va iltimoslar",
        "Open the door. · Don't worry. · Please sit down.",
        "Biror narsa qilishni aytganda fe’l gap boshida keladi: "
        "“Open the window.” Inkor: “Don't be late.” Muloyim "
        "qilish uchun 'please' qo‘shiladi. Yo‘l ko‘rsatish va "
        "ko‘rsatma berishda kerak.",
        [
            ex("Turn left at the corner.", "Burchakdan chapga buriling.", "Yo‘l ko‘rsatish"),
            ex("Please close the door.", "Iltimos, eshikni yoping.", "Muloyim iltimos"),
            ex("Don't worry.", "Xavotir olmang.", "Tinchlantirish"),
        ],
    ),
    topic(
        19, "Object pronouns — me, you, him, her, it, us, them",
        "Fe’ldan keyin keladigan olmoshlar",
        "me · you · him · her · it · us · them",
        "Ish kimga/nimaga qaratilganini aytadi va fe’l yoki predlogdan "
        "keyin keladi: meni — me, uni (erkak) — him, uni (ayol) — her, "
        "bizni — us, ularni — them. “I love her.”, “Call me later.” "
        "Egalik olmoshlari (my, her) bilan adashtirmang.",
        [
            ex("Can you help me?", "Menga yordam bera olasizmi?", "Yordam so‘rash"),
            ex("I will call you tonight.", "Bugun kechqurun sizga qo‘ng‘iroq qilaman.", "Kelishuv"),
            ex("I don't know them.", "Men ularni tanimayman.", "Odamlar haqida"),
        ],
    ),
    topic(
        20, "Possessive ’s — egalik qo‘shimchasi",
        "Kimnikiligini ’s bilan aytish",
        "Aziz’s car · my sister’s phone · the boys’ room",
        "Odam yoki jonzotning narsasini aytishda otga ’s qo‘shiladi: "
        "“Aziz’s car” — Azizning mashinasi. Ko‘plik -s bilan tugasa, "
        "faqat apostrof: “my parents’ house”. Oila va narsalar haqida "
        "gapirishda juda ko‘p kerak.",
        [
            ex("This is my mother’s bag.", "Bu onamning sumkasi.", "Narsa egasini aytish"),
            ex("Dilnoza’s brother is a doctor.", "Dilnozaning akasi shifokor.", "Oila haqida"),
            ex("Where is the teacher’s book?", "O‘qituvchining kitobi qayerda?", "Savol"),
        ],
    ),
    topic(
        21, "Prepositions of time — in / on / at",
        "Vaqt predloglari: in, on, at",
        "at (soat) · on (kun/sana) · in (oy/yil/qism)",
        "Vaqtni aytishda: aniq soatga 'at' (at 7 o‘clock), kun va "
        "sanaga 'on' (on Monday), oy, yil va kun qismiga 'in' (in "
        "May, in 2025, in the morning). “I start work at nine on "
        "Monday.” Uchrashuv belgilaganda kerak.",
        [
            ex("The lesson starts at 8 a.m.", "Dars ertalab 8 da boshlanadi.", "Jadval"),
            ex("I was born on 5th March.", "Men 5-martda tug‘ilganman.", "Tug‘ilgan kun"),
            ex("We meet in the evening.", "Biz kechqurun uchrashamiz.", "Reja"),
        ],
    ),
    topic(
        22, "How much / How many — narx va miqdor",
        "Qancha? Nechta? degan savollar",
        "How much + sanalmaydigan · How many + sanaladigan",
        "'How many' sanaladigan narsa uchun (How many apples?), 'How "
        "much' sanalmaydigan narsa yoki narx uchun (How much water?, "
        "How much is it?). Bozorda, do‘konda eng kerakli savol: “How "
        "much is this?” — “Bu qancha turadi?”",
        [
            ex("How much is this shirt?", "Bu ko‘ylak qancha turadi?", "Do‘konda"),
            ex("How many brothers do you have?", "Nechta akangiz bor?", "Tanishish"),
            ex("How much sugar do you want?", "Qancha shakar xohlaysiz?", "Mehmonda"),
        ],
    ),
    topic(
        23, "Countable / uncountable — a / some / any",
        "Sanaladigan va sanalmaydigan narsalar",
        "a cup · some water · any bread",
        "Ba’zi narsalar sanaladi (an apple, three eggs), ba’zilari "
        "sanalmaydi (water, rice, money). Sanalmaydiganlar oldiga 'a' "
        "qo‘yilmaydi; o‘rniga 'some' (tasdiq) yoki 'any' (savol/inkor) "
        "ishlatiladi: “some milk”, “any sugar?”. Oziq-ovqat haqida "
        "gapirganda muhim.",
        [
            ex("I need some bread and three eggs.", "Menga biroz non va uchta tuxum kerak.", "Xarid ro‘yxati"),
            ex("Is there any milk?", "Sut bormi?", "Oshxonada"),
            ex("We don't have any rice.", "Bizda guruch yo‘q.", "Yo‘qligini aytish"),
        ],
    ),
    topic(
        24, "Would like — muloyim xohish",
        "“...xohlardim” — muloyim buyurtma",
        "I would like (I’d like) + ot / to + fe’l",
        "'want'dan ko‘ra muloyimroq shakl: “I would like a coffee.” — "
        "“Menga kofe bering.” 'to' bilan ham: “I’d like to book a "
        "table.” Kafeda, do‘konda, mehmonxonada eng xushmuomala "
        "ibora.",
        [
            ex("I’d like a cup of tea, please.", "Menga bir piyola choy bering.", "Kafeda buyurtma"),
            ex("Would you like some water?", "Suv xohlaysizmi?", "Mehmonga taklif"),
            ex("I’d like to speak to the manager.", "Menejer bilan gaplashmoqchiman.", "Muloyim so‘rov"),
        ],
    ),
    topic(
        25, "Let’s / Why don’t we — taklif qilish",
        "Birgalikda biror ish taklif qilish",
        "Let’s + fe’l · Why don’t we + fe’l · Shall we...?",
        "Birgalikda nimadir qilishni taklif qilganda: “Let’s go!” — "
        "“Keling, ketaylik!”, “Why don’t we eat out?” — “Tashqarida "
        "ovqatlansakchi?”, “Shall we start?”. Do‘stlar bilan reja "
        "tuzishda juda tabiiy.",
        [
            ex("Let’s have lunch together.", "Keling, birga tushlik qilaylik.", "Taklif"),
            ex("Why don’t we watch a film?", "Film ko‘rsakchi?", "Dam olish rejasi"),
            ex("Shall we go now?", "Hozir ketaylikmi?", "Maslahatlashish"),
        ],
    ),
    topic(
        26, "and / but / or / because — bog‘lovchilar",
        "Gaplarni bog‘laydigan so‘zlar",
        "and (va) · but (lekin) · or (yoki) · because (chunki)",
        "Qisqa gaplarni bog‘lab, nutqni ravon qiladi: 'and' qo‘shadi, "
        "'but' zidlaydi, 'or' tanlov beradi, 'because' sabab aytadi. "
        "“I’m tired because I worked a lot.” Ikki fikrni bitta gapga "
        "birlashtirishda birinchi qadam.",
        [
            ex("I like tea but I don't like coffee.", "Men choyni yoqtiraman, lekin kofeni yoqtirmayman.", "Did bildirish"),
            ex("Do you want tea or coffee?", "Choy yoki kofe xohlaysizmi?", "Tanlov taklif qilish"),
            ex("I’m happy because it’s Friday.", "Xursandman, chunki juma kuni.", "Sabab aytish"),
        ],
    ),
]


ELEMENTARY = [
    topic(
        1, "Past Simple — regular verbs (-ed)",
        "O‘tgan zamon: fe’lga -ed",
        "work → worked · play → played · study → studied",
        "O‘tgan zamonda tugallangan ishlar uchun to‘g‘ri fe’llarga "
        "-ed qo‘shiladi: “I worked yesterday.” Kechagi kuningizni, "
        "dam olishingizni aytishda asosiy zamon.",
        [
            ex("I watched a film last night.", "Men kecha kechqurun film ko‘rdim.", "Kechagi ish"),
            ex("We visited our grandmother.", "Biz buvimiznikiga bordik.", "Dam olish kuni"),
            ex("She studied all day.", "U kun bo‘yi o‘qidi.", "Kechagi faoliyat"),
        ],
    ),
    topic(
        2, "Past Simple — irregular verbs",
        "Qoidasiz fe’llarning o‘tgan shakli",
        "go → went · eat → ate · see → saw · have → had",
        "Ba’zi fe’llar -ed olmaydi, butunlay o‘zgaradi: go → went, "
        "eat → ate, buy → bought. Ularni yodlab olish kerak. “I "
        "went to the bazaar.” Eng ko‘p ishlatiladiganlarini "
        "mashq qiling.",
        [
            ex("I went to work by bus.", "Men ishga avtobusda bordim.", "Kechagi yo‘l"),
            ex("We ate plov at lunch.", "Tushlikda osh yedik.", "Ovqat haqida"),
            ex("He bought a new shirt.", "U yangi ko‘ylak sotib oldi.", "Xarid haqida"),
        ],
    ),
    topic(
        3, "Past Simple — did / didn't",
        "O‘tgan zamon savol va inkori",
        "Did you...? · I didn't go (fe’l asliga qaytadi)",
        "O‘tgan zamon savolida 'Did' gap boshida keladi va fe’l "
        "asl holiga qaytadi: “Did you sleep well?” Inkor 'didn't': "
        "“I didn't see him.” Diqqat: did/didn't bilan fe’l -ed "
        "olmaydi.",
        [
            ex("Did you have breakfast?", "Nonushta qildingizmi?", "Suhbat"),
            ex("I didn't go out yesterday.", "Men kecha tashqariga chiqmadim.", "Kechagi kun"),
            ex("Where did you go?", "Qayerga bordingiz?", "Savol berish"),
        ],
    ),
    topic(
        4, "Comparative adjectives — qiyoslash",
        "“...roq” — ikki narsani solishtirish",
        "cheap → cheaper · big → bigger · expensive → more expensive",
        "Ikki narsani solishtirganda qisqa sifatlarga -er qo‘shiladi "
        "va 'than' keladi: “This is cheaper than that.” Uzun "
        "sifatlarga 'more': “more expensive”. Xarid qilganda, "
        "tanlaganda kerak.",
        [
            ex("The metro is faster than the bus.", "Metro avtobusdan tezroq.", "Transport tanlash"),
            ex("This phone is more expensive.", "Bu telefon qimmatroq.", "Do‘konda"),
            ex("Today is colder than yesterday.", "Bugun kechagidan sovuqroq.", "Ob-havo"),
        ],
    ),
    topic(
        5, "Superlative adjectives — eng ...",
        "“Eng ...” — uch yoki undan ko‘p",
        "the cheapest · the biggest · the most beautiful",
        "Bir nechta narsadan birini ajratsak 'the' + -est: “the "
        "cheapest”. Uzun sifatlarga 'the most': “the most "
        "beautiful”. “This is the best cafe in the city.”",
        [
            ex("This is the cheapest option.", "Bu eng arzon variant.", "Xarid qilish"),
            ex("He is the tallest in our group.", "U guruhimizda eng novcha.", "Odamlarni solishtirish"),
            ex("It is the best restaurant here.", "Bu yerdagi eng yaxshi restoran.", "Tavsiya berish"),
        ],
    ),
    topic(
        6, "Be going to — rejalashtirilgan kelajak",
        "“...moqchiman” degan gaplar",
        "am / is / are + going to + fe’l",
        "Oldindan rejalashtirilgan ish uchun 'be going to': “I am "
        "going to visit my friend.” Rejalaringizni, dam olish "
        "mo‘ljalingizni aytishda ishlatiladi.",
        [
            ex("I am going to study tonight.", "Men bugun kechqurun o‘qimoqchiman.", "Reja haqida"),
            ex("We are going to travel in summer.", "Biz yozda sayohat qilmoqchimiz.", "Kelajak rejasi"),
            ex("She is going to buy a car.", "U mashina sotib olmoqchi.", "Niyat haqida"),
        ],
    ),
    topic(
        7, "Will — kelajak va qaror",
        "Shu zahoti qilingan qaror, va’da",
        "will + fe’l (I will help you)",
        "Gapirayotganda qaror qilsak yoki va’da bersak 'will': “I "
        "will help you.” Kelajak haqida taxmin qilganda ham: “It "
        "will rain tomorrow.”",
        [
            ex("I will call you later.", "Keyinroq qo‘ng‘iroq qilaman.", "Va’da berish"),
            ex("Don't worry, I will help.", "Xavotir olmang, yordam beraman.", "Taklif qilish"),
            ex("Maybe it will be cold.", "Balki sovuq bo‘lar.", "Taxmin"),
        ],
    ),
    topic(
        8, "Some / any / much / many",
        "Miqdorni aytish",
        "some (tasdiq) · any (inkor/savol) · much (sanalmaydigan) · many (sanaladigan)",
        "'some' tasdiqda, 'any' inkor va savolda: “I have some "
        "money.”, “I don't have any money.” 'many' sanaladigan "
        "(many books), 'much' sanalmaydigan (much water) bilan. "
        "Bozorda, kafeda kerak.",
        [
            ex("I need some water.", "Menga biroz suv kerak.", "Buyurtma"),
            ex("Do you have any questions?", "Savollaringiz bormi?", "Suhbat"),
            ex("How many brothers do you have?", "Nechta akangiz bor?", "Oila haqida"),
        ],
    ),
    topic(
        9, "Present Perfect — have / has + 3-shakl",
        "Tajriba va yaqinda bo‘lgan ish",
        "have / has + past participle (I have seen)",
        "Hayotiy tajriba yoki natijasi hozir muhim bo‘lgan ish "
        "uchun: “I have been to Samarkand.” — “Men Samarqandda "
        "bo‘lganman.” Aniq vaqt aytilmaydi. 'ever', 'never', "
        "'already', 'yet' bilan ko‘p keladi.",
        [
            ex("I have finished my homework.", "Uy vazifamni tugatdim.", "Natija haqida"),
            ex("Have you ever been abroad?", "Hech chet elda bo‘lganmisiz?", "Tajriba so‘rash"),
            ex("She has never tried sushi.", "U hech qachon sushi yemagan.", "Tajriba haqida"),
        ],
    ),
    topic(
        10, "Adverbs of manner — qanday qilib",
        "Ishni qanday bajarishni aytadi (-ly)",
        "slow → slowly · careful → carefully · good → well",
        "Ish qanday bajarilganini aytadi, odatda sifatga -ly "
        "qo‘shiladi: “She speaks slowly.” Istisno: good → well. "
        "Fe’ldan keyin keladi: “Drive carefully!”",
        [
            ex("Please speak slowly.", "Iltimos, sekin gapiring.", "Iltimos"),
            ex("He drives carefully.", "U ehtiyotkorlik bilan haydaydi.", "Odatni tasvirlash"),
            ex("She sings well.", "U yaxshi kuylaydi.", "Maqtash"),
        ],
    ),
    topic(
        11, "Possessive pronouns — mine, yours, his, hers",
        "Otni takrorlamay “meniki” deyish",
        "mine · yours · his · hers · ours · theirs",
        "Egalik sifatidan (my, your) farqi — bulardan keyin ot kelmaydi: "
        "“This book is mine.” — “Bu kitob meniki.” Narsa kimnikiligini "
        "qisqa aytishda: “Whose is this? — It’s hers.”",
        [
            ex("This pen is mine.", "Bu ruchka meniki.", "Narsa egasini aytish"),
            ex("Is this bag yours?", "Bu sumka sizniki mi?", "Savol"),
            ex("Ours is the blue car.", "Bizniki — ko‘k mashina.", "Ko‘rsatish"),
        ],
    ),
    topic(
        12, "should / shouldn’t — maslahat berish",
        "“...ganing kerak / kerak emas”",
        "should / shouldn’t + fe’l (asl shakl)",
        "Maslahat yoki tavsiya berishda 'should' (kerak), inkor "
        "'shouldn’t' (kerak emas) ishlatiladi. Fe’l o‘zgarmaydi: “You "
        "should rest.”, “You shouldn’t eat so late.” Do‘stga maslahat "
        "berishda juda qulay.",
        [
            ex("You should drink more water.", "Ko‘proq suv ichishing kerak.", "Sog‘liq maslahati"),
            ex("You shouldn’t work so much.", "Bunchalik ko‘p ishlamasliging kerak.", "Ogohlantirish"),
            ex("Should I call her?", "Unga qo‘ng‘iroq qilaymi?", "Maslahat so‘rash"),
        ],
    ),
    topic(
        13, "have to / don’t have to — majburiyat",
        "Shart va shart emas",
        "have to / has to (shart) · don’t have to (shart emas)",
        "'have to' — tashqi majburiyat, shart (I have to work). Inkor "
        "'don’t have to' — shart emas, lekin xohlasang qilsang bo‘ladi "
        "(You don’t have to come). 'mustn’t' bilan adashtirmang — u "
        "taqiq.",
        [
            ex("I have to wake up early tomorrow.", "Ertaga erta turishim shart.", "Majburiyat"),
            ex("She has to study for the exam.", "U imtihonga tayyorlanishi kerak.", "Zarurat"),
            ex("You don’t have to pay now.", "Hozir to‘lashingiz shart emas.", "Erkinlik berish"),
        ],
    ),
    topic(
        14, "Infinitive of purpose — maqsad uchun 'to'",
        "Nima uchun qilganini aytish",
        "... to + fe’l (I went out to buy bread)",
        "Biror ishni nima maqsadda qilganini aytish uchun 'to + fe’l': "
        "“I came here to learn English.” — “Men bu yerga ingliz tili "
        "o‘rganish uchun keldim.” “Why?” savoliga javob berishning "
        "tabiiy yo‘li.",
        [
            ex("I went to the shop to buy milk.", "Sut olish uchun do‘konga bordim.", "Sabab"),
            ex("She called to say thank you.", "U rahmat aytish uchun qo‘ng‘iroq qildi.", "Maqsad"),
            ex("We stopped to rest.", "Dam olish uchun to‘xtadik.", "Sayohat"),
        ],
    ),
    topic(
        15, "will for predictions — taxmin va bashorat",
        "Kelajak haqida fikr va taxmin",
        "will / won’t + fe’l (I think it will...)",
        "Kelajak haqidagi fikr, taxmin yoki bashorat uchun 'will': “I "
        "think she will like it.”, “It won’t be easy.” Ko‘pincha 'I "
        "think', 'maybe', 'probably' bilan keladi.",
        [
            ex("I think it will rain tomorrow.", "Menimcha, ertaga yomg‘ir yog‘adi.", "Ob-havo taxmini"),
            ex("You will pass the exam, don't worry.", "Imtihondan o‘tasiz, xavotir olmang.", "Dalda berish"),
            ex("Maybe he won’t come.", "Balki u kelmas.", "Ehtimol"),
        ],
    ),
    topic(
        16, "could — o‘tmishdagi qobiliyat",
        "Ilgari qila olardim",
        "could / couldn’t + fe’l (o‘tmish) · muloyim so‘rov",
        "O‘tmishda biror ishni qila olishni 'could', qila olmaslikni "
        "'couldn’t' bildiradi: “I could swim when I was five.” Bugungi "
        "muloyim so‘rovda ham: “Could you help me?” — “Can”dan "
        "xushmuomalaroq.",
        [
            ex("I could read when I was four.", "To‘rt yoshimda o‘qiy olardim.", "Bolalik"),
            ex("She couldn’t come yesterday.", "U kecha kelolmadi.", "Sabab"),
            ex("Could you open the window?", "Deraza ocha olasizmi?", "Muloyim so‘rov"),
        ],
    ),
    topic(
        17, "Prepositions of movement — harakat predloglari",
        "Qayerga, qaysi yo‘nalishda",
        "to · into · out of · across · through · along",
        "Harakat yo‘nalishini aytadi: to (tomon), into (ichiga), out of "
        "(ichidan), across (kesib o‘tib), through (orasidan). “I walked "
        "into the room.” Yo‘l ko‘rsatish va harakatni tasvirlashda "
        "kerak.",
        [
            ex("He walked into the office.", "U ofisga kirib keldi.", "Harakat"),
            ex("We drove across the bridge.", "Ko‘prikdan o‘tib ketdik.", "Yo‘l"),
            ex("She came out of the shop.", "U do‘kondan chiqdi.", "Yo‘nalish"),
        ],
    ),
    topic(
        18, "Verb + to / verb + -ing (asosiy)",
        "Fe’ldan keyin 'to' yoki -ing",
        "want/need + to · enjoy/like + -ing",
        "Ba’zi fe’llardan keyin 'to + fe’l': want to, need to, decide "
        "to. Ba’zilaridan keyin -ing: enjoy, like, finish. “I want to "
        "go.” ammo “I enjoy reading.” Eng ko‘p ishlatiladiganlarni "
        "yodlab borish kerak.",
        [
            ex("I want to learn Spanish.", "Men ispanchani o‘rganmoqchiman.", "Reja"),
            ex("She enjoys cooking.", "U ovqat pishirishni yoqtiradi.", "Qiziqish"),
            ex("We need to leave now.", "Hozir ketishimiz kerak.", "Zarurat"),
        ],
    ),
    topic(
        19, "too / enough — ortiqcha va yetarli",
        "Haddan ortiq yoki yetarli emas",
        "too + sifat · (not) + sifat + enough",
        "'too' — haddan ortiq, salbiy ma’noda (too hot — juda issiq, "
        "noqulay). 'enough' — yetarli, sifatdan keyin keladi (big "
        "enough). Inkor: “not warm enough”. Fikr va shikoyatni "
        "aytishda kerak.",
        [
            ex("This tea is too hot.", "Bu choy juda issiq.", "Shikoyat"),
            ex("I’m not tall enough.", "Men yetarlicha novcha emasman.", "Kamchilik"),
            ex("Is the room big enough?", "Xona yetarlicha kattami?", "Savol"),
        ],
    ),
    topic(
        20, "Phrasal verbs — asosiy iboraviy fe’llar",
        "Fe’l + kichik so‘z: yangi ma’no",
        "get up · turn on · look for · give up",
        "Fe’lga kichik so‘z (up, on, off, for) qo‘shilib yangi ma’no "
        "beradi: 'get up' (turmoq), 'turn on' (yoqmoq), 'look for' "
        "(izlamoq). Ma’nosini butun ibora sifatida yodlang. Kundalik "
        "nutqda juda ko‘p uchraydi.",
        [
            ex("I get up at seven.", "Men soat yettida turaman.", "Kundalik tartib"),
            ex("Can you turn on the light?", "Chiroqni yoqa olasizmi?", "Iltimos"),
            ex("I’m looking for my keys.", "Kalitimni qidiryapman.", "Narsa izlash"),
        ],
    ),
]


PRE_INTERMEDIATE = [
    topic(
        1, "Present Perfect vs Past Simple",
        "Aniq vaqt bo‘lsa Past Simple, bo‘lmasa Present Perfect",
        "I have seen it · I saw it yesterday",
        "Aniq o‘tgan vaqt aytilsa (yesterday, in 2020) Past Simple: "
        "“I saw him yesterday.” Vaqt aytilmasa yoki natijasi hozir "
        "muhim bo‘lsa Present Perfect: “I have seen that film.”",
        [
            ex("I have been to Dubai.", "Men Dubayda bo‘lganman.", "Tajriba haqida"),
            ex("I went to Dubai last year.", "O‘tgan yili Dubayga bordim.", "Aniq vaqt bilan"),
            ex("She has lost her keys.", "U kalitini yo‘qotib qo‘ydi.", "Hozirgi natija"),
        ],
    ),
    topic(
        2, "Present Perfect Continuous",
        "Qancha vaqtdan beri davom etayotgan ish",
        "have / has been + fe’l-ing",
        "Biror ish o‘tmishda boshlanib hozir ham davom etayotganini "
        "yoki yaqqol natijasini bildiradi: “I have been working all "
        "day.” Ko‘pincha 'for' va 'since' bilan keladi.",
        [
            ex("I have been studying English for two years.", "Men ikki yildan beri ingliz tili o‘rganyapman.", "Davomiylik"),
            ex("She has been waiting since morning.", "U ertalabdan beri kutyapti.", "Qachondan beri"),
            ex("Why are you tired? I have been running.", "Nega charchagansan? Yugurgandim.", "Sababni tushuntirish"),
        ],
    ),
    topic(
        3, "Used to — o‘tmishdagi odat",
        "Ilgari qilardim, endi yo‘q",
        "used to + fe’l (I used to live there)",
        "Ilgari odat bo‘lgan, lekin hozir yo‘q ishlar uchun 'used "
        "to': “I used to smoke.” — “Ilgari chekardim.” Bolalik, "
        "o‘tmish haqida gapirganda juda qulay.",
        [
            ex("I used to play football every day.", "Ilgari har kuni futbol o‘ynardim.", "Bolalik haqida"),
            ex("She used to live in a village.", "U ilgari qishloqda yashardi.", "O‘tmish haqida"),
            ex("We didn't use to have a car.", "Bizda ilgari mashina yo‘q edi.", "Inkor"),
        ],
    ),
    topic(
        4, "First Conditional — real shart",
        "Agar ... bo‘lsa, ... bo‘ladi (kelajak)",
        "If + present simple, will + fe’l",
        "Kelajakda yuz berishi mumkin bo‘lgan real shart uchun: “If "
        "it rains, I will stay home.” Shart qismi present, natija "
        "qismi 'will'. Reja va ogohlantirishda kerak.",
        [
            ex("If you study, you will pass the exam.", "Agar o‘qisang, imtihondan o‘tasan.", "Maslahat"),
            ex("If it rains, we will stay home.", "Yomg‘ir yog‘sa, uyda qolamiz.", "Reja"),
            ex("I will call you if I am late.", "Kechiksam, qo‘ng‘iroq qilaman.", "Va’da"),
        ],
    ),
    topic(
        5, "Second Conditional — xayoliy shart",
        "Agar ... bo‘lganimda (haqiqiy emas)",
        "If + past simple, would + fe’l",
        "Hozirgi haqiqatga zid yoki ehtimoli kam xayoliy holat: “If "
        "I were rich, I would travel.” — “Boy bo‘lganimda, sayohat "
        "qilardim.” Orzu, taxmin, maslahat berishda ishlatiladi.",
        [
            ex("If I had time, I would help you.", "Vaqtim bo‘lganda, yordam berardim.", "Xayoliy holat"),
            ex("If I were you, I would rest.", "Sening o‘rningda bo‘lsam, dam olardim.", "Maslahat"),
            ex("What would you do if you won?", "Yutib olsang, nima qilarding?", "Savol"),
        ],
    ),
    topic(
        6, "Should / must / have to — majburiyat",
        "Maslahat va majburiyat darajalari",
        "should (maslahat) · must / have to (majburiyat)",
        "'should' — maslahat (kerak): “You should rest.” 'must' va "
        "'have to' — kuchli majburiyat (shart): “I have to work.” "
        "Inkor 'mustn't' — taqiq, 'don't have to' — shart emas.",
        [
            ex("You should see a doctor.", "Shifokorga ko‘rinishing kerak.", "Maslahat"),
            ex("I have to wake up early.", "Erta turishim shart.", "Majburiyat"),
            ex("You mustn't be late.", "Kechikmaslik kerak.", "Taqiq"),
        ],
    ),
    topic(
        7, "will / going to / present continuous — kelajak",
        "Qaysi kelajak qachon ishlatiladi",
        "will (qaror/taxmin) · going to (reja) · present continuous (kelishilgan)",
        "'will' — gapirayotganda qilingan qaror yoki taxmin; 'going "
        "to' — oldindan o‘ylangan reja; present continuous — aniq "
        "kelishilgan ish: “I am meeting him at five.”",
        [
            ex("I think it will be sunny.", "Menimcha, quyoshli bo‘ladi.", "Taxmin"),
            ex("I am going to start a course.", "Kurs boshlamoqchiman.", "Reja"),
            ex("I am seeing the dentist tomorrow.", "Ertaga tish shifokoriga boraman.", "Kelishilgan uchrashuv"),
        ],
    ),
    topic(
        8, "Quantifiers — a few / a little / too / enough",
        "Miqdor darajalarini aytish",
        "a few (sanaladigan) · a little (sanalmaydigan) · too much · enough",
        "'a few' sanaladigan (a few friends), 'a little' "
        "sanalmaydigan (a little money). 'too' — haddan ziyod (too "
        "expensive), 'enough' — yetarli (enough time).",
        [
            ex("I have a little free time.", "Bir oz bo‘sh vaqtim bor.", "Vaqt haqida"),
            ex("This is too expensive.", "Bu juda qimmat.", "Do‘konda"),
            ex("We don't have enough chairs.", "Yetarli stul yo‘q.", "Kamchilik"),
        ],
    ),
    topic(
        9, "Relative clauses — who / which / that",
        "Qaysi odam yoki narsa ekanini aniqlaydi",
        "who (odam) · which (narsa) · that (ikkalasi)",
        "Gap ichida odam yoki narsani tasvirlaydi: who (odam), "
        "which (narsa), that (ikkalasiga ham). “The man who lives "
        "here is a doctor.” Narsani aniqroq aytishda kerak.",
        [
            ex("This is the book that I like.", "Bu men yoqtiradigan kitob.", "Narsa haqida"),
            ex("She is the woman who helped me.", "U menga yordam bergan ayol.", "Odam haqida"),
            ex("I bought a phone which has a good camera.", "Yaxshi kamerali telefon oldim.", "Xarid"),
        ],
    ),
    topic(
        10, "Past Continuous — o‘tmishda davom etgan ish",
        "Bir ish davom etayotganda boshqa ish bo‘ldi",
        "was / were + fe’l-ing (while / when)",
        "O‘tmishda bir vaqtda davom etayotgan ish uchun: “I was "
        "cooking when he called.” — “U qo‘ng‘iroq qilganda ovqat "
        "pishirayotgandim.” Uzoq ish — was/were -ing, qisqasi — "
        "past simple.",
        [
            ex("I was sleeping when you called.", "Qo‘ng‘iroq qilganingda uxlayotgandim.", "Voqea"),
            ex("They were watching TV all evening.", "Ular kechqurun bo‘yi televizor ko‘rishdi.", "Davomiy ish"),
            ex("While I was walking, it started to rain.", "Men yurib ketayotganimda yomg‘ir boshlandi.", "Ikki ish"),
        ],
    ),
    topic(
        11, "Present Perfect — already / yet / just",
        "Allaqachon / hali / endigina",
        "already (tasdiq) · yet (savol/inkor, oxirida) · just (endigina)",
        "Present Perfect bilan: 'already' — allaqachon bo‘ldi (I have "
        "already eaten), 'yet' — hali (savol va inkorda, gap oxirida: "
        "Have you finished yet?), 'just' — endigina (I have just "
        "arrived). Natija va vaqtni aniqlashda kerak.",
        [
            ex("I have already done it.", "Men buni allaqachon qildim.", "Natija"),
            ex("Have you eaten yet?", "Ovqatlandingmi hali?", "Savol"),
            ex("She has just left.", "U endigina ketdi.", "Yaqin o‘tmish"),
        ],
    ),
    topic(
        12, "Zero conditional — umumiy haqiqat",
        "Doimo to‘g‘ri bo‘ladigan shart",
        "If + present simple, present simple",
        "Har doim to‘g‘ri bo‘ladigan fakt yoki qoida uchun: “If you "
        "heat water, it boils.” — “Suvni qizdirsang, qaynaydi.” Ikkala "
        "qism ham present simple. 'if' o‘rniga ko‘pincha 'when' "
        "ishlatiladi.",
        [
            ex("If you don’t water plants, they die.", "O‘simliklarni sug‘ormasang, qurib qoladi.", "Umumiy haqiqat"),
            ex("When it rains, the roads get wet.", "Yomg‘ir yog‘sa, yo‘llar ho‘l bo‘ladi.", "Tabiat qoidasi"),
            ex("If you press this, it turns on.", "Buni bossang, yonadi.", "Ko‘rsatma"),
        ],
    ),
    topic(
        13, "might / may / could — ehtimollik",
        "Balki shunday bo‘lar",
        "might / may / could + fe’l (asl shakl)",
        "Kelajak yoki hozir haqida ehtimolni aytadi: “It might rain.”, "
        "“She may be at home.”, “He could be right.” Hammasi “balki” "
        "ma’nosida, ishonch 100% emas. Fe’l o‘zgarmaydi.",
        [
            ex("I might go to the party.", "Balki bazmga boraman.", "Noaniq reja"),
            ex("She may not know about it.", "U bu haqda bilmasligi mumkin.", "Ehtimol"),
            ex("It could be true.", "Bu rost bo‘lishi mumkin.", "Taxmin"),
        ],
    ),
    topic(
        14, "as ... as — tenglik qiyosi",
        "Ikki narsa bir xil darajada",
        "as + sifat + as · not as ... as",
        "Ikki narsa teng ekanini aytadi: “She is as tall as me.” — "
        "“U men bilan bir bo‘yda.” Inkor 'not as ... as' — bir xil "
        "emas, kamroq: “It’s not as cold as yesterday.” Solishtirishda "
        "qulay.",
        [
            ex("He is as strong as his brother.", "U akasidek kuchli.", "Solishtirish"),
            ex("This film isn’t as good as the first one.", "Bu film birinchisichalik yaxshi emas.", "Baho berish"),
            ex("Come as soon as possible.", "Imkon qadar tezroq kel.", "Iltimos"),
        ],
    ),
    topic(
        15, "Subject & object questions — kim? kimni?",
        "Who savoli: ega va to‘ldiruvchi",
        "Who called you? (ega) · Who did you call? (to‘ldiruvchi)",
        "Savol so‘z (who/what) ega bo‘lsa, 'do/did' ishlatilmaydi: "
        "“Who broke it?” Agar u to‘ldiruvchi bo‘lsa, odatdagidek "
        "'do/did' keladi: “Who did you see?” Bu farqni bilish savolni "
        "to‘g‘ri tuzishga yordam beradi.",
        [
            ex("Who wants tea?", "Kim choy xohlaydi?", "Ega savoli"),
            ex("What happened?", "Nima bo‘ldi?", "Voqea"),
            ex("Who did you meet?", "Kim bilan uchrashding?", "To‘ldiruvchi savoli"),
        ],
    ),
    topic(
        16, "make / let / allow — majbur va ruxsat",
        "Qildirish va ruxsat berish",
        "make sb do · let sb do · allow sb to do",
        "'make' — majbur qilmoq (made me wait — kutishga majbur "
        "qildi), 'let' — ruxsat bermoq (let me go — ketishimga ruxsat "
        "berdi). Diqqat: make/let dan keyin 'to' yo‘q, 'allow' dan "
        "keyin esa 'to' bor (allowed me to stay).",
        [
            ex("My parents let me travel alone.", "Ota-onam yolg‘iz sayohat qilishimga ruxsat berishdi.", "Ruxsat"),
            ex("The teacher made us repeat it.", "O‘qituvchi takrorlashga majbur qildi.", "Majburlash"),
            ex("They don’t allow smoking here.", "Bu yerda chekishga ruxsat berishmaydi.", "Qoida"),
        ],
    ),
    topic(
        17, "Reflexive pronouns — myself, yourself",
        "O‘zim, o‘zing: ish o‘ziga qaytadi",
        "myself · yourself · himself · herself · ourselves · themselves",
        "Ega va to‘ldiruvchi bir xil odam bo‘lsa ishlatiladi: “I hurt "
        "myself.” — “O‘zimni jarohatladim.” 'by myself' — yolg‘iz "
        "o‘zim. Ta’kid uchun ham: “I did it myself.”",
        [
            ex("I taught myself to cook.", "O‘zim ovqat pishirishni o‘rgandim.", "Mustaqillik"),
            ex("She lives by herself.", "U yolg‘iz yashaydi.", "Holat"),
            ex("Help yourself to some food.", "Marhamat, ovqatdan oling.", "Mehmondo‘stlik"),
        ],
    ),
    topic(
        18, "both / either / neither — ikkitadan",
        "Ikki narsa haqida tanlov",
        "both (ikkalasi) · either (biri) · neither (hech biri)",
        "'both' — ikkalasi ham (Both are good), 'either' — ikkisidan "
        "biri (either day is fine), 'neither' — ikkalasi ham emas "
        "(neither of them came). Tanlov va rad etishda ishlatiladi.",
        [
            ex("Both of them are my friends.", "Ikkalasi ham mening do‘stlarim.", "Ikkisi haqida"),
            ex("You can take either one.", "Istalganini olishing mumkin.", "Tanlov berish"),
            ex("Neither answer is correct.", "Ikkala javob ham noto‘g‘ri.", "Rad etish"),
        ],
    ),
]


INTERMEDIATE = [
    topic(
        1, "Present Perfect — for / since",
        "Qancha vaqtdan beri davom etayotganini aytish",
        "for + davomiylik · since + boshlanish nuqtasi",
        "'for' — qancha muddat (for three years), 'since' — qachondan "
        "beri (since 2020). “I have lived here for five years.” "
        "Hozir ham davom etayotgan holat haqida.",
        [
            ex("I have known her for ten years.", "Men uni o‘n yildan beri bilaman.", "Tanishlik"),
            ex("He has worked here since 2019.", "U 2019 yildan beri shu yerda ishlaydi.", "Ish tajribasi"),
            ex("We have been friends since childhood.", "Biz bolalikdan beri do‘stmiz.", "Do‘stlik"),
        ],
    ),
    topic(
        2, "Past Perfect — had + 3-shakl",
        "O‘tmishdan oldingi o‘tmish",
        "had + past participle (I had finished)",
        "O‘tmishdagi bir ishdan oldin bo‘lgan boshqa ish uchun: "
        "“When I arrived, the train had already left.” — “Men "
        "yetganimda poyezd allaqachon ketgan edi.”",
        [
            ex("She had left before I called.", "Men qo‘ng‘iroq qilishimdan oldin u ketgan edi.", "Ketma-ketlik"),
            ex("I had never seen snow before that.", "Bungacha hech qachon qor ko‘rmagandim.", "Tajriba"),
            ex("They had eaten when we arrived.", "Biz kelganimizda ular ovqatlangan edi.", "Voqea tartibi"),
        ],
    ),
    topic(
        3, "Reported speech — gapni yetkazish",
        "Birov aytgan gapni qayta aytish",
        "say / tell + zamon bir qadam orqaga",
        "Birovning gapini yetkazganda zamon bir qadam orqaga suriladi: "
        "“I am tired” → “He said he was tired.” Ish, suhbatni "
        "boshqalarga aytishda kerak.",
        [
            ex("He said he was busy.", "U band ekanini aytdi.", "Gapni yetkazish"),
            ex("She told me she would come.", "U kelishini aytdi.", "Va’dani yetkazish"),
            ex("They said they had finished.", "Ular tugatganini aytishdi.", "Natijani aytish"),
        ],
    ),
    topic(
        4, "Passive voice — majhul nisbat",
        "Kim qilgani emas, ish o‘zi muhim",
        "be + past participle (is made / was built)",
        "Ishni kim bajargani noma’lum yoki muhim bo‘lmaganda: “English "
        "is spoken here.” — “Bu yerda inglizcha gapiriladi.” Fe’l "
        "'be' + 3-shaklda bo‘ladi.",
        [
            ex("This house was built in 1990.", "Bu uy 1990 yilda qurilgan.", "Tarix"),
            ex("Coffee is grown in Brazil.", "Kofe Braziliyada yetishtiriladi.", "Umumiy fakt"),
            ex("My car was stolen yesterday.", "Mashinam kecha o‘g‘irlandi.", "Voqea"),
        ],
    ),
    topic(
        5, "Third Conditional — o‘tmishdagi afsus",
        "Agar ... qilganimda edi (bo‘lmagan ish)",
        "If + had + 3-shakl, would have + 3-shakl",
        "O‘tmishda bo‘lmagan ish haqida afsus yoki taxmin: “If I had "
        "studied, I would have passed.” — “O‘qiganimda, o‘tgan "
        "bo‘lardim.” Endi o‘zgartirib bo‘lmaydigan holat.",
        [
            ex("If I had known, I would have helped.", "Bilganimda, yordam bergan bo‘lardim.", "Afsus"),
            ex("She would have come if you had invited her.", "Taklif qilganingda, u kelgan bo‘lardi.", "Taxmin"),
            ex("If we had left earlier, we wouldn't have missed it.", "Ertaroq chiqqanimizda, kechikmasdik.", "O‘tmish tahlili"),
        ],
    ),
    topic(
        6, "Modals of deduction — taxmin",
        "Ishonch darajasiga ko‘ra taxmin",
        "must be (ishonch) · might be (ehtimol) · can't be (imkonsiz)",
        "Taxminni ishonch darajasiga qarab aytadi: 'must be' — "
        "deyarli aniq (U uyda bo‘lsa kerak), 'might/could be' — "
        "ehtimol, 'can't be' — bo‘lishi mumkin emas.",
        [
            ex("He must be tired after work.", "Ishdan keyin u charchagan bo‘lsa kerak.", "Ishonchli taxmin"),
            ex("She might be at home.", "U uyda bo‘lishi mumkin.", "Ehtimol"),
            ex("That can't be true.", "Bu rost bo‘lishi mumkin emas.", "Rad etish"),
        ],
    ),
    topic(
        7, "Question tags — ...shundaymi?",
        "Gap oxiridagi kichik savol",
        "You are tired, aren't you? · He works, doesn't he?",
        "Gap oxiriga qo‘shiladigan kichik savol, tasdiq so‘rash "
        "uchun: “It's cold, isn't it?” Tasdiq gapdan keyin inkor "
        "tag, inkordan keyin tasdiq tag keladi.",
        [
            ex("You are from Tashkent, aren't you?", "Siz Toshkentdansiz, shundaymi?", "Tasdiq so‘rash"),
            ex("She doesn't eat meat, does she?", "U go‘sht yemaydi, shundaymi?", "Aniqlashtirish"),
            ex("It's a nice day, isn't it?", "Kun yaxshi, shundaymi?", "Suhbat boshlash"),
        ],
    ),
    topic(
        8, "so / such / too / enough — daraja",
        "Natija va darajani kuchaytirish",
        "so + sifat · such + ot · too + sifat · sifat + enough",
        "'so' sifat bilan (so hot), 'such' ot bilan (such a nice "
        "day). 'too' — haddan ortiq (too late), 'enough' — yetarli "
        "(old enough). Fikrni kuchaytirishda kerak.",
        [
            ex("It was so cold that I stayed home.", "Shunchalik sovuq ediki, uyda qoldim.", "Natija"),
            ex("It's such a good idea.", "Bu shunday ajoyib fikr.", "Maqtash"),
            ex("I am old enough to drive.", "Men haydashga yetarli yoshdaman.", "Imkoniyat"),
        ],
    ),
    topic(
        9, "Wish — afsus va orzu",
        "Koshki ... bo‘lsa / bo‘lganda",
        "I wish + past (hozir) · I wish + had (o‘tmish)",
        "Hozirgi holatga afsus: “I wish I had more time.” — “Koshki "
        "ko‘proq vaqtim bo‘lsa.” O‘tmishga afsus: “I wish I had "
        "studied.” — “Koshki o‘qiganimda.”",
        [
            ex("I wish I could speak French.", "Koshki fransuzcha gapira olsam.", "Orzu"),
            ex("I wish it wasn't raining.", "Koshki yomg‘ir yog‘masa.", "Hozirgi afsus"),
            ex("I wish I had saved money.", "Koshki pul yiqqan bo‘lsam.", "O‘tmish afsusi"),
        ],
    ),
    topic(
        10, "Gerunds & infinitives — -ing yoki to",
        "Fe’ldan keyin qaysi shakl keladi",
        "enjoy / like + -ing · want / decide + to + fe’l",
        "Ba’zi fe’llardan keyin -ing: enjoy, finish, avoid (I "
        "enjoy reading). Ba’zilaridan keyin 'to': want, decide, "
        "hope (I want to go). Ularni yodlab borish kerak.",
        [
            ex("I enjoy cooking.", "Men ovqat pishirishni yoqtiraman.", "Qiziqish"),
            ex("She decided to move abroad.", "U chet elga ko‘chishga qaror qildi.", "Qaror"),
            ex("I am thinking of starting a business.", "Biznes boshlashni o‘ylayapman.", "Reja"),
        ],
    ),
    topic(
        11, "Non-defining relative clauses — qo‘shimcha ma’lumot",
        "Vergul bilan ajratilgan izoh",
        ", who ... , · , which ... , (vergul bilan)",
        "Gapga qo‘shimcha, zarur bo‘lmagan ma’lumot qo‘shadi va vergul "
        "bilan ajratiladi: “My boss, who is very kind, helped me.” Bu "
        "qismni olib tashlasa ham gap ma’nosi buzilmaydi. 'that' bu "
        "yerda ishlatilmaydi.",
        [
            ex("My brother, who lives in Dubai, is a pilot.", "Dubayda yashaydigan akam uchuvchi.", "Qo‘shimcha izoh"),
            ex("Samarkand, which is very old, is beautiful.", "Juda qadimiy bo‘lgan Samarqand go‘zal.", "Joy haqida"),
            ex("The meeting, which lasted two hours, was useful.", "Ikki soat davom etgan majlis foydali bo‘ldi.", "Hodisa"),
        ],
    ),
    topic(
        12, "Passive — turli zamonlarda",
        "Majhul nisbat: hamma zamon",
        "is done · was done · will be done · has been done",
        "Majhul nisbat har zamonda 'be' ning shu zamondagi shakli + "
        "3-shakl bilan tuziladi: present (is made), past (was made), "
        "future (will be made), present perfect (has been made). "
        "Rasmiy va yangilik tilida ko‘p uchraydi.",
        [
            ex("The report will be sent tomorrow.", "Hisobot ertaga yuboriladi.", "Ish jarayoni"),
            ex("The bridge has been repaired.", "Ko‘prik ta’mirlandi.", "Natija"),
            ex("The letters are delivered every morning.", "Xatlar har kuni ertalab yetkaziladi.", "Jarayon"),
        ],
    ),
    topic(
        13, "Reported questions — savolni yetkazish",
        "Birov so‘ragan savolni qayta aytish",
        "asked + if/whether · asked + savol so‘zi + odatiy tartib",
        "Savolni yetkazganda tartib odatiy gapga aylanadi (do/did "
        "tushadi) va zamon bir qadam orqaga suriladi: “Where do you "
        "live?” → “She asked where I lived.” Ha/yo‘q savoli uchun "
        "'if/whether' ishlatiladi.",
        [
            ex("He asked where I worked.", "U qayerda ishlashimni so‘radi.", "Savolni yetkazish"),
            ex("She asked if I was free.", "U bo‘shligimni so‘radi.", "Ha/yo‘q savoli"),
            ex("They asked when the train would leave.", "Ular poyezd qachon jo‘nashini so‘rashdi.", "Ma’lumot so‘rash"),
        ],
    ),
    topic(
        14, "used to / would — o‘tmishdagi odat",
        "Ilgari muntazam qilgan ishlar",
        "used to + fe’l · would + fe’l (takroriy ish)",
        "O‘tmishdagi takroriy odatlar uchun 'used to' va 'would' "
        "ishlatiladi: “We used to play outside.”, “Every summer we "
        "would visit grandma.” Diqqat: holat fe’llari (be, have) "
        "bilan faqat 'used to' ishlatiladi, 'would' emas.",
        [
            ex("We used to live near the sea.", "Biz ilgari dengiz yonida yashardik.", "O‘tmish holati"),
            ex("On Fridays he would take us fishing.", "Juma kunlari u bizni baliq oviga olib borardi.", "Takroriy xotira"),
            ex("I didn’t use to like tea.", "Ilgari choyni yoqtirmasdim.", "O‘zgarish"),
        ],
    ),
    topic(
        15, "had better / would rather — tavsiya va afzallik",
        "Shunday qilganing ma’qul / afzal ko‘raman",
        "had better + fe’l · would rather + fe’l",
        "'had better' — kuchli maslahat, ogohlantirish (You’d better "
        "hurry — shoshilganing ma’qul). 'would rather' — afzal ko‘rish "
        "(I’d rather stay home — uyda qolishni afzal ko‘raman). "
        "Ikkalasidan keyin 'to' siz fe’l keladi.",
        [
            ex("You’d better see a doctor.", "Shifokorga ko‘ringaning ma’qul.", "Ogohlantirish"),
            ex("I’d rather walk than take a taxi.", "Taksiga o‘tirgandan ko‘ra piyoda yuraman.", "Afzallik"),
            ex("We’d better leave now.", "Hozir ketganimiz ma’qul.", "Maslahat"),
        ],
    ),
    topic(
        16, "Quantifiers — all / most / none / each",
        "Guruhdagi miqdorni aytish",
        "all · most · some · none · each · every",
        "Guruh haqida: 'all' (hammasi), 'most' (ko‘pchiligi), 'some' "
        "(ba’zilari), 'none' (hech biri), 'each/every' (har biri). "
        "“Most of my friends work.”, “None of them came.” Fikr va "
        "statistikani aytishda kerak.",
        [
            ex("Most of the students passed.", "Talabalarning ko‘pchiligi o‘tdi.", "Natija"),
            ex("None of us knew the answer.", "Hech birimiz javobni bilmasdik.", "Holat"),
            ex("Each room has a window.", "Har bir xonada deraza bor.", "Tasvirlash"),
        ],
    ),
    topic(
        17, "Verb + object + infinitive",
        "Kimnidir biror ishga undash",
        "want / ask / tell / advise + sb + to + fe’l",
        "Kimdandir biror ish qilishni so‘rash yoki istash: “I want you "
        "to come.”, “She asked me to wait.”, “The doctor advised him "
        "to rest.” Fe’l + odam + 'to' + fe’l tartibi. Iltimos va "
        "ko‘rsatma berishda ko‘p kerak.",
        [
            ex("I want you to be happy.", "Baxtli bo‘lishingni istayman.", "Istak"),
            ex("She told me to wait outside.", "U menga tashqarida kutishni aytdi.", "Ko‘rsatma"),
            ex("They invited us to join them.", "Ular bizni qo‘shilishga taklif qilishdi.", "Taklif"),
        ],
    ),
    topic(
        18, "Comparatives — much / far / a bit",
        "Farq darajasini kuchaytirish yoki yumshatish",
        "much / far + cheaper · a bit / slightly + bigger",
        "Qiyos farqini kuchaytirish uchun 'much', 'far', 'a lot' (much "
        "cheaper — ancha arzon), yumshatish uchun 'a bit', 'slightly' "
        "(a bit colder — biroz sovuqroq) ishlatiladi. Taqqoslashni "
        "aniqroq ifodalaydi.",
        [
            ex("This laptop is much faster.", "Bu noutbuk ancha tezroq.", "Taqqoslash"),
            ex("Today is a bit warmer than yesterday.", "Bugun kechagidan biroz iliqroq.", "Ob-havo"),
            ex("The new office is far bigger.", "Yangi ofis ancha katta.", "O‘zgarish"),
        ],
    ),
]


UPPER_INTERMEDIATE = [
    topic(
        1, "Mixed conditionals — aralash shart",
        "O‘tmish shart, hozirgi natija (yoki aksincha)",
        "If + had + 3-shakl, would + fe’l (hozir)",
        "O‘tmishdagi shart hozirgi natijaga bog‘lanadi: “If I had "
        "studied medicine, I would be a doctor now.” — “Tibbiyotni "
        "o‘qiganimda, hozir shifokor bo‘lardim.”",
        [
            ex("If I had saved money, I would be rich now.", "Pul yiqqanimda, hozir boy bo‘lardim.", "O‘tmish → hozir"),
            ex("If I were more careful, I wouldn't have lost it.", "Ehtiyotkorroq bo‘lganimda, yo‘qotmasdim.", "Hozirgi xususiyat → o‘tmish"),
            ex("If she had slept, she wouldn't be tired now.", "Uxlaganda, hozir charchamagan bo‘lardi.", "Natija"),
        ],
    ),
    topic(
        2, "Reported speech — savol va buyruq",
        "Savol va buyruqni yetkazish",
        "asked + if/whether · told + to + fe’l",
        "Savolni yetkazganda 'if/whether' va to‘g‘ri tartib: “He "
        "asked if I was ready.” Buyruqni: 'told/asked + to': “She "
        "told me to wait.”",
        [
            ex("He asked where I lived.", "U qayerda yashashimni so‘radi.", "Savolni yetkazish"),
            ex("She asked if I had finished.", "U tugatganimni so‘radi.", "Ha/yo‘q savoli"),
            ex("The teacher told us to be quiet.", "O‘qituvchi bizga jim bo‘lishni aytdi.", "Buyruqni yetkazish"),
        ],
    ),
    topic(
        3, "Past modals — should have / could have",
        "O‘tmishdagi afsus va tanqid",
        "should have / could have / must have + 3-shakl",
        "O‘tmish haqida: 'should have' — qilish kerak edi (afsus), "
        "'could have' — qila olardi, 'must have' — qilgan bo‘lsa "
        "kerak (taxmin). “You should have called.”",
        [
            ex("You should have told me.", "Menga aytishing kerak edi.", "Yumshoq tanqid"),
            ex("He must have forgotten.", "U unutgan bo‘lsa kerak.", "Taxmin"),
            ex("I could have helped you.", "Men senga yordam bera olardim.", "Imkoniyat"),
        ],
    ),
    topic(
        4, "Causative — have / get something done",
        "Ishni boshqaga qildirish",
        "have / get + narsa + 3-shakl",
        "Ishni o‘zing emas, boshqa odam qilsa: “I had my car "
        "repaired.” — “Mashinamni tuzattirdim.” (o‘zim emas, usta). "
        "Xizmat haqida gapirganda kerak.",
        [
            ex("I had my hair cut yesterday.", "Kecha sochimni oldirdim.", "Xizmat"),
            ex("We are getting our house painted.", "Uyimizni bo‘yattiryapmiz.", "Ta’mirlash"),
            ex("She had her phone fixed.", "U telefonini tuzattirdi.", "Ta’mir"),
        ],
    ),
    topic(
        5, "Wish / if only — o‘tmish afsusi",
        "Koshki shunday qilmaganimda",
        "I wish / if only + had + 3-shakl",
        "Kuchli afsus bildirish uchun 'if only': “If only I had "
        "listened!” — “Koshki quloq solganimda!” O‘tmishdagi "
        "qarorlarga afsuslanishda ishlatiladi.",
        [
            ex("If only I had studied harder.", "Koshki ko‘proq o‘qiganimda.", "Afsus"),
            ex("I wish I hadn't said that.", "Koshki buni aytmaganimda.", "Pushaymon"),
            ex("If only we had more time.", "Koshki ko‘proq vaqtimiz bo‘lsa.", "Istak"),
        ],
    ),
    topic(
        6, "Linking words — although / despite / however",
        "Zidlikni bog‘lash",
        "although + gap · despite + ot/-ing · however (alohida)",
        "Qarama-qarshi fikrni bog‘laydi: 'although' gap bilan "
        "(although it was cold), 'despite/in spite of' ot bilan "
        "(despite the rain), 'however' alohida gapda. Fikrni "
        "nozik ifodalashda kerak.",
        [
            ex("Although it was late, we continued.", "Kech bo‘lsa-da, davom etdik.", "Zidlik"),
            ex("Despite the rain, we went out.", "Yomg‘irga qaramay, chiqdik.", "Qarshilik"),
            ex("The plan was good. However, it failed.", "Reja yaxshi edi. Ammo barbod bo‘ldi.", "Qarshi fikr"),
        ],
    ),
    topic(
        7, "Articles — the / zero article",
        "Qachon 'the', qachon artikl yo‘q",
        "the (aniq) · zero (umumiy ko‘plik / mavhum)",
        "'the' — aniq, gapiruvchi va tinglovchi biladigan narsa "
        "(the sun, the book I read). Umumiy ko‘plik yoki mavhum "
        "tushuncha oldiga artikl qo‘yilmaydi: “Dogs are loyal.”, "
        "“Life is short.”",
        [
            ex("The book on the table is mine.", "Stol ustidagi kitob meniki.", "Aniq narsa"),
            ex("Dogs are loyal animals.", "Itlar sodiq hayvonlar.", "Umumiy ko‘plik"),
            ex("Honesty is important.", "Halollik muhim.", "Mavhum tushuncha"),
        ],
    ),
    topic(
        8, "stop / remember + -ing yoki to",
        "Ma’no o‘zgaradigan fe’llar",
        "stop doing ≠ stop to do · remember doing ≠ remember to do",
        "Ba’zi fe’llarda -ing va 'to' ma’noni o‘zgartiradi: “I "
        "stopped smoking” (tashladim) ≠ “I stopped to smoke” "
        "(chekish uchun to‘xtadim). “Remember to lock the door” "
        "(unutma) ≠ “I remember locking it” (qilganimni eslayman).",
        [
            ex("I stopped eating sugar.", "Shakar yeyishni tashladim.", "Odatni tashlash"),
            ex("Remember to call your mother.", "Onangga qo‘ng‘iroq qilishni unutma.", "Eslatma"),
            ex("I will never forget meeting you.", "Siz bilan tanishganimni hech unutmayman.", "Xotira"),
        ],
    ),
    topic(
        9, "Future perfect & continuous",
        "Kelajakdagi muayyan paytga ish",
        "will have + 3-shakl · will be + -ing",
        "Future continuous — kelajakda davom etayotgan ish: “This "
        "time tomorrow I will be flying.” Future perfect — kelajakdagi "
        "paytga tugagan ish: “By 2030 I will have graduated.”",
        [
            ex("This time next week I will be resting.", "Keyingi hafta shu payt dam olayotgan bo‘laman.", "Kelajak reja"),
            ex("By Friday I will have finished the project.", "Juma kungacha loyihani tugatgan bo‘laman.", "Muddat"),
            ex("They will be waiting for us.", "Ular bizni kutayotgan bo‘lishadi.", "Taxmin"),
        ],
    ),
    topic(
        10, "Inversion — hardly / never / not only",
        "Ta’kid uchun teskari tartib",
        "Never have I ... · Not only did he ...",
        "Kuchli ta’kid uchun inkor so‘z gap boshiga chiqadi va "
        "tartib teskari bo‘ladi: “Never have I seen such a thing.” "
        "Rasmiy va kuchli ohangda ishlatiladi.",
        [
            ex("Never have I been so happy.", "Men hech qachon bunchalik baxtli bo‘lmaganman.", "Kuchli ta’kid"),
            ex("Not only is he smart, but he is kind.", "U nafaqat aqlli, balki mehribon ham.", "Qo‘shimcha"),
            ex("Hardly had I arrived when it started.", "Endi yetib kelgandim, u boshlandi.", "Ketma-ketlik"),
        ],
    ),
    topic(
        11, "Future in the past — was going to",
        "O‘tmishda rejalashtirilgan kelajak",
        "was / were going to · would + fe’l (o‘tmishdan qaralgan)",
        "O‘tmishning bir nuqtasidan kelajakka qarab aytilgan reja: “I "
        "was going to call you, but I forgot.” — “Senga qo‘ng‘iroq "
        "qilmoqchi edim, lekin unutdim.” Ko‘pincha reja amalga "
        "oshmaganini bildiradi.",
        [
            ex("We were going to travel, but it rained.", "Sayohat qilmoqchi edik, lekin yomg‘ir yog‘di.", "Buzilgan reja"),
            ex("She said she would help later.", "U keyinroq yordam berishini aytgandi.", "O‘tmishdagi va’da"),
            ex("I thought it was going to work.", "Men ishlaydi deb o‘ylagandim.", "Kutilgan natija"),
        ],
    ),
    topic(
        12, "whereas / while — qarama-qarshi qo‘yish",
        "Ikki fikrni solishtirib zidlash",
        "..., whereas ... · ..., while ...",
        "Ikki holatni qarama-qarshi qo‘yadi: “He likes coffee, whereas "
        "I prefer tea.” — “U kofeni yoqtiradi, men esa choyni.” Rasmiy "
        "va yozma uslubda fikrlarni taqqoslashda ishlatiladi.",
        [
            ex("Some people save, whereas others spend.", "Ba’zilar jamg‘aradi, boshqalari esa sarflaydi.", "Taqqoslash"),
            ex("My sister is quiet, while I am talkative.", "Singlim jimgina, men esa gapdon.", "Farqni ko‘rsatish"),
            ex("The first plan was cheap, whereas this one is costly.", "Birinchi reja arzon edi, bu esa qimmat.", "Variantlar"),
        ],
    ),
    topic(
        13, "needn’t have / didn’t need to",
        "Keraksiz qilingan va kerak bo‘lmagan ish",
        "needn’t have done (behuda qildim) · didn’t need to do",
        "'needn’t have + 3-shakl' — ish qilindi, lekin kerak emas edi "
        "(You needn’t have cooked — ovqat qilishing shart emasdi, "
        "qilib qo‘yibsan). 'didn’t need to' — kerak bo‘lmagani uchun "
        "qilinmadi. Nozik farqni ifodalaydi.",
        [
            ex("You needn’t have bought flowers.", "Gul olishing shart emasdi (olib qo‘yibsan).", "Minnatdor shikoyat"),
            ex("I didn’t need to wake up early, so I slept.", "Erta turishim shart emasdi, shuning uchun uxladim.", "Qilinmagan ish"),
            ex("She needn’t have worried.", "U behuda xavotirlanibdi.", "Keraksiz tashvish"),
        ],
    ),
    topic(
        14, "I wish ... would — bezovta qiluvchi odat",
        "Boshqaning odatidan norozilik",
        "I wish + somebody + would + fe’l",
        "Boshqa odamning takroriy xatti-harakatidan norozilik yoki "
        "o‘zgarish istagini bildiradi: “I wish you would listen.” — "
        "“Koshki quloq solsang.” O‘z harakatimiz uchun ishlatilmaydi.",
        [
            ex("I wish it would stop raining.", "Koshki yomg‘ir to‘xtasa.", "Noqulaylik"),
            ex("I wish he would call me back.", "Koshki u menga qayta qo‘ng‘iroq qilsa.", "Kutish"),
            ex("I wish they would be quiet.", "Koshki ular jim bo‘lishsa.", "Norozilik"),
        ],
    ),
    topic(
        15, "Intensifying adverbs — gradable va non-gradable",
        "very va absolutely farqi",
        "very + oddiy sifat · absolutely + kuchli sifat",
        "Oddiy (gradable) sifatlar bilan 'very', 'quite' (very big). "
        "Kuchli (non-gradable) sifatlar bilan 'absolutely', 'totally' "
        "(absolutely huge, not very huge). To‘g‘ri juftlik nutqni "
        "tabiiy qiladi.",
        [
            ex("The film was absolutely amazing.", "Film ajoyib edi.", "Kuchli baho"),
            ex("It’s very cold today.", "Bugun juda sovuq.", "Oddiy sifat"),
            ex("I was completely exhausted.", "Butunlay holdan toygandim.", "Kuchaytirish"),
        ],
    ),
    topic(
        16, "Relative clauses — of which / of whom",
        "Miqdor + nisbiy olmosh",
        "some of which · many of whom · all of which",
        "Rasmiy uslubda guruh haqida qo‘shimcha ma’lumot beradi: “I "
        "have many friends, some of whom live abroad.” — “Ko‘p "
        "do‘stlarim bor, ularning ba’zilari chet elda.” Narsalar uchun "
        "'of which', odamlar uchun 'of whom'.",
        [
            ex("She wrote three books, all of which sold well.", "U uchta kitob yozdi, hammasi yaxshi sotildi.", "Qo‘shimcha ma’lumot"),
            ex("We met ten people, most of whom were students.", "O‘n kishi bilan uchrashdik, aksariyati talaba edi.", "Guruh"),
            ex("He made several points, some of which I agreed with.", "U bir necha fikr aytdi, ba’zilariga qo‘shildim.", "Munozara"),
        ],
    ),
]


ADVANCED = [
    topic(
        1, "Cleft sentences — ta’kidli gaplar",
        "Gapning bir qismini alohida ajratib ta’kidlash",
        "It is ... that ... · What I need is ...",
        "Gapdagi muhim qismni ajratib ko‘rsatish uchun: “It was "
        "Ali who called.” (aynan Ali), “What I need is rest.” "
        "(menga keragi — dam). Fikrni ta’kidlashda kuchli vosita.",
        [
            ex("It was you who helped me.", "Menga aynan sen yordam berding.", "Ta’kidlash"),
            ex("What I really want is peace.", "Menga chindan kerak bo‘lgani — tinchlik.", "Istakni ta’kidlash"),
            ex("It is practice that makes you fluent.", "Ravon qiladigan narsa — mashq.", "Asosiy fikr"),
        ],
    ),
    topic(
        2, "Advanced conditionals — unless / provided",
        "Shartning turli ifodalari",
        "unless (agar ...masa) · provided that · as long as",
        "'unless' = if not (agar ...masa): “I won't go unless you "
        "come.” 'provided that / as long as' — shart bilan "
        "(...sa, bo‘ladi): “You can stay as long as you are quiet.”",
        [
            ex("I won't help unless you ask.", "So‘ramasang, yordam bermayman.", "Shart"),
            ex("You can come provided that you are on time.", "Vaqtida kelsang, kelishing mumkin.", "Ruxsat sharti"),
            ex("It's fine as long as everyone agrees.", "Hamma rozi bo‘lsa, yaxshi.", "Kelishuv"),
        ],
    ),
    topic(
        3, "Participle clauses — qisqartirilgan gaplar",
        "Gapni -ing yoki -ed bilan qisqartirish",
        "Feeling tired, I went to bed · Built in 1900, it ...",
        "Ikki gapni qisqartirib birlashtiradi: “Because I felt "
        "tired, I slept” → “Feeling tired, I slept.” Rasmiy va "
        "yozma uslubda ixcham ifoda beradi.",
        [
            ex("Opening the door, she saw a letter.", "Eshikni ochib, u xat ko‘rdi.", "Bir vaqtdagi ish"),
            ex("Written in a hurry, the report had errors.", "Shoshib yozilgani uchun hisobotda xatolar bor edi.", "Sabab"),
            ex("Not knowing the way, we asked for help.", "Yo‘lni bilmaganimiz uchun yordam so‘radik.", "Vaziyat"),
        ],
    ),
    topic(
        4, "Advanced passive — is said to ...",
        "Rasmiy, manbasiz xabar berish",
        "It is said that ... · He is believed to ...",
        "Umumiy fikr yoki xabarni manbasiz, rasmiy aytish: “He is "
        "said to be very rich.” — “Uni juda boy deyishadi.” Yangilik "
        "va rasmiy matnlarda ko‘p uchraydi.",
        [
            ex("He is believed to be innocent.", "Uni aybsiz deb hisoblashadi.", "Rasmiy fikr"),
            ex("The company is said to be growing.", "Kompaniya o‘smoqda deyishadi.", "Xabar"),
            ex("She is thought to have left the country.", "U mamlakatni tark etgan deb o‘ylashadi.", "Taxmin"),
        ],
    ),
    topic(
        5, "Subjunctive — it's time / would rather",
        "Noreal hozirgi holat",
        "It's time + past · I'd rather you + past",
        "Hozir bajarilishi kerak bo‘lgan ish uchun o‘tgan zamon "
        "shakli: “It's time we left.” — “Ketadigan vaqt bo‘ldi.” "
        "“I'd rather you didn't smoke.” — “Chekmaganingizni "
        "afzal ko‘raman.”",
        [
            ex("It's time you found a job.", "Ish topadigan vaqting bo‘ldi.", "Turtki"),
            ex("I'd rather you called me later.", "Keyinroq qo‘ng‘iroq qilganingni afzal ko‘raman.", "Xohish"),
            ex("It's high time we started.", "Boshlaydigan payt allaqachon bo‘ldi.", "Shoshirish"),
        ],
    ),
    topic(
        6, "Discourse markers — bog‘lovchi so‘zlar",
        "Fikrni rasmiy bog‘lash",
        "nevertheless · consequently · furthermore · in contrast",
        "Yozma va rasmiy nutqda fikrlarni bog‘laydi: 'nevertheless' "
        "(shunga qaramay), 'consequently' (natijada), 'furthermore' "
        "(bundan tashqari). Fikrni tartibli va ishonarli qiladi.",
        [
            ex("The plan was risky. Nevertheless, it worked.", "Reja xavfli edi. Shunga qaramay, ishladi.", "Zidlik"),
            ex("Sales fell; consequently, prices rose.", "Savdo tushdi; natijada narx oshdi.", "Natija"),
            ex("It is cheap. Furthermore, it is reliable.", "U arzon. Bundan tashqari, ishonchli.", "Qo‘shimcha dalil"),
        ],
    ),
    topic(
        7, "Emphasis — do / did for emphasis",
        "Fe’lni ta’kidlash",
        "I do like it · He did call",
        "Gapni kuchaytirish uchun fe’l oldiga 'do/does/did' "
        "qo‘yiladi: “I do understand.” — “Men chindan tushunaman.” "
        "E’tiroz yoki ishontirishda ta’sirli.",
        [
            ex("I do appreciate your help.", "Yordamingizni chindan qadrlayman.", "Minnatdorchilik"),
            ex("He did warn you.", "U sizni ogohlantirgan edi-ku.", "Eslatib ta’kidlash"),
            ex("We do need to talk.", "Bizga gaplashish chindan kerak.", "Zarurlikni ta’kidlash"),
        ],
    ),
    topic(
        8, "Hedging — ehtiyotkor til",
        "Fikrni yumshoq va ehtiyotkor aytish",
        "tend to · appears to · it seems that · somewhat",
        "Fikrni qat’iy emas, yumshoq aytish uchun: “Prices tend to "
        "rise.” (odatda oshadi), “It appears to be true.” (rost "
        "ko‘rinadi). Ilmiy va muloyim muloqotda muhim.",
        [
            ex("People tend to forget names.", "Odamlar ismlarni unutishga moyil.", "Umumlashma"),
            ex("It seems that he was right.", "U haq bo‘lganga o‘xshaydi.", "Ehtiyotkor xulosa"),
            ex("The results are somewhat surprising.", "Natijalar biroz kutilmagan.", "Yumshatish"),
        ],
    ),
    topic(
        9, "Relative clauses — reduced & prepositions",
        "Murakkab va qisqartirilgan nisbiy gaplar",
        "the man I spoke to · the people living here",
        "Nisbiy gapni qisqartirish: “the book which is on the table” "
        "→ “the book on the table”. Predlog oxirida kelishi mumkin: "
        "“the person I was talking to”. Tabiiy va ixcham ohang.",
        [
            ex("The woman living next door is a nurse.", "Yonma-yon yashaydigan ayol — hamshira.", "Qisqartirish"),
            ex("The man I spoke to was helpful.", "Men gaplashgan odam yordam berdi.", "Predlog oxirida"),
            ex("The topic we discussed was complex.", "Biz muhokama qilgan mavzu murakkab edi.", "Tasvirlash"),
        ],
    ),
    topic(
        10, "Nominalisation — fe’lni otga aylantirish",
        "Rasmiy, yozma uslub",
        "decide → the decision · fail → the failure",
        "Fe’l yoki sifatni otga aylantirib, rasmiy va ixcham ifoda "
        "beradi: “They decided quickly” → “Their quick decision...” "
        "Ilmiy, rasmiy va akademik matnlarning asosiy belgisi.",
        [
            ex("The decision was difficult.", "Qaror qiyin edi.", "Rasmiy ifoda"),
            ex("His failure taught him a lot.", "Uning muvaffaqiyatsizligi ko‘p narsa o‘rgatdi.", "Umumlashtirish"),
            ex("The improvement in quality is clear.", "Sifatdagi yaxshilanish aniq.", "Akademik uslub"),
        ],
    ),
    topic(
        11, "The more ... the more — bog‘liq o‘zgarish",
        "Qanchalik ... shunchalik ...",
        "The more ... , the more ... · The sooner, the better",
        "Ikki narsaning birga o‘zgarishini bog‘laydi: “The more you "
        "practise, the better you get.” — “Qancha ko‘p mashq qilsang, "
        "shuncha yaxshilanasan.” Har ikki qism ham 'the + "
        "qiyosiy daraja' bilan boshlanadi.",
        [
            ex("The more I learn, the less I know.", "Qancha ko‘p o‘rgansam, shuncha kam bilaman.", "Mulohaza"),
            ex("The sooner we start, the better.", "Qancha erta boshlasak, shuncha yaxshi.", "Tavsiya"),
            ex("The harder you work, the more you earn.", "Qancha mehnat qilsang, shuncha ko‘p topasan.", "Qoida"),
        ],
    ),
    topic(
        12, "as if / as though — go‘yo",
        "Haqiqatga zid taqqoslash",
        "as if / as though + past (noreal)",
        "Biror narsa qanday ko‘rinishini yoki noreal taqqoslashni "
        "bildiradi: “He talks as if he knew everything.” — “U go‘yo "
        "hammani bilganday gapiradi.” Noreal holatda o‘tgan zamon "
        "shakli ishlatiladi.",
        [
            ex("She looks as if she had seen a ghost.", "U go‘yo arvoh ko‘rganday ko‘rinadi.", "Taassurot"),
            ex("He acts as though he owned the place.", "U go‘yo bu yer o‘ziniki bo‘lgandek harakat qiladi.", "Xulq"),
            ex("It feels as if winter will never end.", "Go‘yo qish hech tugamaydiganday.", "His-tuyg‘u"),
        ],
    ),
    topic(
        13, "Formal conditionals — were to / should / had",
        "Rasmiy 'if'siz shart gaplar",
        "Were I ... · Should you ... · Had I known ...",
        "Rasmiy uslubda 'if' tushirilib, fe’l oldinga chiqadi: “Had I "
        "known, I would have helped.” (= If I had known). “Should you "
        "need help, call me.” (= If you need). Rasmiy xat va nutqda "
        "ta’sirli ohang beradi.",
        [
            ex("Were I in your position, I would accept.", "Sening o‘rningda bo‘lsam, rozi bo‘lardim.", "Rasmiy maslahat"),
            ex("Should you have questions, contact us.", "Savollaringiz bo‘lsa, biz bilan bog‘laning.", "Rasmiy xat"),
            ex("Had they left earlier, they would have caught the train.", "Ertaroq chiqishganda, poyezdga ulgurishardi.", "O‘tmish tahlili"),
        ],
    ),
    topic(
        14, "Ellipsis & substitution — takrorni tushirish",
        "So‘zni takrorlamay qisqartirish",
        "so / neither / one / do (takror o‘rniga)",
        "Takrorlanadigan so‘zlar tushiriladi yoki o‘rniga qisqa so‘z "
        "qo‘yiladi: “I can swim and so can she.” (= can swim). “Do you "
        "like it? — Yes, I do.” 'one' ot o‘rniga (the red one). Nutqni "
        "ixcham va tabiiy qiladi.",
        [
            ex("I haven’t finished, but she has.", "Men tugatmadim, lekin u tugatdi.", "Qisqartirish"),
            ex("Do you want the big one or the small one?", "Kattasini xohlaysizmi yoki kichkinasini?", "Tanlov"),
            ex("I’m tired. — So am I.", "Charchadim. — Men ham.", "Rozilik"),
        ],
    ),
    topic(
        15, "whatever / whoever / however — -ever so‘zlari",
        "Har qanday, kim bo‘lsa ham",
        "whatever · whoever · whenever · wherever · however",
        "“Farqi yo‘q” ma’nosini beradi: “Whatever you decide, I "
        "support you.” — “Nima qaror qilsang ham, qo‘llab-quvvatlayman.” "
        "“Whoever calls, I’m busy.” Keng, umumlashgan ma’no uchun "
        "ishlatiladi.",
        [
            ex("Whatever happens, stay calm.", "Nima bo‘lishidan qat’i nazar, xotirjam bo‘l.", "Dalda"),
            ex("You can invite whoever you like.", "Kimni xohlasang, taklif qilaver.", "Erkinlik"),
            ex("However hard it is, don’t give up.", "Qanchalik qiyin bo‘lsa ham, taslim bo‘lma.", "Rag‘bat"),
        ],
    ),
    topic(
        16, "Fronting — muhim qismni oldinga chiqarish",
        "Ta’kid uchun gap tartibini o‘zgartirish",
        "Down the street came ... · Such was his anger that ...",
        "Ta’kidlash uchun gapning bir qismi (joy, holat, to‘ldiruvchi) "
        "boshiga chiqariladi: “Into the room walked the director.” "
        "Adabiy va rasmiy uslubda ta’sirchanlik beradi. Ko‘pincha "
        "tartib qisman o‘zgaradi.",
        [
            ex("Never before had we seen such courage.", "Bunday jasoratni avval ko‘rmagan edik.", "Adabiy ta’kid"),
            ex("Such was the noise that we couldn’t sleep.", "Shovqin shunday ediki, uxlay olmadik.", "Natija"),
            ex("Only then did I understand.", "Faqat shundagina tushundim.", "Keskin ta’kid"),
        ],
    ),
]


LEVELS = [
    (1, "Beginner", "Boshlang‘ich grammatika: eng zarur qoidalar.", BEGINNER),
    (2, "Elementary", "Keyingi bosqich: o‘tgan zamon, qiyoslash, kelajak.", ELEMENTARY),
    (3, "Pre-Intermediate", "Shartlar, perfect zamonlar va bog‘langan fikrlar.", PRE_INTERMEDIATE),
    (4, "Intermediate", "Majhul nisbat, ko‘chirma gap va murakkab zamonlar.", INTERMEDIATE),
    (5, "Upper-Intermediate", "Aralash shartlar, nozik ma’no va rasmiy bog‘lovchilar.", UPPER_INTERMEDIATE),
    (6, "Advanced", "Ta’kid, inversiya, ehtiyotkor til va akademik uslub.", ADVANCED),
]


class Command(BaseCommand):
    help = "Grammatika darajalari va mavzularini yaratadi."

    def handle(self, *args, **options):
        for number, name, description, topics in LEVELS:
            level, _ = GrammarLevel.objects.update_or_create(
                number=number,
                defaults={
                    "name": name,
                    "description": description,
                    "is_active": True,
                },
            )

            for item in topics:
                GrammarTopic.objects.update_or_create(
                    level=level,
                    number=item["number"],
                    defaults={
                        "title": item["title"],
                        "summary": item["summary"],
                        "pattern": item["pattern"],
                        "explanation": item["explanation"],
                        "examples": item["examples"],
                        "is_active": True,
                    },
                )

            self.stdout.write(
                f"{name}: {len(topics)} ta mavzu tayyor."
            )

        self.stdout.write(
            self.style.SUCCESS("Grammatika bo‘limi yaratildi.")
        )
