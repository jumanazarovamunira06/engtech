import { useEffect, useState } from "react"
import { Link } from "react-router-dom"
import {
  ArrowDownRight,
  ArrowUpRight,
  BookOpen,
  Flame,
  LoaderCircle,
  Mic,
  Minus,
  Star,
  Target,
} from "lucide-react"

import AppSidebar from "../components/AppSidebar"
import api from "../services/api"

const PERIODS = [
  ["weekly", "Haftalik", "o‘tgan haftaga nisbatan"],
  ["monthly", "Oylik", "o‘tgan oyga nisbatan"],
]

const MISTAKES_STATUS = {
  improving: "Xatolar kamaymoqda",
  stable: "Xatolar o‘zgarmayapti",
  worsening: "Xatolar ko‘paymoqda",
  no_data: "Ma’lumot hali yetarli emas",
}

const SKILLS = {
  grammar: "Grammatika",
  fluency: "Ravonlik",
  vocabulary: "So‘z boyligi",
  pronunciation: "Talaffuz",
}

const WEEK_DAYS = ["Du", "Se", "Ch", "Pa", "Ju", "Sh", "Ya"]
const MONTHS = [
  "yanvar", "fevral", "mart", "aprel", "may", "iyun",
  "iyul", "avgust", "sentabr", "oktabr", "noyabr", "dekabr",
]

function formatMinutes(minutes) {
  if (!minutes) return "0 daq"
  if (minutes < 1) return `${Math.round(minutes * 60)} soniya`
  if (minutes < 60) return `${Math.round(minutes)} daq`
  const hours = Math.floor(minutes / 60)
  const rest = Math.round(minutes % 60)
  return rest ? `${hours} soat ${rest} daq` : `${hours} soat`
}

function formatDate(value) {
  return `${Number(value.slice(8, 10))}-${MONTHS[Number(value.slice(5, 7)) - 1]}`
}

function hourLabel(hour) {
  return `${String(hour).padStart(2, "0")}:00`
}

function niceMax(value) {
  if (value <= 1) return 1
  const power = 10 ** Math.floor(Math.log10(value))
  const step = [1, 2, 5, 10].find((m) => m * power >= value)
  return step * power
}

