import { useEffect, useState } from "react"
import {
  ArrowLeft,
  Bot,
  CalendarDays,
  Clock,
  LoaderCircle,
  MessageCircle,
  User,
} from "lucide-react"
import { Link } from "react-router-dom"

import api from "../services/api"

const MONTHS = [
  "yanvar", "fevral", "mart", "aprel", "may", "iyun",
  "iyul", "avgust", "sentabr", "oktabr", "noyabr", "dekabr",
]

function History() {
  const [sessions, setSessions] = useState([])
  const [selectedSession, setSelectedSession] =
    useState(null)
  const [messages, setMessages] = useState([])
  const [feedback, setFeedback] = useState(null)
  const [loading, setLoading] = useState(true)
  const [detailsLoading, setDetailsLoading] =
    useState(false)
  const [error, setError] = useState("")

  useEffect(() => {
    loadSessions()
  }, [])


  async function loadSessions() {
    setLoading(true)
    setError("")

    try {
      const response = await api.get(
        "/chat/api/sessions/"
      )

      const sessionList = Array.isArray(response.data)
        ? response.data
        : response.data.results || []

      setSessions(sessionList)

      if (sessionList.length > 0) {
        await selectSession(sessionList[0])
      }
    } catch (err) {
      console.error(err)
      setError("Suhbatlar tarixini yuklab bo‘lmadi.")
    } finally {
      setLoading(false)
    }
  }


  async function selectSession(session) {
    setSelectedSession(session)
    setDetailsLoading(true)
    setMessages([])
    setFeedback(null)
    setError("")

    try {
      const messageResponse = await api.get(
        `/chat/api/messages/?session=${session.id}`
      )

      const messageList = Array.isArray(
        messageResponse.data
      )
        ? messageResponse.data
        : messageResponse.data.results || []

      setMessages(messageList)

      if (session.status === "completed") {
        try {
          const feedbackResponse = await api.get(
            `/chat/api/sessions/${session.id}/feedback/`
          )

          setFeedback(feedbackResponse.data)
        } catch (feedbackError) {
          if (feedbackError.response?.status !== 404) {
            throw feedbackError
          }
        }
      }
    } catch (err) {
      console.error(err)
      setError("Suhbat ma’lumotlarini yuklab bo‘lmadi.")
    } finally {
      setDetailsLoading(false)
    }
  }


  // Brauzer "uz-UZ" ni "2026 M11 19" ko'rinishida chiqaradi,
  // shuning uchun sana qo'lda formatlanadi: "19-noyabr, 2026, 14:05"
  function formatDate(value) {
    if (!value) return "Sana mavjud emas"

    const date = new Date(value)
    const time = `${String(date.getHours()).padStart(2, "0")}:${String(
      date.getMinutes()
    ).padStart(2, "0")}`

    return `${date.getDate()}-${MONTHS[date.getMonth()]}, ${date.getFullYear()}, ${time}`
  }


  function formatDuration(session) {
    const seconds = session.duration || 0

    // Yozma chatda ovozli vaqt yo'q
    if (!seconds) {
      return session.title === "AI teacher chat"
        ? "Yozma suhbat"
        : session.status === "active"
          ? "Yakunlanmagan suhbat"
          : "Davomiylik yozilmagan"
    }

    const minutes = Math.floor(seconds / 60)
    const remainingSeconds = seconds % 60

    return minutes
      ? `${minutes} daqiqa ${remainingSeconds} soniya`
      : `${remainingSeconds} soniya`
  }


  function overallScore() {
    if (!feedback) return 0
    
    const availableScores = [
    feedback.grammar_score,
    feedback.fluency_score,
    feedback.vocabulary_score,
    ]

    return Math.round(
        availableScores.reduce(
        (total, score ) => total + score,
        0
      ) / availableScores.length
    )
  }


  return (
    <div className="min-h-screen bg-[#f5f7fb]">
      <header className="border-b border-[#e4e7ec] bg-white">
        <div className="mx-auto flex h-20 max-w-7xl items-center justify-between px-5">
          <Link
            to="/dashboard"
            className="flex items-center gap-2 font-semibold text-[#667085]"
          >
            <ArrowLeft size={19} />
            Dashboard
          </Link>

          <div className="text-center">
            <h1 className="font-bold text-[#182033]">
              Suhbatlar tarixi
            </h1>

            <p className="text-xs text-[#667085]">
              Oldingi mashg‘ulotlar va natijalar
            </p>
          </div>

          <div className="w-24" />
        </div>
      </header>

      <main className="mx-auto max-w-7xl px-5 py-8">
        {error && (
          <div className="mb-5 rounded-xl border border-red-200 bg-red-50 px-4 py-3 text-red-700">
            {error}
          </div>
        )}

        {loading ? (
          <div className="flex min-h-80 items-center justify-center">
            <LoaderCircle
              size={40}
              className="animate-spin text-[#3457d5]"
            />
          </div>
        ) : sessions.length === 0 ? (
          <div className="rounded-3xl border border-[#e4e7ec] bg-white p-10 text-center">
            <MessageCircle
              size={48}
              className="mx-auto text-[#98a2b3]"
            />

            <h2 className="mt-4 text-xl font-bold text-[#182033]">
              Hali suhbatlar mavjud emas
            </h2>

            <Link
              to="/speaking"
              className="mt-6 inline-flex rounded-xl bg-[#3457d5] px-5 py-3 font-bold text-white"
            >
              Birinchi suhbatni boshlash
            </Link>
          </div>
        ) : (
          <div className="grid gap-6 lg:grid-cols-[340px_1fr]">
            <aside className="rounded-3xl border border-[#e4e7ec] bg-white p-4">
              <h2 className="px-2 pb-4 text-lg font-bold text-[#182033]">
                Barcha suhbatlar
              </h2>

              <div className="flex max-h-[700px] flex-col gap-2 overflow-y-auto">
                {sessions.map((session) => (
                  <button
                    key={session.id}
                    type="button"
                    onClick={() => selectSession(session)}
                    className={`rounded-2xl p-4 text-left transition ${
                      selectedSession?.id === session.id
                        ? "bg-[#3457d5] text-white"
                        : "bg-[#f7f8fa] text-[#344054] hover:bg-[#edf0ff]"
                    }`}
                  >
                    <p className="font-bold">
                      {session.title ||
                        "Live speaking practice"}
                    </p>

                    <p className="mt-2 flex items-center gap-2 text-xs opacity-80">
                      <CalendarDays size={14} />
                      {formatDate(session.started_at)}
                    </p>

                    <p className="mt-1 flex items-center gap-2 text-xs opacity-80">
                      <Clock size={14} />
                      {formatDuration(session)}
                    </p>
                  </button>
                ))}
              </div>
            </aside>

            <section className="space-y-6">
              {detailsLoading ? (
                <div className="flex min-h-80 items-center justify-center rounded-3xl border border-[#e4e7ec] bg-white">
                  <LoaderCircle
                    size={38}
                    className="animate-spin text-[#3457d5]"
                  />
                </div>
              ) : (
                <>
                  {feedback && (
                    <div className="rounded-3xl border border-[#e4e7ec] bg-white p-6">
                      <div className="flex items-center justify-between">
                        <h2 className="text-xl font-bold text-[#182033]">
                          Sessiya natijasi
                        </h2>

                        <span className="rounded-full bg-[#e9f8f3] px-4 py-2 font-bold text-[#198267]">
                          {overallScore()}%
                        </span>
                      </div>

                      <div className="mt-6 grid gap-4 sm:grid-cols-2">
                        <Score
                          title="Grammar"
                          value={feedback.grammar_score}
                        />
                        <Score
                          title="Fluency"
                          value={feedback.fluency_score}
                        />
                        <Score
                          title="Vocabulary"
                          value={feedback.vocabulary_score}
                        />
                        <Score
                          title="Pronunciation"
                          value={
                            feedback.pronunciation_score
                          }
                          unavailable={feedback.pronunciation_score == null}
                        />
                      </div>

                      <div className="mt-6 grid gap-4 md:grid-cols-3">
                        <FeedbackText
                          title="Xatolar"
                          text={feedback.mistakes}
                        />
                        <FeedbackText
                          title="Tavsiyalar"
                          text={feedback.suggestions}
                        />
                        <FeedbackText
                          title="Umumiy fikr"
                          text={feedback.feedback}
                        />
                      </div>
                    </div>
                  )}

                  <div className="rounded-3xl border border-[#e4e7ec] bg-white p-6">
                    <h2 className="text-xl font-bold text-[#182033]">
                      Yozishmalar
                    </h2>

                    {messages.length === 0 ? (
                      <p className="mt-5 text-[#667085]">
                        Ushbu sessiyada yozishmalar mavjud
                        emas.
                      </p>
                    ) : (
                      <div className="mt-6 flex max-h-[600px] flex-col gap-4 overflow-y-auto">
                        {messages.map((message) => (
                          <div
                            key={message.id}
                            className={`flex ${
                              message.sender === "user"
                                ? "justify-end"
                                : "justify-start"
                            }`}
                          >
                            <div
                              className={`max-w-[85%] rounded-2xl px-5 py-4 ${
                                message.sender === "user"
                                  ? "bg-[#3457d5] text-white"
                                  : "bg-[#f1f3f7] text-[#344054]"
                              }`}
                            >
                              <p className="mb-2 flex items-center gap-2 text-xs font-bold opacity-75">
                                {message.sender === "user" ? (
                                  <User size={14} />
                                ) : (
                                  <Bot size={14} />
                                )}

                                {message.sender === "user"
                                  ? "Siz"
                                  : "SpeakAI"}
                              </p>

                              <p className="leading-7">
                                {message.content}
                              </p>
                            </div>
                          </div>
                        ))}
                      </div>
                    )}
                  </div>
                </>
              )}
            </section>
          </div>
        )}
      </main>
    </div>
  )
}


function Score({ title, value, unavailable = false }) {
  return (
    <div className="rounded-2xl bg-[#f7f8fa] p-4">
      <div className="flex justify-between font-semibold text-[#344054]">
        <span>{title}</span>
        <span>
          {unavailable ? "Baholanmagan" : `${value}%`}
        </span>
      </div>

      <div className="mt-3 h-2 overflow-hidden rounded-full bg-[#dfe3ea]">
        <div
          className="h-full rounded-full bg-[#3457d5]"
          style={{
            width: unavailable ? "0%" : `${value}%`,
          }}
        />
      </div>
    </div>
  )
}


function FeedbackText({ title, text }) {
  return (
    <div className="rounded-2xl bg-[#f7f8fa] p-4">
      <h3 className="font-bold text-[#182033]">
        {title}
      </h3>

      <p className="mt-2 leading-6 text-[#667085]">
        {text || "Ma’lumot mavjud emas."}
      </p>
    </div>
  )
}


export default History