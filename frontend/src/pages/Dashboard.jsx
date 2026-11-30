import { useEffect, useMemo, useState } from "react"
import { Link } from "react-router-dom"
import {
  BarChart3,
  BookOpen,
  CheckCircle2,
  ChevronRight,
  Flame,
  Headphones,
  LoaderCircle,
  LockKeyhole,
  MessageCircle,
  Mic,
  PlayCircle,
  RotateCcw,
  SpellCheck,
  Star,
  Target,
  User,
} from "lucide-react"
import AppSidebar from "../components/AppSidebar"
import api from "../services/api"

function Dashboard() {
  const [data, setData] = useState(null)
  const [curriculum, setCurriculum] = useState(null)
  const [placementRequired, setPlacementRequired] =
    useState(false)
  const [stageExam, setStageExam] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState("")

  useEffect(() => {
    let active = true

    async function loadDashboard() {
      setLoading(true)
      setError("")

      const [dashboardResult, curriculumResult, examResult] =
        await Promise.allSettled([
          api.get("/analytics/dashboard/"),
          api.get("/levels/api/curriculum/"),
          api.get("/levels/api/stage-exam/status/"),
        ])

      if (!active) return

      if (dashboardResult.status === "fulfilled") {
        setData(dashboardResult.value.data)
      } else {
        setError(
          "Dashboard ma’lumotlarini yuklab bo‘lmadi."
        )
      }

      if (curriculumResult.status === "fulfilled") {
        setCurriculum(curriculumResult.value.data)
        setPlacementRequired(false)
      } else {
        const status =
          curriculumResult.reason.response?.status

        if (status === 409) {
          setPlacementRequired(true)
        } else {
          setError((current) =>
            current ||
            "O‘quv dasturini yuklab bo‘lmadi."
          )
        }
      }

      if (examResult.status === "fulfilled") {
        setStageExam(examResult.value.data)
      }

      setLoading(false)
    }

    loadDashboard()

    return () => {
      active = false
    }
  }, [])

  const profile = data?.profile || {}
  const daily = data?.daily || {}
  const weekly = data?.weekly || {}
  const monthly = data?.monthly || {}
  const lessons = curriculum?.stage?.lessons || []
  const progress = curriculum?.progress || []

  const progressByLesson = useMemo(
    () =>
      new Map(
        progress.map((item) => [
          Number(item.lesson),
          item,
        ])
      ),
    [progress]
  )

  const masteredCount = progress.filter(
    (item) => item.status === "mastered"
  ).length

  const nextLesson = lessons.find((lesson) => {
    const lessonProgress = progressByLesson.get(
      Number(lesson.id)
    )

    return (
      lessonProgress?.status === "available" ||
      lessonProgress?.status === "in_progress"
    )
  })

  const stageName =
    curriculum?.stage?.name ||
    profile.current_stage ||
    "Beginner"

  // Ma'lumot yuklanmaguncha yoki yuklanmay qolganda soxta zaxira
  // qiymatlarni ("Beginner", "o'quvchi") ko'rsatmaymiz.
  if (loading && !data) {
    return (
      <div className="min-h-screen bg-[#f6f8fc] text-[#172033] lg:pl-64">
        <AppSidebar active="dashboard" />
        <div className="flex min-h-screen items-center justify-center">
          <LoaderCircle
            size={34}
            className="animate-spin text-[#1769ff]"
          />
        </div>
      </div>
    )
  }

  if (!data) {
    return (
      <div className="min-h-screen bg-[#f6f8fc] text-[#172033] lg:pl-64">
        <AppSidebar active="dashboard" />
        <div className="flex min-h-screen items-center justify-center px-5">
          <div className="max-w-md rounded-[20px] border border-[#e5eaf2] bg-white p-8 text-center shadow-sm">
            <p className="text-lg font-bold">
              Ma’lumotlar yuklanmadi
            </p>
            <p className="mt-2 leading-7 text-[#667085]">
              {error ||
                "Server hozir band bo‘lishi mumkin. Biroz kutib qayta urinib ko‘ring."}
            </p>
            <button
              type="button"
              onClick={() => window.location.reload()}
              className="mt-5 inline-flex items-center gap-2 rounded-xl bg-[#1769ff] px-5 py-2.5 font-bold text-white transition hover:bg-[#0758e8]"
            >
              <RotateCcw size={17} />
              Qayta urinish
            </button>
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-[#f6f8fc] pb-24 text-[#172033] lg:pb-0">
      <AppSidebar active="dashboard" />

      <div className="lg:pl-64">
        <header className="sticky top-0 z-30 border-b border-[#e8ecf3] bg-white/95 backdrop-blur">
          <div className="mx-auto flex min-h-20 max-w-7xl items-center justify-between gap-4 px-5 md:px-8">
            <div className="flex items-center gap-3">
              <span className="flex h-10 w-10 items-center justify-center rounded-xl bg-[#1769ff] text-white lg:hidden">
                <Mic size={19} />
              </span>
              <div>
                <h1 className="text-xl font-bold">
                  Bosh sahifa
                </h1>
                <p className="hidden text-sm text-[#7b8498] sm:block">
                  Bugungi o‘quv rejangiz va natijalaringiz
                </p>
              </div>
            </div>

            <Link
              to="/profile"
              className="flex items-center gap-3 rounded-xl border border-[#e7ebf2] bg-white px-3 py-2 shadow-sm"
            >
              <span className="flex h-9 w-9 items-center justify-center rounded-full bg-[#1769ff] font-bold text-white">
                {(profile.username || "M")
                  .charAt(0)
                  .toUpperCase()}
              </span>
              <span className="hidden text-sm font-bold sm:block">
                {profile.username || "Munira"}
              </span>
              <ChevronRight size={16} className="text-[#9aa3b5]" />
            </Link>
          </div>
        </header>

        <main className="mx-auto max-w-7xl px-5 py-7 md:px-8 md:py-8">
        <section className="overflow-hidden rounded-[24px] border border-[#e5eaf2] bg-white px-6 py-7 shadow-[0_8px_30px_rgba(31,54,91,0.06)] md:px-8 md:py-9">
          <div className="grid gap-7 lg:grid-cols-[1.2fr_0.8fr] lg:items-end">
            <div>
              <span className="inline-flex items-center rounded-full bg-[#edf4ff] px-3 py-1.5 text-sm font-bold text-[#1769ff]">
                {stageName} daraja
              </span>
              <h2 className="mt-4 max-w-2xl text-3xl font-bold tracking-tight text-[#111a2d] md:text-4xl">
                Salom, {profile.username || "o‘quvchi"}!
              </h2>
              <p className="mt-3 max-w-xl leading-7 text-[#707b91]">
                Bugun bitta ko‘nikmani amalda ishlatamiz.
                SpeakAI siz bilgan narsani qayta o‘rgatmaydi.
              </p>
            </div>

            <div className="flex flex-col gap-3 sm:flex-row lg:justify-end">
              {placementRequired ? (
                <PrimaryAction
                  to="/speaking?mode=placement"
                  icon={Target}
                  label="Darajani aniqlash"
                />
              ) : nextLesson ? (
                <PrimaryAction
                  to={`/speaking?lesson=${nextLesson.id}`}
                  icon={PlayCircle}
                  label={
                    progressByLesson.get(
                      Number(nextLesson.id)
                    )?.status === "in_progress"
                      ? "Darsni davom ettirish"
                      : "Bugungi darsni boshlash"
                  }
                />
              ) : stageExam?.exam_available ? (
                <PrimaryAction
                  to="/speaking?mode=stage-exam"
                  icon={Star}
                  label="Bosqich imtihoni"
                />
              ) : null}

              {!placementRequired && (
                <Link
                  to="/speaking"
                  className="inline-flex items-center justify-center gap-2 rounded-xl border border-[#dfe5ef] bg-white px-5 py-3.5 font-bold text-[#3d4960] transition hover:border-[#1769ff] hover:text-[#1769ff]"
                >
                  <Headphones size={19} />
                  Erkin suhbat
                </Link>
              )}
            </div>
          </div>
        </section>

        {error && (
          <div className="mt-7 rounded-xl border border-red-200 bg-red-50 p-4 text-red-700">
            {error}
          </div>
        )}

        <section className="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          <StatCard
            icon={Star}
            title="Umumiy XP"
            value={profile.xp || 0}
            color="bg-[#edf0ff] text-[#3457d5]"
          />
          <StatCard
            icon={Flame}
            title="Kunlik streak"
            value={`${profile.streak || 0} kun`}
            color="bg-orange-50 text-orange-600"
          />
          <PeriodStatCard
            icon={Target}
            title="Mashq vaqti"
            color="bg-purple-50 text-purple-600"
            values={[daily, weekly, monthly].map(
              (item) => `${item.minutes_practiced || 0} daq`
            )}
          />
          <PeriodStatCard
            icon={MessageCircle}
            title="Sessiyalar"
            color="bg-emerald-50 text-emerald-600"
            values={[daily, weekly, monthly].map(
              (item) => item.total_sessions || 0
            )}
          />
        </section>

        {placementRequired && (
          <section className="mt-8 rounded-3xl border border-[#d9e0ff] bg-white p-7">
            <div className="flex flex-col justify-between gap-5 md:flex-row md:items-center">
              <div>
                <p className="font-semibold text-[#3457d5]">
                  Birinchi qadam
                </p>
                <h2 className="mt-1 text-2xl font-bold text-[#182033]">
                  Darajangizni aniqlaymiz
                </h2>
                <p className="mt-2 max-w-2xl leading-7 text-[#667085]">
                  10 ta speaking savoli orqali sizga mos
                  boshlang‘ich bosqich tanlanadi.
                </p>
              </div>
              <Link
                to="/speaking?mode=placement"
                className="inline-flex items-center justify-center gap-2 rounded-2xl bg-[#3457d5] px-6 py-3.5 font-bold text-white"
              >
                Testni boshlash
                <ChevronRight size={19} />
              </Link>
            </div>
          </section>
        )}

        {!placementRequired && lessons.length > 0 && (
          <section
            id="lessons"
            className="mt-7 scroll-mt-24 rounded-[24px] border border-[#e5eaf2] bg-white p-6 shadow-[0_8px_30px_rgba(31,54,91,0.05)] md:p-7"
          >
            <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-end">
              <div>
                <p className="text-sm font-semibold text-[#3457d5]">
                  {curriculum.stage.name}
                </p>
                <h2 className="mt-1 text-2xl font-bold text-[#182033]">
                  Darslar yo‘li
                </h2>
                <p className="mt-2 text-[#667085]">
                  Avvalgi dars o‘zlashtirilgach, keyingisi
                  ochiladi.
                </p>
              </div>

              <div className="min-w-48">
                <div className="flex justify-between text-sm font-semibold text-[#667085]">
                  <span>Jarayon</span>
                  <span>
                    {masteredCount}/{lessons.length}
                  </span>
                </div>
                <div className="mt-2 h-2.5 overflow-hidden rounded-full bg-[#edf0f5]">
                  <div
                    className="h-full rounded-full bg-[#3457d5]"
                    style={{
                      width: `${
                        lessons.length
                          ? (masteredCount /
                              lessons.length) *
                            100
                          : 0
                      }%`,
                    }}
                  />
                </div>
              </div>
            </div>

            <div className="mt-6 grid gap-5 lg:grid-cols-[1fr_auto] lg:items-stretch">
              {nextLesson ? (
                <LessonCard
                  lesson={nextLesson}
                  progress={progressByLesson.get(
                    Number(nextLesson.id)
                  )}
                />
              ) : (
                <div className="rounded-[22px] border border-emerald-200 bg-emerald-50 p-6">
                  <p className="font-bold text-emerald-800">
                    Barcha darslar yakunlandi
                  </p>
                  <p className="mt-2 text-sm leading-6 text-emerald-700">
                    Endi bosqich imtihonini boshlashingiz
                    mumkin.
                  </p>
                </div>
              )}

              <Link
                to="/lessons"
                className="flex min-w-52 items-center justify-center gap-2 rounded-[22px] border border-[#dce7fb] bg-[#f3f7ff] px-6 py-5 font-bold text-[#1769ff] transition hover:border-[#1769ff]"
              >
                Barcha darslarni ko‘rish
                <ChevronRight size={18} />
              </Link>
            </div>
          </section>
        )}

        <section className="mt-7 grid gap-4 sm:grid-cols-3">
          <PracticeCard
            to="/grammar"
            icon={SpellCheck}
            title="Grammatika"
            text="Qoidalarni hayotiy misollar bilan o‘rganing va gap tuzing"
            color="bg-[#eef4ff] text-[#1769ff]"
          />
          <PracticeCard
            to="/speaking"
            icon={Mic}
            title="Ovozli mashq"
            text="AI ustoz bilan gaplashib speaking ko‘nikmangizni oshiring"
            color="bg-emerald-50 text-emerald-600"
          />
          <PracticeCard
            to="/chat"
            icon={MessageCircle}
            title="Chatbot"
            text="Yozma savol bering, ustoz tushuntirib beradi"
            color="bg-purple-50 text-purple-600"
          />
        </section>

        <section className="mt-8 grid gap-6 lg:grid-cols-[1.4fr_0.6fr]">
          <div className="rounded-[24px] border border-[#e5eaf2] bg-white p-7 shadow-[0_8px_30px_rgba(31,54,91,0.05)]">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-semibold text-[#667085]">
                  Haftalik faoliyat
                </p>
                <h2 className="mt-1 text-2xl font-bold text-[#182033]">
                  Speaking natijalari
                </h2>
              </div>
              <BarChart3 className="text-[#3457d5]" />
            </div>

            <div className="mt-8 grid gap-5 sm:grid-cols-3">
              <MiniStat
                label="Sessiyalar"
                value={weekly.total_sessions || 0}
              />
              <MiniStat
                label="Xabarlar"
                value={weekly.total_messages || 0}
              />
              <MiniStat
                label="Mashq vaqti"
                value={`${weekly.minutes_practiced || 0} min`}
              />
            </div>

            <Link
              to="/analytics"
              className="mt-7 inline-flex font-bold text-[#3457d5]"
            >
              Batafsil tahlil →
            </Link>
          </div>

          <div className="relative overflow-hidden rounded-[24px] border border-[#dfe8fa] bg-[#f3f7ff] p-7">
            <Target size={29} className="text-[#1769ff]" />
            <h2 className="mt-5 text-2xl font-bold text-[#172033]">
              Kunlik maqsad
            </h2>
            <p className="mt-3 leading-7 text-[#707b91]">
              Har kuni kamida{" "}
              {profile.daily_goal_minutes || 10} daqiqa
              ingliz tilida gapiring.
            </p>
            <div className="mt-7 h-3 overflow-hidden rounded-full bg-[#dce7fb]">
              <div
                className="h-full rounded-full bg-[#1769ff]"
                style={{
                  width: `${Math.min(
                    ((daily.minutes_practiced || 0) /
                      (profile.daily_goal_minutes || 10)) *
                      100,
                    100
                  )}%`,
                }}
              />
            </div>
          </div>
        </section>

        {loading && !data && (
          <p className="mt-8 text-center text-[#667085]">
            Ma’lumotlar yuklanmoqda...
          </p>
        )}
      </main>
      </div>
    </div>
  )
}

function LessonCard({ lesson, progress }) {
  const status = progress?.status || "locked"
  const locked = status === "locked"
  const mastered = status === "mastered"
  const inProgress = status === "in_progress"

  const card = (
    <article
      className={`group h-full rounded-[24px] border p-5 transition duration-300 ${
        locked
          ? "border-[#eceef2] bg-[#f8f9fb] text-[#98a2b3]"
          : mastered
            ? "border-emerald-200 bg-emerald-50/50 hover:-translate-y-1 hover:border-emerald-300 hover:shadow-lg"
            : "border-slate-200 bg-white hover:-translate-y-1 hover:border-indigo-300 hover:shadow-xl hover:shadow-indigo-100/70"
      }`}
    >
      <div className="flex items-start justify-between gap-3">
        <span
          className={`flex h-10 w-10 items-center justify-center rounded-xl ${
            locked
              ? "bg-[#eceef2]"
              : mastered
                ? "bg-emerald-100 text-emerald-700"
                : "bg-[#edf0ff] text-[#3457d5]"
          }`}
        >
          {locked ? (
            <LockKeyhole size={19} />
          ) : mastered ? (
            <CheckCircle2 size={20} />
          ) : (
            <BookOpen size={20} />
          )}
        </span>

        <span className="rounded-full bg-white px-2.5 py-1 text-xs font-bold text-[#667085]">
          {lesson.number}-dars
        </span>
      </div>

      <h3 className="mt-4 text-lg font-bold text-[#182033]">
        {lesson.title}
      </h3>
      <p className="mt-2 line-clamp-2 text-sm leading-6 text-[#667085]">
        {lesson.description || lesson.objective}
      </p>

      <div className="mt-4 flex items-center justify-between">
        <span
          className={`text-sm font-bold ${
            mastered
              ? "text-emerald-700"
              : inProgress
                ? "text-[#3457d5]"
                : locked
                  ? "text-[#98a2b3]"
                  : "text-[#3457d5]"
          }`}
        >
          {mastered
            ? `${progress.best_score || 0}% · Takrorlash`
            : inProgress
              ? "Davom ettirish"
              : locked
                ? "Yopiq"
                : "Boshlash"}
        </span>
        {!locked && <ChevronRight size={18} />}
      </div>
    </article>
  )

  if (locked) return card

  return (
    <Link to={`/speaking?lesson=${lesson.id}`}>
      {card}
    </Link>
  )
}

function PracticeCard({ to, icon: Icon, title, text, color }) {
  return (
    <Link
      to={to}
      className="group flex flex-col rounded-[22px] border border-[#e5eaf2] bg-white p-6 shadow-[0_6px_22px_rgba(31,54,91,0.05)] transition hover:-translate-y-0.5 hover:border-[#cbdcff]"
    >
      <div className="flex items-center justify-between">
        <span
          className={`flex h-11 w-11 items-center justify-center rounded-xl ${color}`}
        >
          <Icon size={21} />
        </span>
        <ChevronRight
          size={18}
          className="text-[#98a2b3] group-hover:text-[#1769ff]"
        />
      </div>
      <p className="mt-5 text-lg font-bold text-[#182033]">{title}</p>
      <p className="mt-1 text-sm leading-6 text-[#667085]">{text}</p>
    </Link>
  )
}

function StatCard({ icon: Icon, title, value, color }) {
  return (
    <article className="rounded-[22px] border border-[#e5eaf2] bg-white p-6 shadow-[0_6px_22px_rgba(31,54,91,0.05)] transition hover:-translate-y-0.5 hover:border-[#cbdcff]">
      <div
        className={`flex h-11 w-11 items-center justify-center rounded-xl ${color}`}
      >
        <Icon size={21} />
      </div>
      <p className="mt-5 text-sm font-semibold text-[#667085]">
        {title}
      </p>
      <p className="mt-1 text-3xl font-bold text-[#182033]">
        {value}
      </p>
    </article>
  )
}

// Bugun / shu hafta / shu oy jami qiymatlari bitta kartada
function PeriodStatCard({ icon: Icon, title, values, color }) {
  return (
    <article className="rounded-[22px] border border-[#e5eaf2] bg-white p-6 shadow-[0_6px_22px_rgba(31,54,91,0.05)] transition hover:-translate-y-0.5 hover:border-[#cbdcff]">
      <div
        className={`flex h-11 w-11 items-center justify-center rounded-xl ${color}`}
      >
        <Icon size={21} />
      </div>
      <p className="mt-5 text-sm font-semibold text-[#667085]">
        {title}
      </p>
      <div className="mt-2 grid grid-cols-3 gap-2">
        {["Bugun", "Hafta", "Oy"].map((label, index) => (
          <div key={label}>
            <p className="text-xl font-bold text-[#182033]">
              {values[index]}
            </p>
            <p className="text-xs text-[#98a2b3]">{label}</p>
          </div>
        ))}
      </div>
    </article>
  )
}

function MiniStat({ label, value }) {
  return (
    <div className="rounded-2xl bg-[#f7f8fa] p-5">
      <p className="text-sm text-[#667085]">{label}</p>
      <p className="mt-2 text-2xl font-bold text-[#182033]">
        {value}
      </p>
    </div>
  )
}

function PrimaryAction({ to, icon: Icon, label }) {
  return (
    <Link
      to={to}
      className="inline-flex items-center justify-center gap-2 rounded-xl bg-[#1769ff] px-5 py-3.5 font-bold text-white shadow-md shadow-blue-200 transition hover:bg-[#0758e8]"
    >
      <Icon size={19} />
      {label}
    </Link>
  )
}

export default Dashboard