function Analytics() {
  const [data, setData] = useState(null)
  const [analysis, setAnalysis] = useState(null)
  const [usage, setUsage] = useState(null)
  const [period, setPeriod] = useState("weekly")
  const [error, setError] = useState("")

  useEffect(() => {
    Promise.all([
      api.get("/analytics/dashboard/"),
      api.get("/analytics/analysis/").catch(() => null),
    ])
      .then(([dashboardResponse, analysisResponse]) => {
        setData(dashboardResponse.data)
        setAnalysis(analysisResponse?.data)
      })
      .catch(() => setError("Statistikani yuklab bo‘lmadi."))
  }, [])

  useEffect(() => {
    api
      .get("/analytics/usage/", { params: { period } })
      .then((response) => setUsage(response.data))
      .catch(() => setError("Grafik ma’lumotini yuklab bo‘lmadi."))
  }, [period])

  function changePeriod(key) {
    if (key === period) return
    setUsage(null)
    setPeriod(key)
  }

  const profile = data?.profile || {}
  const current = analysis?.[period]
  const compareText = PERIODS.find(([key]) => key === period)[2]

  return (
    <div className="min-h-screen bg-[#f6f8fc] pb-24 text-[#172033] lg:pb-0">
      <AppSidebar active="analytics" />

      <div className="lg:pl-64">
        <main className="mx-auto max-w-6xl px-4 py-7 md:px-8">
          <div className="flex flex-wrap items-end justify-between gap-4">
            <div>
              <h1 className="text-3xl font-bold tracking-tight">
                Tahlil
              </h1>
              <p className="mt-1 text-[#667085]">
                Qancha mashq qildingiz va qanday rivojlanyapsiz
              </p>
            </div>

            <div className="flex gap-1 rounded-xl border border-[#e5eaf2] bg-white p-1">
              {PERIODS.map(([key, label]) => (
                <button
                  key={key}
                  type="button"
                  onClick={() => changePeriod(key)}
                  className={`rounded-lg px-4 py-2 text-sm font-semibold transition ${
                    period === key
                      ? "bg-[#3457d5] text-white"
                      : "text-[#667085] hover:text-[#182033]"
                  }`}
                >
                  {label}
                </button>
              ))}
            </div>
          </div>

          {error && (
            <div className="mt-6 rounded-xl border border-red-200 bg-red-50 p-4 text-red-700">
              {error}
            </div>
          )}

          {!data && !error ? (
            <div className="flex min-h-80 items-center justify-center">
              <LoaderCircle className="animate-spin text-[#3457d5]" size={34} />
            </div>
          ) : (
            <>
              <section className="mt-6 grid gap-4 lg:grid-cols-3">
                <GoalCard
                  minutes={data?.daily?.minutes_practiced || 0}
                  goal={profile.daily_goal_minutes || 10}
                  streak={profile.streak || 0}
                />
                <LevelCard profile={profile} />
                <Card>
                  <CardTitle icon={Star} title="Tajriba ballari" />
                  <p className="mt-4 text-4xl font-bold">
                    {profile.xp || 0}
                    <span className="ml-1 text-base font-semibold text-[#667085]">
                      XP
                    </span>
                  </p>
                  {usage && (
                    <p className="mt-2 text-sm text-[#667085]">
                      Bu davrda +{usage.summary.current.xp} XP
                    </p>
                  )}
                </Card>
              </section>

              {!usage ? (
                <div className="flex h-64 items-center justify-center">
                  <LoaderCircle className="animate-spin text-[#3457d5]" size={28} />
                </div>
              ) : (
                <>
                  <p className="mt-8 text-sm font-semibold text-[#667085]">
                    {formatDate(usage.start)} – {formatDate(usage.end)}
                  </p>

                  <section className="mt-3 grid grid-cols-2 gap-3 lg:grid-cols-4">
                    {[
                      ["minutes", "Mashq vaqti", formatMinutes, " daq"],
                      ["speaking_minutes", "Gapirgan vaqtingiz", formatMinutes, " daq"],
                      ["sessions", "Sessiyalar", String, ""],
                      ["active_days", "Faol kunlar", String, " kun"],
                    ].map(([key, label, format, suffix]) => (
                      <KpiTile
                        key={key}
                        label={label}
                        value={format(usage.summary.current[key])}
                        current={usage.summary.current[key]}
                        previous={usage.summary.previous[key]}
                        compareText={compareText}
                        suffix={suffix}
                      />
                    ))}
                  </section>

                  <section className="mt-4 grid gap-4 lg:grid-cols-2">
                    <Card>
                      <ChartTitle
                        title={
                          period === "weekly"
                            ? "Har kuni qancha mashq qildingiz"
                            : "Mashq kalendari"
                        }
                        hint={
                          period === "weekly"
                            ? "Kunlar bo‘yicha daqiqalar"
                            : "Har bir kun — mashq qilingan daqiqalar"
                        }
                      />
                      {period === "weekly" ? (
                        <BarChart
                          items={usage.days}
                          isActive={(day) => day.date === todayKey()}
                          tooltip={(day) => formatDate(day.date)}
                          label={(day, index) => WEEK_DAYS[index]}
                        />
                      ) : (
                        <CalendarHeatmap
                          days={usage.days}
                          goal={profile.daily_goal_minutes || 10}
                        />
                      )}
                    </Card>

                    <Card>
                      <ChartTitle
                        title="Qaysi soatlarda mashq qilasiz"
                        hint={bestHourText(usage.hours)}
                      />
                      <BarChart
                        items={usage.hours}
                        tooltip={(hour) =>
                          `${hourLabel(hour.hour)} – ${hourLabel((hour.hour + 1) % 24)}`
                        }
                        label={(hour) =>
                          hour.hour % 6 === 0 ? hourLabel(hour.hour) : ""
                        }
                      />
                    </Card>
                  </section>
                </>
              )}

              <SkillsSection current={current} compareText={compareText} />
            </>
          )}
        </main>
      </div>
    </div>
  )
}

function todayKey() {
  return new Date().toLocaleDateString("sv-SE")
}

function bestHourText(hours) {
  const best = hours.reduce(
    (top, hour) => (hour.minutes > (top?.minutes || 0) ? hour : top),
    null
  )

  return best
    ? `Eng faol vaqtingiz: ${hourLabel(best.hour)} – ${hourLabel((best.hour + 1) % 24)}`
    : "Sessiya boshlangan soat bo‘yicha daqiqalar"
}

function Card({ children, className = "" }) {
  return (
    <article
      className={`rounded-[20px] border border-[#e5eaf2] bg-white p-5 shadow-[0_6px_22px_rgba(31,54,91,0.04)] sm:p-6 ${className}`}
    >
      {children}
    </article>
  )
}

function CardTitle({ icon: Icon, title }) {
  return (
    <p className="flex items-center gap-2 text-sm font-semibold text-[#667085]">
      <Icon size={17} className="text-[#3457d5]" />
      {title}
    </p>
  )
}

