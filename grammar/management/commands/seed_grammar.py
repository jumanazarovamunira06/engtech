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
]


LEVELS = [
    (1, "Beginner", "Boshlang‘ich grammatika: eng zarur qoidalar.", BEGINNER),
    (2, "Elementary", "Keyingi bosqich: o‘tgan zamon, qiyoslash, kelajak.", ELEMENTARY),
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
