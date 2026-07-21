import { useEffect, useState } from "react"
import { Link } from "react-router-dom"
import {
  ArrowLeft,
  Flame,
  Languages,
  LoaderCircle,
  Mail,
  Star,
  Target,
  User,
} from "lucide-react"
import api from "../services/api"

function Profile() {
  const [profile, setProfile] = useState(null)
  const [error, setError] = useState("")

  useEffect(() => {
    async function loadProfile() {
      try {
        const response = await api.get("/users/api/me/")
        setProfile(response.data)
      } catch (error) {
        console.log(error.response?.data || error.messsage)
        setError("Profil ma’lumotlarini yuklab bo‘lmadi.")
      }
    }

    loadProfile()
  }, [])

  if (!profile && !error) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-[#f5f7fb]">
        <LoaderCircle size={36} className="animate-spin text-[#3457d5]" />
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-[#f5f7fb]">
      <header className="border-b border-[#e4e7ec] bg-white">
        <div className="mx-auto flex h-20 max-w-5xl items-center px-5">
          <Link
            to="/dashboard"
            className="flex items-center gap-2 font-semibold text-[#667085]"
          >
            <ArrowLeft size={19} />
            Dashboard
          </Link>
        </div>
      </header>

      <main className="mx-auto max-w-5xl px-5 py-10">
        {error ? (
          <div className="rounded-xl border border-red-200 bg-red-50 p-4 text-red-700">
            {error}
          </div>
        ) : (
          <>
            <section className="rounded-3xl bg-[#182033] p-8 text-white">
              <div className="flex flex-col gap-6 sm:flex-row sm:items-center">
                <div className="flex h-24 w-24 items-center justify-center rounded-full bg-[#3457d5]">
                  <User size={43} />
                </div>

                <div>
                  <p className="text-sm font-semibold text-[#99a9de]">
                    SPEAKAI PROFILE
                  </p>

                  <h1 className="mt-2 text-4xl font-bold">
                    {profile.first_name || profile.username || "Foydalanuvchi"}{" "}
                    {profile.last_name || ""}
                  </h1>

                  <p className="mt-2 text-[#b7bfcc]">
                    @{profile.username || "username"}
                  </p>
                </div>
              </div>
            </section>

            <section className="mt-7 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
              <ProfileItem
                icon={User}
                label="Speaking darajasi"
                value={profile.current_stage || "Beginner"}
              />

              <ProfileItem
                icon={Star}
                label="Umumiy XP"
                value={profile.xp || 0}
              />

              <ProfileItem
                icon={Flame}
                label="Faol kunlar"
                value={`${profile.streak || 0} kun`}
              />

              <ProfileItem
                icon={Target}
                label="Kunlik maqsad"
                value={`${profile.daily_goal_minutes || 10} daqiqa`}
              />

              <ProfileItem
                icon={Languages}
                label="Ona tili"
                value={profile.native_language || "Uzbek"}
              />

              <ProfileItem
                icon={Languages}
                label="O‘rganilayotgan til"
                value={profile.target_language || "English"}
              />

              {profile.email && (
                <ProfileItem
                  icon={Mail}
                  label="Email"
                  value={profile.email}
                />
              )}
            </section>
          </>
        )}
      </main>
    </div>
  )
}

function ProfileItem({ icon: Icon, label, value }) {
  return (
    <article className="rounded-3xl border border-[#e4e7ec] bg-white p-6">
      <span className="flex h-11 w-11 items-center justify-center rounded-xl bg-[#edf0ff] text-[#3457d5]">
        <Icon size={21} />
      </span>

      <p className="mt-5 text-sm font-semibold text-[#667085]">{label}</p>
      <p className="mt-2 text-xl font-bold text-[#182033]">{value}</p>
    </article>
  )
}

export default Profile