function ChartTitle({ title, hint }) {
  return (
    <div className="mb-5">
      <h2 className="font-bold">{title}</h2>
      <p className="mt-0.5 text-sm text-[#667085]">{hint}</p>
    </div>
  )
}

// Kunlik maqsad halqasi va streak: avval rag'bat, keyin keyingi qadam
function GoalCard({ minutes, goal, streak }) {
  const percent = Math.min(minutes / goal, 1)
  const radius = 42
  const circle = 2 * Math.PI * radius
  const done = minutes >= goal

  return (
    <Card className="flex items-center gap-5">
      <div className="relative h-28 w-28 shrink-0">
        <svg viewBox="0 0 100 100" className="h-full w-full -rotate-90">
          <circle cx="50" cy="50" r={radius} fill="none" stroke="#e8ecf4" strokeWidth="9" />
          <circle
            cx="50"
            cy="50"
            r={radius}
            fill="none"
            stroke="#3457d5"
            strokeWidth="9"
            strokeLinecap="round"
            strokeDasharray={circle}
            strokeDashoffset={circle * (1 - percent)}
            className="transition-all duration-700"
          />
        </svg>
        <div className="absolute inset-0 flex flex-col items-center justify-center">
          <span className="text-2xl font-bold">{minutes}</span>
          <span className="text-xs text-[#667085]">/ {goal} daq</span>
        </div>
      </div>

      <div>
        <CardTitle icon={Target} title="Bugungi maqsad" />
        <p className="mt-2 font-semibold leading-6">
          {done
            ? "Maqsad bajarildi, zo‘r!"
            : minutes > 0
              ? `Yana ${goal - minutes} daqiqa qoldi`
              : `Bugun ${goal} daqiqa mashq qiling`}
        </p>
        <p className="mt-2 flex items-center gap-1.5 text-sm font-semibold text-[#c2410c]">
          <Flame size={16} />
          {streak > 0 ? `${streak} kun ketma-ket` : "Streakni bugun boshlang"}
        </p>
      </div>
    </Card>
  )
}

function LevelCard({ profile }) {
  const total = profile.lessons_total || 0
  const mastered = profile.lessons_mastered || 0
  const percent = total ? (mastered / total) * 100 : 0

  return (
    <Card>
      <CardTitle icon={BookOpen} title="Darajangiz" />
      <p className="mt-3 text-2xl font-bold">
        {profile.current_stage || "Aniqlanmagan"}
      </p>
      {total > 0 ? (
        <>
          <div className="mt-4 h-2.5 overflow-hidden rounded-full bg-[#e8ecf4]">
            <div
              className="h-full rounded-full bg-[#3457d5] transition-all duration-700"
              style={{ width: `${percent}%` }}
            />
          </div>
          <p className="mt-2 text-sm text-[#667085]">
            {mastered} / {total} dars o‘zlashtirildi
          </p>
          <Link
            to="/lessons"
            className="mt-3 inline-block text-sm font-bold text-[#3457d5] hover:underline"
          >
            Keyingi darsga o‘tish →
          </Link>
        </>
      ) : (
        <Link
          to="/speaking?mode=placement"
          className="mt-3 inline-block text-sm font-bold text-[#3457d5] hover:underline"
        >
          Darajani aniqlash testi →
        </Link>
      )}
    </Card>
  )
}

// O'zgarish rang + belgi bilan ko'rsatiladi (faqat rangga tayanmaydi)
function Delta({ current, previous, compareText, suffix = "" }) {
  if (current === null || current === undefined) return null

  const diff = current - (previous || 0)
  let tone = "text-[#667085]"
  let Icon = Minus
  let text = "o‘zgarishsiz"

  if (!previous && current > 0) {
    tone = "text-[#15803d]"
    Icon = ArrowUpRight
    text = "yangi natija"
  } else if (diff > 0) {
    tone = "text-[#15803d]"
    Icon = ArrowUpRight
    text = `+${diff}${suffix}`
  } else if (diff < 0) {
    tone = "text-[#b42318]"
    Icon = ArrowDownRight
    text = `${diff}${suffix}`
  }

  return (
    <p className="mt-1 flex flex-wrap items-center gap-1 text-xs">
      <span className={`flex items-center font-bold ${tone}`}>
        <Icon size={14} />
        {text}
      </span>
      <span className="text-[#98a2b3]">{compareText}</span>
    </p>
  )
}

