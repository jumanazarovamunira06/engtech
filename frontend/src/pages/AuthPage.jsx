import { useState } from "react"
import { Link, useNavigate, useParams } from "react-router-dom"
import { ArrowLeft, LoaderCircle, Mic } from "lucide-react"
import api from "../services/api"

const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]+$/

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
  const [fieldErrors, setFieldErrors] = useState({})
  const [loading, setLoading] = useState(false)

  function handleChange(event) {
    const { name, value } = event.target
    setForm({ ...form, [name]: value })

    if (fieldErrors[name]) {
      setFieldErrors({ ...fieldErrors, [name]: "" })
    }
  }

  function validate() {
    const errors = {}

    if (isRegister) {
      if (!form.first_name.trim()) errors.first_name = "Ismni kiriting."
      if (!form.last_name.trim()) errors.last_name = "Familiyani kiriting."
    }

    if (!form.username.trim()) {
      errors.username = "Foydalanuvchi nomini kiriting."
    }

    if (isRegister) {
      if (!form.email.trim()) {
        errors.email = "Emailni kiriting."
      } else if (!EMAIL_REGEX.test(form.email.trim())) {
        errors.email = "Email manzilini to‘g‘ri kiriting."
      }
    }

    if (!form.password) {
      errors.password = "Parolni kiriting."
    }

    if (isRegister) {
      if (!form.password2) {
        errors.password2 = "Parolni takrorlang."
      } else if (form.password !== form.password2) {
        errors.password2 = "Parollar bir xil emas."
      }
    }

    return errors
  }

  async function handleSubmit(event) {
    event.preventDefault()
    setError("")

    const errors = validate()
    setFieldErrors(errors)

    if (Object.keys(errors).length > 0) {
      return
    }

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
      } else if (data && typeof data === "object") {
        const serverErrors = {}
        const general = []

        Object.entries(data).forEach(([key, value]) => {
          const message = Array.isArray(value) ? value[0] : value

          if (key in form) {
            serverErrors[key] = message
          } else {
            general.push(message)
          }
        })

        setFieldErrors(serverErrors)
        if (general.length > 0) setError(general[0])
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

          <form
            onSubmit={handleSubmit}
            noValidate
            className="mt-8"
            style={{ display: "flex", flexDirection: "column", gap: "20px" }}
          >
            {isRegister && (
              <div
                style={{
                  display: "grid",
                  gridTemplateColumns: "1fr 1fr",
                  gap: "16px",
                }}
              >
                <Input
                  label="Ism"
                  name="first_name"
                  value={form.first_name}
                  onChange={handleChange}
                  error={fieldErrors.first_name}
                />

                <Input
                  label="Familiya"
                  name="last_name"
                  value={form.last_name}
                  onChange={handleChange}
                  error={fieldErrors.last_name}
                />
              </div>
            )}

            <Input
              label="Foydalanuvchi nomi"
              name="username"
              value={form.username}
              onChange={handleChange}
              error={fieldErrors.username}
            />

            {isRegister && (
              <Input
                label="Email"
                name="email"
                type="email"
                value={form.email}
                onChange={handleChange}
                error={fieldErrors.email}
              />
            )}

            <Input
              label="Parol"
              name="password"
              type="password"
              value={form.password}
              onChange={handleChange}
              error={fieldErrors.password}
            />

            {isRegister && (
              <Input
                label="Parolni takrorlang"
                name="password2"
                type="password"
                value={form.password2}
                onChange={handleChange}
                error={fieldErrors.password2}
              />
            )}

            <button
              disabled={loading}
              style={{ display: "flex", width: "100%", boxSizing: "border-box" }}
              className="items-center justify-center gap-2 rounded-xl bg-[#3457d5] px-5 py-3.5 font-semibold text-white transition hover:bg-[#2948bd] disabled:opacity-60"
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

function Input({ label, error, ...props }) {
  return (
    <label style={{ display: "block", width: "100%" }}>
      <span
        className="mb-2 text-sm font-semibold text-[#364152]"
        style={{ display: "block" }}
      >
        {label}
      </span>

      <input
        {...props}
        style={{ display: "block", width: "100%", boxSizing: "border-box" }}
        className={`rounded-xl border bg-white px-4 py-3 text-[#182033] outline-none transition placeholder:text-[#98a2b3] focus:ring-4 ${
          error
            ? "border-red-400 focus:border-red-500 focus:ring-red-500/10"
            : "border-[#dfe3ea] focus:border-[#3457d5] focus:ring-[#3457d5]/10"
        }`}
      />

      {error && (
        <p
          className="mt-1.5 text-sm text-red-600"
          style={{ display: "block", margin: "6px 0 0" }}
        >
          {error}
        </p>
      )}
    </label>
  )
}

export default AuthPage