import { useEffect, useState } from "react"
import { Link } from "react-router-dom"
import {
  ArrowLeft,
  BarChart3,
  CalendarDays,
  Clock3,
  LoaderCircle,
  MessageCircle,
  Star,
  Target,
} from "lucide-react"
import api from "../services/api"

function Analytics() {
  const [data, setData] = useState(null)
  const [error, setError] = useState("")

  useEffect(() => {
    async function loadAnalytics() {
      try {
        const response = await api.get("/analytics/api/dashboard/")
        setData(response.data)
      } catch {
        setError("Statistikani yuklab bo‘lmadi.")
      }
    }

    loadAnalytics()
  }, [])

  if (!data && !error) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-[#f5f7fb]">
        <LoaderCircle className="animate-spin text-[#3457d5]" size={36} />
      </div>
    )
  }

  const profile = data?.profile || {}
  const daily = data?.daily || {}
  const weekly = data?.weekly || {}
  const monthly = data?.monthly || {}

  const dailyGoal = profile.daily_goal_minutes || 10
  const dailyMinutes = daily.minutes_practiced || 0
  const goalPercent = Math.min((dailyMinutes / dailyGoal) * 100, 100)

  return (
    <div className="min-h-screen bg-[#f5f7fb]">
      <header className="border-b border-[#e4e7ec] bg-white">
        <div className="mx-auto flex h-20 max-w-7xl items-center justify-between px-5 md:px-8">
          <Link
            to="/dashboard"
            className="flex items-center gap-2 font-semibold text-[#667085]"
          >
            <ArrowLeft size={19} />
            Dashboard
          </Link>

          <div className="flex items-center gap-3">
            <span className="flex h-10 w-10 items-center justify-center rounded-xl bg-[#3457d5] text-white">
              <BarChart3 size={20} />
            </span>
            <span className="text-xl font-bold text-[#182033]">Natijalar</span>
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-7xl px-5 py-10 md:px-8">
        <div>
          <p className="font-bold text-[#3457d5]">PROGRESS ANALYTICS</p>
          <h1 className="mt-2 text-4xl font-bold text-[#182033]">
            Speaking rivojlanishingiz
          </h1>
          <p className="mt-3 text-[#667085]">
            Kunlik, haftalik va oylik mashg‘ulot natijalaringiz.
          </p>
        </div>

        {error && (
          <div className="mt-7 rounded-xl border border-red-200 bg-red-50 p-4 text-red-700">
            {error}
          </div>
        )}

        <section className="mt-9 grid gap-5 sm:grid-cols-2 lg:grid-cols-4">
          <ResultCard
            icon={Star}
            label="Umumiy XP"
            value={profile.xp || 0}
          />
          <ResultCard
            icon={Clock3}
            label="Bugungi mashq"
            value={`${dailyMinutes} min`}
          />
          <ResultCard
            icon={MessageCircle}
            label="Haftalik xabarlar"
            value={weekly.total_messages || 0}
          />
          <ResultCard
            icon={CalendarDays}
            label="Oylik sessiyalar"
            value={monthly.total_sessions || 0}
          />
        </section>

        <section className="mt-7 grid gap-6 lg:grid-cols-2">
          <article className="rounded-3xl border border-[#e4e7ec] bg-white p-7">
            <div className="flex items-center gap-3">
              <Target className="text-[#3457d5]" />
              <h2 className="text-2xl font-bold text-[#182033]">
                Kunlik maqsad
              </h2>
            </div>

            <div className="mt-7 flex items-end justify-between">
              <div>
                <span className="text-5xl font-bold text-[#182033]">
                  {dailyMinutes}
                </span>
                <span className="ml-2 text-[#667085]">/ {dailyGoal} min</span>
              </div>

              <span className="font-bold text-[#3457d5]">
                {Math.round(goalPercent)}%
              </span>
            </div>

            <div className="mt-5 h-4 overflow-hidden rounded-full bg-[#e8ebf0]">
              <div
                className="h-full rounded-full bg-[#3457d5] transition-all"
                style={{ width: `${goalPercent}%` }}
              />
            </div>
          </article>

          <article className="rounded-3xl border border-[#e4e7ec] bg-white p-7">
            <h2 className="text-2xl font-bold text-[#182033]">
              Haftalik natija
            </h2>

            <div className="mt-7 grid grid-cols-2 gap-4">
              <Summary
                label="Sessiyalar"
                value={weekly.total_sessions || 0}
              />
              <Summary
                label="Daqiqalar"
                value={weekly.minutes_practiced || 0}
              />
              <Summary
                label="Xabarlar"
                value={weekly.total_messages || 0}
              />
              <Summary label="Toplangan XP" value={weekly.xp_earned || 0} />
            </div>
          </article>
        </section>

        <section className="mt-7 rounded-3xl bg-[#182033] p-7 text-white md:p-9">
          <h2 className="text-2xl font-bold">Oylik umumiy natija</h2>

          <div className="mt-7 grid gap-5 sm:grid-cols-4">
            <DarkSummary
              label="Sessiyalar"
              value={monthly.total_sessions || 0}
            />
            <DarkSummary
              label="Daqiqalar"
              value={monthly.minutes_practiced || 0}
            />
            <DarkSummary
              label="Xabarlar"
              value={monthly.total_messages || 0}
            />
            <DarkSummary label="XP" value={monthly.xp_earned || 0} />
          </div>
        </section>
      </main>
    </div>
  )
}

function ResultCard({ icon: Icon, label, value }) {
  return (
    <article className="rounded-3xl border border-[#e4e7ec] bg-white p-6">
      <span className="flex h-11 w-11 items-center justify-center rounded-xl bg-[#edf0ff] text-[#3457d5]">
        <Icon size={21} />
      </span>
      <p className="mt-5 text-sm font-semibold text-[#667085]">{label}</p>
      <p className="mt-1 text-3xl font-bold text-[#182033]">{value}</p>
    </article>
  )
}

function Summary({ label, value }) {
  return (
    <div className="rounded-2xl bg-[#f5f7fb] p-5">
      <p className="text-sm text-[#667085]">{label}</p>
      <p className="mt-2 text-2xl font-bold text-[#182033]">{value}</p>
    </div>
  )
}

function DarkSummary({ label, value }) {
  return (
    <div className="rounded-2xl bg-white/10 p-5">
      <p className="text-sm text-[#b7bfcc]">{label}</p>
      <p className="mt-2 text-3xl font-bold">{value}</p>
    </div>
  )
}

export default Analytics