function KpiTile({ label, value, current, previous, compareText, suffix }) {
  return (
    <Card className="!p-4 sm:!p-5">
      <p className="text-sm font-semibold text-[#667085]">{label}</p>
      <p className="mt-1.5 text-2xl font-bold">{value}</p>
      <Delta
        current={current}
        previous={previous}
        compareText={compareText}
        suffix={suffix}
      />
    </Card>
  )
}

// Oylik mashq kalendari: bitta rangning to'qligi = daqiqalar
function CalendarHeatmap({ days, goal }) {
  const first = new Date(`${days[0].date}T00:00:00`)
  const offset = (first.getDay() + 6) % 7
  const today = todayKey()

  function shade(minutes) {
    if (!minutes) return "bg-[#eef1f6] text-[#98a2b3]"
    if (minutes < goal / 2) return "bg-[#c9d5fb] text-[#1f3fae]"
    if (minutes < goal) return "bg-[#8aa3f2] text-white"
    return "bg-[#3457d5] text-white"
  }

  return (
    <div>
      <div className="grid grid-cols-7 gap-1.5 text-center text-[11px] font-semibold text-[#98a2b3]">
        {WEEK_DAYS.map((day) => (
          <span key={day}>{day}</span>
        ))}
      </div>
      <div className="mt-1.5 grid grid-cols-7 gap-1.5">
        {Array.from({ length: offset }, (_, index) => (
          <span key={`blank-${index}`} />
        ))}
        {days.map((day) => (
          <div
            key={day.date}
            tabIndex={0}
            className={`group relative flex aspect-square items-center justify-center rounded-lg text-xs font-semibold outline-none ${shade(day.minutes)} ${
              day.date === today ? "ring-2 ring-[#182033] ring-offset-1" : ""
            }`}
          >
            {Number(day.date.slice(8, 10))}
            <span className="pointer-events-none absolute bottom-full left-1/2 z-10 mb-1.5 hidden -translate-x-1/2 whitespace-nowrap rounded-lg bg-[#182033] px-2.5 py-1.5 text-xs font-normal text-white shadow-lg group-hover:block group-focus:block">
              {formatDate(day.date)}: {formatMinutes(day.minutes)}
            </span>
          </div>
        ))}
      </div>
      <div className="mt-4 flex flex-wrap items-center gap-3 text-xs text-[#667085]">
        {[
          ["bg-[#eef1f6]", "Mashq yo‘q"],
          ["bg-[#c9d5fb]", "Biroz"],
          ["bg-[#8aa3f2]", "Maqsadga yaqin"],
          ["bg-[#3457d5]", "Maqsad bajarildi"],
        ].map(([color, text]) => (
          <span key={text} className="flex items-center gap-1.5">
            <span className={`h-3 w-3 rounded ${color}`} />
            {text}
          </span>
        ))}
      </div>
    </div>
  )
}

function BarChart({ items, label, tooltip, isActive = () => false }) {
  const max = niceMax(Math.max(...items.map((item) => item.minutes), 0))
  const empty = items.every((item) => item.sessions === 0)

  return (
    <div>
      <div className="flex h-44 gap-2">
        <div className="flex w-7 shrink-0 flex-col justify-between text-right text-[11px] text-[#98a2b3]">
          <span>{max}</span>
          <span>{max / 2}</span>
          <span>0</span>
        </div>

        <div className="relative flex-1">
          {[0, 50, 100].map((top) => (
            <div
              key={top}
              className="absolute inset-x-0 border-t border-dashed border-[#eef1f5]"
              style={{ top: `${top}%` }}
            />
          ))}

          <div className="absolute inset-0 flex items-end gap-[2px] sm:gap-1">
            {items.map((item, index) => (
              <div
                key={index}
                tabIndex={item.sessions ? 0 : -1}
                className="group relative flex h-full flex-1 items-end justify-center outline-none"
              >
                <div
                  className={`w-full max-w-9 rounded-t-[4px] transition-colors ${
                    item.minutes
                      ? isActive(item)
                        ? "bg-[#1f3fae]"
                        : "bg-[#3457d5] group-hover:bg-[#1f3fae] group-focus:bg-[#1f3fae]"
                      : "bg-[#e8ebf0]"
                  }`}
                  style={{
                    height: item.minutes
                      ? `max(4px, ${(item.minutes / max) * 100}%)`
                      : "2px",
                  }}
                />

                {item.sessions > 0 && (
                  <div
                    className={`pointer-events-none absolute bottom-full z-10 mb-2 hidden whitespace-nowrap ${
                      index < items.length / 2 ? "left-0" : "right-0"
                    } rounded-xl bg-[#182033] px-3 py-2 text-xs text-white shadow-lg group-hover:block group-focus:block`}
                  >
                    <p className="font-semibold">{tooltip(item)}</p>
                    <p className="mt-0.5 text-[#cbd2dd]">
                      {formatMinutes(item.minutes)} · {item.sessions} sessiya
                    </p>
                  </div>
                )}
              </div>
            ))}
          </div>

          {empty && (
            <p className="absolute inset-0 flex items-center justify-center text-sm text-[#98a2b3]">
              Bu davrda hali mashq qilinmagan
            </p>
          )}
        </div>
      </div>

      <div className="ml-9 mt-2 flex gap-[2px] sm:gap-1">
        {items.map((item, index) => (
          <span
            key={index}
            className={`flex-1 text-center text-[10px] sm:text-[11px] ${
              isActive(item) ? "font-bold text-[#182033]" : "text-[#98a2b3]"
            }`}
          >
            {label(item, index)}
          </span>
        ))}
      </div>
    </div>
  )
}

