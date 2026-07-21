import { useState } from "react"
import { Link, useNavigate, useParams } from "react-router-dom"
import { ArrowLeft, LoaderCircle, Mic } from "lucide-react"
import api from "../services/api"

function AuthPage() {
  const { type } = useParams()
  const navigate = useNavigate()
  const isRegister = type === "register"

  const [form, setForm] = useState({
    first_name: "",
    last_name: "",
    username: "",
    email: "",
    password: "",
    password2: "",
  })

  const [error, setError] = useState("")
  const [loading, setLoading] = useState(false)

  function handleChange(event) {
    setForm({
      ...form,
      [event.target.name]: event.target.value,
    })
  }

  async function handleSubmit(event) {
    event.preventDefault()
    setError("")
    setLoading(true)

    try {
      if (isRegister) {
        await api.post("/users/api/register/", form)
        navigate("/auth/login")
      } else {
        const response = await api.post("/users/api/login/", {
          username: form.username,
          password: form.password,
        })

        localStorage.setItem("access_token", response.data.access)
        localStorage.setItem("refresh_token", response.data.refresh)
        navigate("/dashboard")
      }
    } catch (err) {
      const data = err.response?.data

      if (data?.detail) {
        setError(data.detail)
      } else if (data) {
        const firstError = Object.values(data)[0]
        setError(Array.isArray(firstError) ? firstError[0] : firstError)
      } else {
        setError("Backend server bilan bog‘lanib bo‘lmadi.")
      }
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="grid min-h-screen bg-[#f6f7f9] lg:grid-cols-2">
      <section className="flex flex-col px-6 py-7 md:px-12">
        <Link
          to="/"
          className="inline-flex w-fit items-center gap-2 text-sm font-semibold text-[#667085]"
        >
          <ArrowLeft size={17} />
          Bosh sahifa
        </Link>

        <div className="mx-auto flex w-full max-w-md flex-1 flex-col justify-center py-12">
          <div className="mb-8 flex items-center gap-3">
            <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-[#3457d5] text-white">
              <Mic size={21} />
            </div>
            <span className="text-2xl font-bold text-[#182033]">SpeakAI</span>
          </div>

          <h1 className="text-4xl font-bold tracking-tight text-[#182033]">
            {isRegister ? "Hisob yaratish" : "Xush kelibsiz"}
          </h1>

          <p className="mt-3 text-[#667085]">
            {isRegister
              ? "Ingliz tilida erkin gapirish sari birinchi qadam."
              : "Mashg‘ulotni davom ettirish uchun tizimga kiring."}
          </p>

          {error && (
            <div className="mt-6 rounded-xl border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">
              {error}
            </div>
          )}

          <form onSubmit={handleSubmit} className="mt-8 space-y-5">
            {isRegister && (
              <div className="grid gap-4 sm:grid-cols-2">
                <Input
                  label="Ism"
                  name="first_name"
                  value={form.first_name}
                  onChange={handleChange}
                  required
                />

                <Input
                  label="Familiya"
                  name="last_name"
                  value={form.last_name}
                  onChange={handleChange}
                  required
                />
              </div>
            )}

            <Input
              label="Foydalanuvchi nomi"
              name="username"
              value={form.username}
              onChange={handleChange}
              required
            />

            {isRegister && (
              <Input
                label="Email"
                name="email"
                type="email"
                value={form.email}
                onChange={handleChange}
                required
              />
            )}

            <Input
              label="Parol"
              name="password"
              type="password"
              value={form.password}
              onChange={handleChange}
              required
            />

            {isRegister && (
              <Input
                label="Parolni takrorlang"
                name="password2"
                type="password"
                value={form.password2}
                onChange={handleChange}
                required
              />
            )}

            <button
              disabled={loading}
              className="flex w-full items-center justify-center gap-2 rounded-xl bg-[#3457d5] px-5 py-3.5 font-semibold text-white transition hover:bg-[#2948bd] disabled:opacity-60"
            >
              {loading && <LoaderCircle size={18} className="animate-spin" />}
              {isRegister ? "Ro‘yxatdan o‘tish" : "Kirish"}
            </button>
          </form>

          <p className="mt-7 text-center text-sm text-[#667085]">
            {isRegister ? "Hisobingiz bormi?" : "Hali hisobingiz yo‘qmi?"}{" "}
            <Link
              className="font-bold text-[#3457d5]"
              to={isRegister ? "/auth/login" : "/auth/register"}
            >
              {isRegister ? "Kirish" : "Ro‘yxatdan o‘tish"}
            </Link>
          </p>
        </div>
      </section>

      <section className="hidden items-center justify-center overflow-hidden bg-[#182033] p-12 lg:flex">
        <div className="max-w-lg text-white">
          <div className="mb-8 flex h-20 w-20 items-center justify-center rounded-3xl bg-[#3457d5]">
            <Mic size={38} />
          </div>

          <h2 className="text-5xl font-bold leading-tight">
            Har kuni gapiring. Har kuni rivojlaning.
          </h2>

          <p className="mt-6 text-lg leading-8 text-[#b8c0ce]">
            AI bilan real suhbat, shaxsiy feedback va aniq rivojlanish
            statistikasi — barchasi bitta platformada.
          </p>
        </div>
      </section>
    </div>
  )
}

function Input({ label, ...props }) {
  return (
    <label className="block">
      <span className="mb-2 block text-sm font-semibold text-[#364152]">
        {label}
      </span>

      <input
        {...props}
        className="w-full rounded-xl border border-[#dfe3ea] bg-white px-4 py-3 text-[#182033] outline-none transition placeholder:text-[#98a2b3] focus:border-[#3457d5] focus:ring-4 focus:ring-[#3457d5]/10"
      />
    </label>
  )
}

export default AuthPage