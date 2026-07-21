import { useEffect, useState } from "react"
import { Link, useNavigate } from "react-router-dom"
import {
  BarChart3,
  Flame,
  LogOut,
  MessageCircle,
  Mic,
  Star,
  Target,
  User,
} from "lucide-react"
import api from "../services/api"

function Dashboard() {
  const navigate = useNavigate()
  const [data, setData] = useState(null)
  const [error, setError] = useState("")

  useEffect(() => {
    async function loadDashboard() {
      try {
        const response = await api.get("/analytics/dashboard/")
        setData(response.data)
      } catch {
        setError("Dashboard ma’lumotlarini yuklab bo‘lmadi.")
      }
    }

    loadDashboard()
  }, [])

  function logout() {
    localStorage.removeItem("access_token")
    localStorage.removeItem("refresh_token")
    navigate("/auth/login")
  }

  const profile = data?.profile || {}
  const daily = data?.daily || {}
  const weekly = data?.weekly || {}

  return (
    <div className="min-h-screen bg-[#f5f7fb]">
      <header className="border-b border-[#e5e8ee] bg-white">
        <div className="mx-auto flex h-20 max-w-7xl items-center justify-between px-5 md:px-8">
          <Link to="/" className="flex items-center gap-3">
            <span className="flex h-10 w-10 items-center justify-center rounded-xl bg-[#3457d5] text-white">
              <Mic size={20} />
            </span>

            <span className="text-xl font-bold text-[#182033]">
              SpeakAI
            </span>
          </Link>

          <div className="flex items-center gap-2">
            <Link
              to="/profile"
              className="flex items-center gap-2 rounded-xl px-4 py-2.5 font-semibold text-[#364152] hover:bg-[#f2f4f7]"
            >
              <User size={18} />
              Profil
            </Link>

            <button
              type="button"
              onClick={logout}
              className="flex items-center gap-2 rounded-xl px-4 py-2.5 font-semibold text-[#667085] hover:bg-[#f2f4f7]"
            >
              <LogOut size={18} />
              Chiqish
            </button>
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-7xl px-5 py-10 md:px-8">
        <section className="flex flex-col justify-between gap-6 md:flex-row md:items-center">
          <div>
            <p className="font-semibold text-[#3457d5]">
              {profile.current_stage || "Beginner"} daraja
            </p>

            <h1 className="mt-2 text-4xl font-bold text-[#182033]">
              Salom, {profile.username || "Munira"}!
            </h1>

            <p className="mt-3 text-[#667085]">
              Bugungi speaking mashg‘ulotingizni boshlashga tayyormisiz?
            </p>
          </div>

          <Link
            to="/speaking"
            className="inline-flex items-center justify-center gap-2 rounded-2xl bg-[#3457d5] px-6 py-4 font-bold text-white hover:bg-[#2948bd]"
          >
            <Mic size={20} />
            Mashg‘ulotni boshlash
          </Link>
        </section>

        {error && (
          <div className="mt-7 rounded-xl border border-red-200 bg-red-50 p-4 text-red-700">
            {error}
          </div>
        )}

        <section className="mt-9 grid gap-5 sm:grid-cols-2 lg:grid-cols-4">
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

          <StatCard
            icon={MessageCircle}
            title="Bugungi sessiyalar"
            value={daily.total_sessions || 0}
            color="bg-emerald-50 text-emerald-600"
          />

          <StatCard
            icon={Target}
            title="Bugungi daqiqalar"
            value={`${daily.minutes_practiced || 0} min`}
            color="bg-purple-50 text-purple-600"
          />
        </section>

        <section className="mt-8 grid gap-6 lg:grid-cols-[1.4fr_0.6fr]">
          <div className="rounded-3xl border border-[#e4e7ec] bg-white p-7">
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

          <div className="rounded-3xl bg-[#182033] p-7 text-white">
            <Target size={29} className="text-[#8ea4ff]" />

            <h2 className="mt-5 text-2xl font-bold">
              Kunlik maqsad
            </h2>

            <p className="mt-3 leading-7 text-[#b7bfcc]">
              Har kuni kamida {profile.daily_goal_minutes || 10} daqiqa
              ingliz tilida gapiring.
            </p>

            <div className="mt-7 h-3 overflow-hidden rounded-full bg-white/10">
              <div
                className="h-full rounded-full bg-[#6e8cff]"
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
      </main>
    </div>
  )
}

function StatCard({ icon: Icon, title, value, color }) {
  return (
    <article className="rounded-3xl border border-[#e4e7ec] bg-white p-6">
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

export default Dashboard