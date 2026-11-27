import { useEffect, useRef, useState } from "react"
import { Link, useParams } from "react-router-dom"
import {
  ArrowLeft,
  Bot,
  CheckCircle2,
  Lightbulb,
  Mic,
  LoaderCircle,
  Send,
  User,
} from "lucide-react"

import AppSidebar from "../components/AppSidebar"
import api from "../services/api"

function GrammarTopic() {
  const { id } = useParams()
  const bottomRef = useRef(null)

  const [topic, setTopic] = useState(null)
  const [messages, setMessages] = useState([])
  const [correct, setCorrect] = useState(0)
  const [target, setTarget] = useState(5)
  const [message, setMessage] = useState("")
  const [sending, setSending] = useState(false)
  const [loadError, setLoadError] = useState("")
  const [error, setError] = useState("")

  useEffect(() => {
    api
      .get(`/grammar/api/topics/${id}/`)
      .then((response) => {
        setTopic(response.data.topic)
        setMessages(response.data.messages)
        setCorrect(response.data.correct_count)
        setTarget(response.data.target_correct)
      })
      .catch(() => setLoadError("Mavzuni yuklab bo‘lmadi."))
  }, [id])

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" })
  }, [messages, sending])

  async function sendMessage(event) {
    event.preventDefault()
    const clean = message.trim()
    if (!clean || sending) return

    setMessage("")
    setError("")
    setMessages((current) => [
      ...current,
      { id: `u-${Date.now()}`, sender: "user", content: clean },
    ])
    setSending(true)

    try {
      const response = await api.post(
        `/grammar/api/topics/${id}/`,
        { message: clean },
        { timeout: 100000 }
      )
      setMessages((current) => [
        ...current,
        {
          id: `a-${Date.now()}`,
          sender: "ai",
          content: response.data.reply,
          is_correct: response.data.is_sentence
            ? response.data.is_correct
            : null,
        },
      ])
      setCorrect(response.data.correct_count)
    } catch (requestError) {
      setError(
        requestError.response?.data?.detail ||
          (requestError.code === "ECONNABORTED"
            ? "AI juda uzoq javob bermadi. Qayta yuboring."
            : "Yuborib bo‘lmadi.")
      )
    } finally {
      setSending(false)
    }
  }

  const done = correct >= target
  const percent = Math.min((correct / target) * 100, 100)

  return (
    <div className="min-h-screen bg-[#f6f8fc] pb-24 text-[#172033] lg:pb-0">
      <AppSidebar active="grammar" />

      <div className="lg:pl-64">
        <header className="sticky top-0 z-30 border-b border-[#e8ecf3] bg-white/95 backdrop-blur">
          <div className="mx-auto flex min-h-20 max-w-6xl items-center justify-between gap-3 px-5 md:px-8">
            <Link
              to="/grammar"
              className="flex items-center gap-2 rounded-xl px-3 py-2 font-bold text-slate-600 transition hover:bg-slate-100"
            >
              <ArrowLeft size={19} />
              Grammatika
            </Link>
            <h1 className="truncate font-bold">
              {topic?.title || "Mavzu"}
            </h1>
            <div className="w-24 text-right text-sm font-semibold text-[#667085]">
              {correct}/{target}
            </div>
          </div>
        </header>

        <main className="mx-auto grid max-w-6xl gap-5 px-4 py-6 md:px-8 lg:grid-cols-[0.9fr_1.1fr]">
          {loadError && (
            <div className="rounded-xl border border-red-200 bg-red-50 p-4 text-red-700 lg:col-span-2">
              {loadError}
            </div>
          )}

          {topic && (
            <>
              <section className="space-y-4">
                <Link
                  to={`/speaking?grammar=${id}`}
                  className="flex items-center gap-4 rounded-[20px] border border-[#1769ff] bg-[#1769ff] p-5 text-white shadow-[0_10px_30px_rgba(23,105,255,0.25)] transition hover:bg-[#0758e8] sm:p-6"
                >
                  <span className="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl bg-white/20">
                    <Mic size={24} />
                  </span>
                  <span>
                    <span className="block font-bold">
                      Gapirib mashq qilish
                    </span>
                    <span className="mt-0.5 block text-sm text-white/85">
                      SpeakAI bilan ovozli mashq — gaplarni ayting,
                      ustoz tekshiradi
                    </span>
                  </span>
                </Link>

                <div className="rounded-[20px] border border-[#e5eaf2] bg-white p-5 shadow-[0_6px_22px_rgba(31,54,91,0.04)] sm:p-6">
                  <h2 className="text-lg font-bold">{topic.title}</h2>
                  {topic.pattern && (
                    <p className="mt-3 rounded-lg bg-[#f3f6ff] px-3 py-2 font-semibold text-[#3457d5]">
                      {topic.pattern}
                    </p>
                  )}
                  <p className="mt-3 leading-7 text-[#475467]">
                    {topic.explanation}
                  </p>
                </div>

                {topic.examples?.length > 0 && (
                  <div className="rounded-[20px] border border-[#e5eaf2] bg-white p-5 shadow-[0_6px_22px_rgba(31,54,91,0.04)] sm:p-6">
                    <p className="flex items-center gap-2 font-bold">
                      <Lightbulb size={18} className="text-amber-500" />
                      Hayotiy misollar
                    </p>
                    <ul className="mt-4 space-y-4">
                      {topic.examples.map((item, index) => (
                        <li
                          key={index}
                          className="border-l-2 border-[#dfe8fa] pl-4"
                        >
                          <p className="font-semibold text-[#182033]">
                            {item.en}
                          </p>
                          <p className="text-sm text-[#667085]">
                            {item.uz}
                          </p>
                          {item.situation && (
                            <p className="mt-1 text-xs font-semibold text-[#98a2b3]">
                              {item.situation}
                            </p>
                          )}
                        </li>
                      ))}
                    </ul>
                  </div>
                )}
              </section>

              <section className="flex min-h-[70vh] flex-col overflow-hidden rounded-[20px] border border-[#e5eaf2] bg-white shadow-[0_6px_22px_rgba(31,54,91,0.04)] lg:min-h-0">
                <div className="border-b border-[#eef1f6] p-4">
                  <div className="flex items-center justify-between gap-3">
                    <p className="font-bold">
                      {done
                        ? "Zo‘r! Davom etavering"
                        : "Yoki yozib mashq qiling"}
                    </p>
                    <span className="text-sm font-semibold text-[#667085]">
                      {correct}/{target} to‘g‘ri
                    </span>
                  </div>
                  <div className="mt-2 h-2 overflow-hidden rounded-full bg-[#eef1f6]">
                    <div
                      className={`h-full rounded-full transition-all ${
                        done ? "bg-emerald-500" : "bg-[#1769ff]"
                      }`}
                      style={{ width: `${percent}%` }}
                    />
                  </div>
                </div>

                <div className="flex-1 overflow-y-auto p-4">
                  {messages.length === 0 ? (
                    <div className="flex h-full min-h-56 flex-col items-center justify-center text-center">
                      <span className="flex h-14 w-14 items-center justify-center rounded-2xl bg-[#edf4ff] text-[#1769ff]">
                        <Bot size={26} />
                      </span>
                      <p className="mt-4 max-w-xs leading-7 text-[#707b91]">
                        Yuqoridagi qoidadan foydalanib bitta gap
                        yozing. SpeakAI tekshiradi va tushuntiradi.
                        Tushunmasangiz savol ham berishingiz mumkin.
                      </p>
                    </div>
                  ) : (
                    <div className="space-y-4">
                      {messages.map((item) => (
                        <ChatBubble key={item.id} item={item} />
                      ))}
                      {sending && (
                        <div className="flex items-center gap-3 text-sm text-[#707b91]">
                          <LoaderCircle
                            size={18}
                            className="animate-spin text-[#1769ff]"
                          />
                          SpeakAI tekshiryapti...
                        </div>
                      )}
                      <div ref={bottomRef} />
                    </div>
                  )}
                </div>

                <div className="border-t border-[#eef1f6] p-4">
                  {error && (
                    <p className="mb-2 text-sm font-semibold text-red-600">
                      {error}
                    </p>
                  )}
                  <form
                    onSubmit={sendMessage}
                    className="flex items-end gap-3"
                  >
                    <textarea
                      value={message}
                      onChange={(event) => setMessage(event.target.value)}
                      onKeyDown={(event) => {
                        if (event.key === "Enter" && !event.shiftKey) {
                          event.preventDefault()
                          sendMessage(event)
                        }
                      }}
                      rows={1}
                      placeholder="Inglizcha gap yozing..."
                      className="min-h-12 flex-1 resize-none rounded-xl border border-[#dfe5ef] bg-[#f8fafd] px-4 py-3 outline-none transition focus:border-[#1769ff] focus:bg-white"
                    />
                    <button
                      type="submit"
                      disabled={!message.trim() || sending}
                      className="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl bg-[#1769ff] text-white transition hover:bg-[#0758e8] disabled:opacity-40"
                    >
                      <Send size={19} />
                    </button>
                  </form>
                </div>
              </section>
            </>
          )}
        </main>
      </div>
    </div>
  )
}

function ChatBubble({ item }) {
  const isUser = item.sender === "user"

  return (
    <div className={`flex gap-3 ${isUser ? "justify-end" : "justify-start"}`}>
      {!isUser && (
        <span className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-[#edf4ff] text-[#1769ff]">
          <Bot size={18} />
        </span>
      )}
      <div
        className={`max-w-[85%] rounded-2xl px-4 py-3 leading-7 ${
          isUser
            ? "bg-[#1769ff] text-white"
            : item.is_correct === true
              ? "border border-emerald-200 bg-emerald-50 text-[#2b4a3a]"
              : "border border-[#e6ebf2] bg-[#f7f9fc] text-[#354057]"
        }`}
      >
        {!isUser && item.is_correct === true && (
          <p className="mb-1 flex items-center gap-1.5 text-xs font-bold text-emerald-700">
            <CheckCircle2 size={14} />
            To‘g‘ri
          </p>
        )}
        {item.content}
      </div>
      {isUser && (
        <span className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-[#1769ff] text-white">
          <User size={18} />
        </span>
      )}
    </div>
  )
}

export default GrammarTopic
