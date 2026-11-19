
import {
  ArrowRight,
  BarChart3,
  Check,
  Headphones,
  Mic,
  MessageCircle,
  Play,
  Sparkles,
  Target,
} from "lucide-react"

const HOW_IT_WORKS = [
  [
    "Darajangizni aniqlang",
    "Qisqa ovozli test darajangizni aniqlaydi va mos darslarni ochadi.",
  ],
  [
    "AI ustoz bilan gapiring",
    "Har bir dars tushuntirish, mashq va erkin suhbatdan iborat.",
  ],
  [
    "Natijani kuzating",
    "Xatolaringiz tushuntiriladi, rivojlanishingiz grafiklarda ko‘rinadi.",
  ],
]

const features = [
  {
    icon: MessageCircle,
    title: "AI bilan tabiiy suhbat",
    description:
      "Kundalik hayot, o‘qish, ish va sayohat mavzularida ingliz tilida gaplashing.",
  },
  {
    icon: Target,
    title: "Shaxsiy mashg‘ulotlar",
    description:
      "Mashqlar sizning darajangiz, xatolaringiz va maqsadingizga moslashadi.",
  },
  {
    icon: BarChart3,
    title: "Aniq rivojlanish tahlili",
    description:
      "Fluency, grammar, vocabulary va speaking faolligingizni kuzatib boring.",
  },
]

const progressItems = [
  {
    label: "Fluency",
    value: 76,
  },
  {
    label: "Grammar",
    value: 68,
  },
  {
    label: "Vocabulary",
    value: 82,
  },
]