function SkillsSection({ current, compareText }) {
  if (!current) return null

  const scores = current.scores
  const previous = current.previous_scores || {}

  return (
    <section className="mt-4 grid gap-4 lg:grid-cols-5">
      <Card className="lg:col-span-3">
        <ChartTitle
          title="Ko‘nikmalaringiz"
          hint="AI baholagan mashg‘ulotlar o‘rtachasi (0–100)"
        />

        {!scores ? (
          <p className="py-8 text-center text-sm text-[#98a2b3]">
            Bu davrda baholangan mashg‘ulot yo‘q. Bitta dars yoki
            ovozli mashq qiling — natija shu yerda chiqadi.
          </p>
        ) : (
          <div className="space-y-5">
            {Object.entries(SKILLS).map(([key, label]) => {
              const value = scores[key]
              const weakest = key === current.weakest_skill

              return (
                <div key={key}>
                  <div className="flex items-baseline justify-between gap-3">
                    <p className="font-semibold">
                      {label}
                      {weakest && (
                        <span className="ml-2 rounded-full bg-[#fff4e5] px-2 py-0.5 text-xs font-bold text-[#b54708]">
                          E’tibor bering
                        </span>
                      )}
                    </p>
                    <p className="text-lg font-bold">
                      {value ?? "—"}
                    </p>
                  </div>
                  <div className="mt-2 h-2.5 overflow-hidden rounded-full bg-[#e8ecf4]">
                    <div
                      className="h-full rounded-full bg-[#3457d5] transition-all duration-700"
                      style={{ width: `${value || 0}%` }}
                    />
                  </div>
                  {value === null ? (
                    <p className="mt-1 text-xs text-[#98a2b3]">
                      Ovozli darsda audio bo‘lganda baholanadi
                    </p>
                  ) : (
                    <Delta
                      current={value}
                      previous={previous[key]}
                      compareText={compareText}
                      suffix=" ball"
                    />
                  )}
                </div>
              )
            })}
          </div>
        )}
      </Card>

      <Card className="lg:col-span-2">
        <ChartTitle
          title="Keyingi qadam"
          hint={MISTAKES_STATUS[current.mistakes.status]}
        />

        <ul className="space-y-3">
          {current.recommendations.map((recommendation) => (
            <li
              key={recommendation}
              className="rounded-xl bg-[#f3f6ff] p-3.5 text-sm leading-6"
            >
              {recommendation}
            </li>
          ))}
        </ul>

        {current.mistakes.recent_mistakes.length > 0 && (
          <div className="mt-5">
            <p className="text-sm font-bold">Oxirgi xatolar</p>
            <ul className="mt-2 list-disc space-y-1 pl-5 text-sm leading-6 text-[#667085]">
              {current.mistakes.recent_mistakes.map((mistake) => (
                <li key={mistake}>{mistake}</li>
              ))}
            </ul>
          </div>
        )}

        <div className="mt-5 flex flex-wrap gap-2">
          <Link
            to="/lessons"
            className="inline-flex items-center gap-2 rounded-xl bg-[#3457d5] px-4 py-2.5 text-sm font-bold text-white hover:bg-[#2948bd]"
          >
            <BookOpen size={16} />
            Darsni davom ettirish
          </Link>
          <Link
            to="/speaking"
            className="inline-flex items-center gap-2 rounded-xl border border-[#dfe5ef] px-4 py-2.5 text-sm font-bold text-[#344054] hover:border-[#3457d5]"
          >
            <Mic size={16} />
            Ovozli mashq
          </Link>
        </div>
      </Card>
    </section>
  )
}

export default Analytics
