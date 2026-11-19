import { useRef, useState } from "react"
import {
  Bot,
  LoaderCircle,
  Mic,
  Plus,
  Send,
  User,
} from "lucide-react"

import AppSidebar from "../components/AppSidebar"
import api from "../services/api"

// Backend Gemini'ni ko'pi bilan ~90 soniya kutadi
const CHAT_TIMEOUT_MS = 100000

function Chat() {
  const sessionIdRef = useRef(null)
  const [messages, setMessages] = useState([])
  const [message, setMessage] = useState("")
  const [sending, setSending] = useState(false)
  const [error, setError] = useState("")

  async function ensureSession() {
    if (sessionIdRef.current) {
      return sessionIdRef.current
    }

    const response = await api.post(
      "/chat/api/sessions/",
      {
        title: "AI teacher chat",
        session_type: "practice",
      }
    )
    sessionIdRef.current = response.data.id
    return response.data.id
  }

  async function sendMessage(event) {
    event.preventDefault()
    const cleanMessage = message.trim()

    if (!cleanMessage || sending) return

    setMessage("")
    setError("")
    setMessages((current) => [
      ...current,
      {
        id: `user-${Date.now()}`,
        sender: "user",
        text: cleanMessage,
      },
    ])
    setSending(true)

    let session = null

    try {
      session = await ensureSession()
      const response = await api.post(
        "/chat/api/chat/",
        {
          session,
          message: cleanMessage,
        },
        { timeout: CHAT_TIMEOUT_MS }
      )

      addAiMessage(response.data.ai_response)
    } catch (requestError) {
      // Javob kechikib kelgan bo'lsa ham bazaga yoziladi,
      // shuning uchun uni bazadan olib ko'rsatamiz
      const savedReply = session
        ? await findSavedReply(session, cleanMessage)
        : null

      if (savedReply) {
        addAiMessage(savedReply)
      } else {
        setError(
          requestError.response?.data?.detail ||
            (requestError.code === "ECONNABORTED"
              ? "AI juda uzoq javob bermadi. Qayta yozib ko‘ring."
              : "Xabarni yuborib bo‘lmadi.")
        )
      }
    } finally {
      setSending(false)
    }
  }

  function addAiMessage(text) {
    setMessages((current) => [
      ...current,
      {
        id: `ai-${Date.now()}`,
        sender: "ai",
        text,
      },
    ])
  }

  async function findSavedReply(session, userText) {
    try {
      const response = await api.get("/chat/api/messages/", {
        params: { session },
      })
      const items = response.data.results || response.data
      const userIndex = items.findLastIndex(
        (item) =>
          item.sender === "user" && item.content === userText
      )
      const reply = items
        .slice(userIndex + 1)
        .find((item) => item.sender === "ai")

      return userIndex >= 0 ? reply?.content : null
    } catch {
      return null
    }
  }

  function startNewChat() {
    sessionIdRef.current = null
    setMessages([])
    setMessage("")
    setError("")
  }

  return (
    <div className="min-h-screen bg-[#f6f8fc] pb-24 text-[#172033] lg:pb-0">
      <AppSidebar active="chat" />

      <div className="lg:pl-64">
        <header className="sticky top-0 z-30 border-b border-[#e8ecf3] bg-white/95 backdrop-blur">
          <div className="mx-auto flex min-h-20 max-w-6xl items-center justify-between gap-4 px-5 md:px-8">
            <div className="flex items-center gap-3">
              <span className="flex h-10 w-10 items-center justify-center rounded-xl bg-[#1769ff] text-white lg:hidden">
                <Mic size={19} />
              </span>
              <div>
                <h1 className="text-xl font-bold">
                  AI chatbot
                </h1>
                <p className="hidden text-sm text-[#7b8498] sm:block">
                  Yozma savol bering, ustoz sifatida tushuntiradi
                </p>
              </div>
            </div>

            <button
              type="button"
              onClick={startNewChat}
              className="inline-flex items-center gap-2 rounded-xl border border-[#dfe5ef] bg-white px-4 py-2.5 text-sm font-bold text-[#4e5a70] hover:border-[#1769ff] hover:text-[#1769ff]"
            >
              <Plus size={17} />
              <span className="hidden sm:inline">
                Yangi suhbat
              </span>
            </button>
          </div>
        </header>

        <main className="mx-auto flex min-h-[calc(100vh-5rem)] max-w-6xl flex-col px-4 py-5 md:px-8">
          <section className="flex min-h-[65vh] flex-1 flex-col overflow-hidden rounded-[24px] border border-[#e5eaf2] bg-white shadow-[0_8px_30px_rgba(31,54,91,0.05)]">
            <div className="flex-1 overflow-y-auto p-5 md:p-7">
              {messages.length === 0 ? (
                <div className="flex h-full min-h-80 flex-col items-center justify-center text-center">
                  <span className="flex h-16 w-16 items-center justify-center rounded-2xl bg-[#edf4ff] text-[#1769ff]">
                    <Bot size={30} />
                  </span>
                  <h2 className="mt-5 text-2xl font-bold">
                    Nima haqida o‘rganamiz?
                  </h2>
                  <p className="mt-2 max-w-md leading-7 text-[#707b91]">
                    Inglizcha yoki o‘zbekcha yozing. SpeakAI
                    xatoni tushuntiradi va tabiiy inglizcha
                    variantini ko‘rsatadi.
                  </p>
                </div>
              ) : (
                <div className="space-y-5">
                  {messages.map((item) => (
                    <div
                      key={item.id}
                      className={`flex gap-3 ${
                        item.sender === "user"
                          ? "justify-end"
                          : "justify-start"
                      }`}
                    >
                      {item.sender === "ai" && (
                        <span className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-[#edf4ff] text-[#1769ff]">
                          <Bot size={18} />
                        </span>
                      )}
                      <div
                        className={`max-w-[85%] rounded-2xl px-4 py-3 leading-7 md:max-w-[70%] ${
                          item.sender === "user"
                            ? "bg-[#1769ff] text-white"
                            : "border border-[#e6ebf2] bg-[#f7f9fc] text-[#354057]"
                        }`}
                      >
                        {item.text}
                      </div>
                      {item.sender === "user" && (
                        <span className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-[#1769ff] text-white">
                          <User size={18} />
                        </span>
                      )}
                    </div>
                  ))}

                  {sending && (
                    <div className="flex items-center gap-3 text-sm text-[#707b91]">
                      <LoaderCircle
                        size={20}
                        className="animate-spin text-[#1769ff]"
                      />
                      SpeakAI javob tayyorlayapti...
                    </div>
                  )}
                </div>
              )}
            </div>

            <div className="border-t border-[#e8ecf3] p-4 md:p-5">
              {error && (
                <p className="mb-3 text-sm font-semibold text-red-600">
                  {error}
                </p>
              )}
              <form
                onSubmit={sendMessage}
                className="flex min-w-0 items-end gap-3"
              >
                <textarea
                  value={message}
                  onChange={(event) =>
                    setMessage(event.target.value)
                  }
                  onKeyDown={(event) => {
                    if (
                      event.key === "Enter" &&
                      !event.shiftKey
                    ) {
                      event.preventDefault()
                      sendMessage(event)
                    }
                  }}
                  rows={1}
                  placeholder="Xabaringizni yozing..."
                  className="min-h-12 min-w-0 flex-1 resize-none rounded-xl border border-[#dfe5ef] bg-[#f8fafd] px-4 py-3 outline-none transition focus:border-[#1769ff] focus:bg-white"
                />
                <button
                  type="submit"
                  disabled={!message.trim() || sending}
                  className="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl bg-[#1769ff] text-white transition hover:bg-[#0758e8] disabled:cursor-not-allowed disabled:opacity-40"
                >
                  <Send size={19} />
                </button>
              </form>
            </div>
          </section>
        </main>
      </div>
    </div>
  )
}

export default Chat