function Logo() {
  return (
    <a href="/" className="flex items-center gap-3">
      <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-[#3457d5] text-white">
        <Mic size={20} strokeWidth={2.2} />
      </div>

      <span className="text-xl font-bold tracking-tight text-[#182033]">
        SpeakAI
      </span>
    </a>
  )
}

function Navbar() {
  return (
    <header className="border-b border-[#e8eaf0] bg-white">
      <div className="mx-auto flex h-20 max-w-7xl items-center justify-between px-5 md:px-8">
        <Logo />

        <nav className="hidden items-center gap-8 md:flex">
          <a
            href="#features"
            className="text-sm font-medium text-[#667085] transition hover:text-[#182033]"
          >
            Imkoniyatlar
          </a>

          <a
            href="#how-it-works"
            className="text-sm font-medium text-[#667085] transition hover:text-[#182033]"
          >
            Qanday ishlaydi
          </a>

          <a
            href="#results"
            className="text-sm font-medium text-[#667085] transition hover:text-[#182033]"
          >
            Natijalar
          </a>
        </nav>

        <div className="flex items-center gap-3">
          <a
            href="/auth/login"
            className="hidden rounded-xl px-4 py-2.5 text-sm font-semibold text-[#364152] transition hover:bg-[#f2f4f7] sm:inline-flex"
          >
            Kirish
          </a>

          <a
            href="/auth/register"
            className="inline-flex items-center gap-2 rounded-xl bg-[#3457d5] px-5 py-2.5 text-sm font-semibold text-white transition hover:bg-[#2948bd]"
          >
            Boshlash
            <ArrowRight size={16} />
          </a>
        </div>
      </div>
    </header>
  )
}

function SpeakingPreview() {
  return (
    <div className="relative">
      <div className="absolute -left-10 top-20 hidden h-24 w-24 rounded-full bg-[#e1f4ee] lg:block" />
      <div className="absolute -right-8 bottom-16 hidden h-20 w-20 rounded-3xl bg-[#e4e9ff] lg:block" />

      <div className="relative overflow-hidden rounded-[28px] border border-[#e5e8ee] bg-white shadow-[0_30px_80px_rgba(24,32,51,0.12)]">
        <div className="flex items-center justify-between border-b border-[#edf0f4] px-6 py-5">
          <div>
            <p className="text-sm font-semibold text-[#182033]">
              Daily conversation
            </p>
            <p className="mt-1 text-xs text-[#8a94a6]">
              Beginner · 8 min practice
            </p>
          </div>

          <div className="flex items-center gap-2 rounded-full bg-[#edf8f4] px-3 py-1.5 text-xs font-semibold text-[#198267]">
            <span className="h-2 w-2 rounded-full bg-[#2faf8f]" />
            Live session
          </div>
        </div>

        <div className="space-y-5 px-6 py-7">
          <div className="flex items-start gap-3">
            <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-full bg-[#edf0ff] text-[#3457d5]">
              <Sparkles size={17} />
            </div>

            <div className="max-w-[80%] rounded-2xl rounded-tl-md bg-[#f2f4f8] px-4 py-3">
              <p className="text-sm leading-6 text-[#364152]">
                Hello, Munira. Tell me about something interesting you learned
                today.
              </p>
            </div>
          </div>

          <div className="flex justify-end">
            <div className="max-w-[80%] rounded-2xl rounded-tr-md bg-[#3457d5] px-4 py-3 text-white">
              <p className="text-sm leading-6">
                Today I learned how to build a backend using Django.
              </p>
            </div>
          </div>

          <div className="rounded-2xl border border-[#dce5ff] bg-[#f7f9ff] p-4">
            <div className="flex items-center gap-2 text-sm font-semibold text-[#2948bd]">
              <Check size={17} />
              Good sentence
            </div>

            <p className="mt-2 text-sm leading-6 text-[#667085]">
              A more natural version: “Today, I learned how to build a backend
              with Django.”
            </p>
          </div>
        </div>

        <div className="border-t border-[#edf0f4] bg-[#fafbfc] px-6 py-5">
          <div className="flex items-center gap-3">
            <button
              type="button"
              className="flex h-12 w-12 shrink-0 items-center justify-center rounded-full bg-[#e7ecff] text-[#3457d5] transition hover:bg-[#dbe3ff]"
              aria-label="Listen"
            >
              <Headphones size={20} />
            </button>

            <button
              type="button"
              className="flex h-14 flex-1 items-center justify-center gap-3 rounded-2xl bg-[#3457d5] font-semibold text-white transition hover:bg-[#2948bd]"
            >
              <Mic size={20} />
              Gapirishni boshlash
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}

function Home() {
  return (
    <div className="min-h-screen bg-[#f6f7f9]">
      <Navbar />

      <main>
        <section className="overflow-hidden bg-white">
          <div className="mx-auto grid max-w-7xl items-center gap-16 px-5 py-20 md:px-8 lg:grid-cols-[1.05fr_0.95fr] lg:py-28">
            <div>
              <div className="mb-6 inline-flex items-center gap-2 rounded-full border border-[#dce5ff] bg-[#f7f9ff] px-4 py-2 text-sm font-semibold text-[#3457d5]">
                <Sparkles size={16} />
                Sizning shaxsiy AI speaking murabbiyingiz
              </div>

              <h1 className="max-w-3xl text-5xl font-bold leading-[1.08] tracking-[-0.045em] text-[#182033] md:text-6xl lg:text-[68px]">
                Ingliz tilida gapirishni faqat mashq orqali o‘rganing.
              </h1>

              <p className="mt-7 max-w-2xl text-lg leading-8 text-[#667085]">
                SpeakAI sizga sun’iy intellekt bilan har kuni suhbatlashish,
                xatolaringizni tahlil qilish va ishonch bilan gapirish
                ko‘nikmasini rivojlantirishga yordam beradi.
              </p>

              <div className="mt-9 flex flex-col gap-3 sm:flex-row">
                <a
                  href="/auth/register"
                  className="inline-flex items-center justify-center gap-2 rounded-2xl bg-[#3457d5] px-6 py-4 font-semibold text-white transition hover:-translate-y-0.5 hover:bg-[#2948bd]"
                >
                  Bepul boshlash
                  <ArrowRight size={19} />
                </a>

                <button
                  type="button"
                  className="inline-flex items-center justify-center gap-2 rounded-2xl border border-[#dfe3ea] bg-white px-6 py-4 font-semibold text-[#364152] transition hover:bg-[#f7f8fa]"
                >
                  <span className="flex h-7 w-7 items-center justify-center rounded-full bg-[#edf0ff] text-[#3457d5]">
                    <Play size={14} fill="currentColor" />
                  </span>
                  Qanday ishlashini ko‘rish
                </button>
              </div>

              <div className="mt-10 flex flex-wrap gap-x-7 gap-y-3 text-sm text-[#667085]">
                <span className="flex items-center gap-2">
                  <Check size={17} className="text-[#2faf8f]" />
                  Boshlash bepul
                </span>

                <span className="flex items-center gap-2">
                  <Check size={17} className="text-[#2faf8f]" />
                  Har kuni 10 daqiqa
                </span>

                <span className="flex items-center gap-2">
                  <Check size={17} className="text-[#2faf8f]" />
                  Shaxsiy feedback
                </span>
              </div>
            </div>

            <SpeakingPreview />
          </div>
        </section>

        <section
          id="features"
          className="border-y border-[#e6e8ee] bg-[#f7f8fa]"
        >
          <div className="mx-auto max-w-7xl px-5 py-20 md:px-8">
            <div className="max-w-2xl">
              <p className="text-sm font-bold uppercase tracking-[0.18em] text-[#3457d5]">
                Imkoniyatlar
              </p>

              <h2 className="mt-4 text-4xl font-bold tracking-[-0.035em] text-[#182033]">
                Gapirish ko‘nikmangiz uchun zarur bo‘lgan hamma narsa.
              </h2>

              <p className="mt-5 text-lg leading-8 text-[#667085]">
                SpeakAI shunchaki savol-javob qilmaydi. U mashqlaringizni
                tahlil qiladi va keyingi qadamni sizga moslaydi.
              </p>
            </div>

            <div className="mt-12 grid gap-5 md:grid-cols-3">
              {features.map((feature) => {
                const Icon = feature.icon

                return (
                  <article
                    key={feature.title}
                    className="rounded-3xl border border-[#e2e5eb] bg-white p-7 transition hover:-translate-y-1 hover:shadow-[0_20px_45px_rgba(24,32,51,0.08)]"
                  >
                    <div className="flex h-12 w-12 items-center justify-center rounded-2xl bg-[#edf0ff] text-[#3457d5]">
                      <Icon size={22} />
                    </div>

                    <h3 className="mt-6 text-xl font-bold text-[#182033]">
                      {feature.title}
                    </h3>

                    <p className="mt-3 leading-7 text-[#667085]">
                      {feature.description}
                    </p>
                  </article>
                )
              })}
            </div>
          </div>
        </section>

        <section id="how-it-works" className="bg-white">
          <div className="mx-auto max-w-7xl px-5 py-20 md:px-8">
            <p className="text-sm font-bold uppercase tracking-[0.18em] text-[#3457d5]">
              Qanday ishlaydi
            </p>
            <h2 className="mt-4 max-w-2xl text-4xl font-bold tracking-[-0.035em] text-[#182033]">
              Uch qadamda gapirishni boshlang.
            </h2>

            <div className="mt-12 grid gap-5 md:grid-cols-3">
              {HOW_IT_WORKS.map(([title, text], index) => (
                <article
                  key={title}
                  className="rounded-3xl border border-[#e2e5eb] bg-[#fafbfc] p-7"
                >
                  <span className="flex h-10 w-10 items-center justify-center rounded-xl bg-[#3457d5] font-bold text-white">
                    {index + 1}
                  </span>
                  <h3 className="mt-5 text-xl font-bold text-[#182033]">
                    {title}
                  </h3>
                  <p className="mt-3 leading-7 text-[#667085]">
                    {text}
                  </p>
                </article>
              ))}
            </div>
          </div>
        </section>

        <section id="results" className="bg-white">
          <div className="mx-auto grid max-w-7xl items-center gap-16 px-5 py-20 md:px-8 lg:grid-cols-2">
            <div className="rounded-[28px] border border-[#e4e7ec] bg-[#fafbfc] p-7 md:p-9">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-semibold text-[#667085]">
                    Weekly speaking progress
                  </p>

                  <h3 className="mt-2 text-2xl font-bold text-[#182033]">
                    Sizning natijalaringiz
                  </h3>
                </div>

                <span className="rounded-full bg-[#e8f7f2] px-3 py-1.5 text-sm font-bold text-[#198267]">
                  +18%
                </span>
              </div>

              <div className="mt-8 space-y-6">
                {progressItems.map((item) => (
                  <div key={item.label}>
                    <div className="mb-2 flex items-center justify-between text-sm">
                      <span className="font-semibold text-[#364152]">
                        {item.label}
                      </span>

                      <span className="font-bold text-[#182033]">
                        {item.value}%
                      </span>
                    </div>

                    <div className="h-2.5 overflow-hidden rounded-full bg-[#e8ebf0]">
                      <div
                        className="h-full rounded-full bg-[#3457d5]"
                        style={{ width: `${item.value}%` }}
                      />
                    </div>
                  </div>
                ))}
              </div>
            </div>

            <div>
              <p className="text-sm font-bold uppercase tracking-[0.18em] text-[#2b9b80]">
                Natijalar
              </p>

              <h2 className="mt-4 text-4xl font-bold tracking-[-0.035em] text-[#182033]">
                Rivojlanishingizni taxmin bilan emas, aniq natijalar bilan
                kuzating.
              </h2>

              <p className="mt-5 text-lg leading-8 text-[#667085]">
                Har bir mashg‘ulotdan keyin grammar, vocabulary, fluency va
                pronunciation bo‘yicha tushunarli feedback olasiz.
              </p>

              <ul className="mt-8 space-y-4">
                {[
                  "Kunlik va haftalik speaking statistikasi",
                  "Xatolar va to‘g‘rilangan gaplar tarixi",
                  "Darajaga mos shaxsiy mashqlar",
                ].map((item) => (
                  <li
                    key={item}
                    className="flex items-center gap-3 font-medium text-[#364152]"
                  >
                    <span className="flex h-7 w-7 items-center justify-center rounded-full bg-[#e8f7f2] text-[#198267]">
                      <Check size={16} />
                    </span>

                    {item}
                  </li>
                ))}
              </ul>
            </div>
          </div>
        </section>

        <section className="bg-[#182033]">
          <div className="mx-auto flex max-w-7xl flex-col items-start justify-between gap-8 px-5 py-16 md:flex-row md:items-center md:px-8">
            <div>
              <h2 className="text-3xl font-bold tracking-tight text-white">
                Ingliz tilida erkin gapirishni bugun boshlang.
              </h2>

              <p className="mt-3 text-[#aab2c0]">
                Kuniga 10 daqiqa mashq qilishning o‘zi yetarli.
              </p>
            </div>

            <a
              href="/auth/register"
              className="inline-flex shrink-0 items-center gap-2 rounded-2xl bg-white px-6 py-4 font-bold text-[#182033] transition hover:bg-[#eef1f5]"
            >
              Hisob yaratish
              <ArrowRight size={19} />
            </a>
          </div>
        </section>
      </main>

      <footer className="border-t border-[#e5e7ec] bg-white">
        <div className="mx-auto flex max-w-7xl flex-col gap-5 px-5 py-8 text-sm text-[#7b8494] sm:flex-row sm:items-center sm:justify-between md:px-8">
          <Logo />

          <p>© 2026 SpeakAI. Barcha huquqlar himoyalangan.</p>
        </div>
      </footer>
    </div>
  )
}

export default Home