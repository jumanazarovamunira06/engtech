import { useState } from "react"
import { Link } from "react-router-dom"
import { ArrowLeft, LoaderCircle, Mic } from "lucide-react"
import api from "../services/api"

const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]+$/

function ContactPage() {
  const [form, setForm] = useState({ name: "", email: "", message: "" })
  const [fieldErrors, setFieldErrors] = useState({})
  const [error, setError] = useState("")
  const [success, setSuccess] = useState("")
  const [loading, setLoading] = useState(false)

  function handleChange(event) {
    const { name, value } = event.target
    setForm({ ...form, [name]: value })
    setSuccess("")

    if (fieldErrors[name]) {
      setFieldErrors({ ...fieldErrors, [name]: "" })
    }
  }

  function validate() {
    const errors = {}

    if (!form.name.trim()) errors.name = "Ismni kiriting."

    if (!form.email.trim()) {
      errors.email = "Emailni kiriting."
    } else if (!EMAIL_REGEX.test(form.email.trim())) {
      errors.email = "Email manzilini to‘g‘ri kiriting."
    }

    if (!form.message.trim()) errors.message = "Xabarni kiriting."

    return errors
  }

  async function handleSubmit(event) {
    event.preventDefault()
    setError("")
    setSuccess("")

    const errors = validate()
    setFieldErrors(errors)

    if (Object.keys(errors).length > 0) {
      return
    }

    setLoading(true)

    try {
      await api.post("/users/api/contact/", {
        name: form.name.trim(),
        email: form.email.trim(),
        message: form.message.trim(),
      })

      setSuccess("Xabaringiz muvaffaqiyatli yuborildi!")
      setForm({ name: "", email: "", message: "" })
    } catch (err) {
      const data = err.response?.data

      if (data && typeof data === "object") {
        const serverErrors = {}

        Object.entries(data).forEach(([key, value]) => {
          if (key in form) {
            serverErrors[key] = Array.isArray(value) ? value[0] : value
          }
        })

        if (Object.keys(serverErrors).length > 0) {
          setFieldErrors(serverErrors)
        } else {
          setError(data.detail || "Xabarni yuborib bo‘lmadi.")
        }
      } else {
        setError("Backend server bilan bog‘lanib bo‘lmadi.")
      }
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-[#f6f7f9] px-6 py-7 md:px-12">
      <Link
        to="/"
        className="inline-flex w-fit items-center gap-2 text-sm font-semibold text-[#667085]"
      >
        <ArrowLeft size={17} />
        Bosh sahifa
      </Link>

      <div className="mx-auto w-full max-w-md py-12">
        <div className="mb-8 flex items-center gap-3">
          <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-[#3457d5] text-white">
            <Mic size={21} />
          </div>
          <span className="text-2xl font-bold text-[#182033]">SpeakAI</span>
        </div>

        <h1 className="text-4xl font-bold tracking-tight text-[#182033]">
          Biz bilan bog‘laning
        </h1>

        <p className="mt-3 text-[#667085]">
          Savol yoki taklifingiz bo‘lsa, xabar qoldiring.
        </p>

        {error && (
          <div className="mt-6 rounded-xl border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">
            {error}
          </div>
        )}

        {success && (
          <div className="mt-6 rounded-xl border border-green-200 bg-green-50 px-4 py-3 text-sm text-green-700">
            {success}
          </div>
        )}

        <form
          onSubmit={handleSubmit}
          noValidate
          className="mt-8"
          style={{ display: "flex", flexDirection: "column", gap: "20px" }}
        >
          <Field label="Ism" error={fieldErrors.name}>
            <input
              name="name"
              value={form.name}
              onChange={handleChange}
              style={fullWidth}
              className={inputClass(fieldErrors.name)}
            />
          </Field>

          <Field label="Email" error={fieldErrors.email}>
            <input
              name="email"
              type="email"
              value={form.email}
              onChange={handleChange}
              style={fullWidth}
              className={inputClass(fieldErrors.email)}
            />
          </Field>

          <Field label="Xabar" error={fieldErrors.message}>
            <textarea
              name="message"
              rows={5}
              value={form.message}
              onChange={handleChange}
              style={fullWidth}
              className={inputClass(fieldErrors.message)}
            />
          </Field>

          <button
            disabled={loading}
            style={fullWidth}
            className="flex items-center justify-center gap-2 rounded-xl bg-[#3457d5] px-5 py-3.5 font-semibold text-white transition hover:bg-[#2948bd] disabled:opacity-60"
          >
            {loading && <LoaderCircle size={18} className="animate-spin" />}
            Yuborish
          </button>
        </form>
      </div>
    </div>
  )
}

const fullWidth = { display: "block", width: "100%", boxSizing: "border-box" }

function inputClass(error) {
  return `rounded-xl border bg-white px-4 py-3 text-[#182033] outline-none transition focus:ring-4 ${
    error
      ? "border-red-400 focus:border-red-500 focus:ring-red-500/10"
      : "border-[#dfe3ea] focus:border-[#3457d5] focus:ring-[#3457d5]/10"
  }`
}

function Field({ label, error, children }) {
  return (
    <label style={{ display: "block", width: "100%" }}>
      <span
        className="mb-2 text-sm font-semibold text-[#364152]"
        style={{ display: "block" }}
      >
        {label}
      </span>

      {children}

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

export default ContactPage