import { useEffect, useRef, useState } from "react"
import { Link, useNavigate } from "react-router-dom"
import {
  ArrowLeft,
  Bot,
  LoaderCircle,
  Mic,
  PhoneOff,
  Radio,
  User,
  Volume2,
} from "lucide-react"

import api from "../services/api"
import {
  float32ToBase64PCM,
  playBase64PCM,
} from "../utils/liveAudio"


function Speaking() {
  const navigate = useNavigate()

  const socketRef = useRef(null)
  const mediaStreamRef = useRef(null)
  const inputContextRef = useRef(null)
  const outputContextRef = useRef(null)
  const processorRef = useRef(null)
  const nextStartTimeRef = useRef(0)
  const audioSourcesRef = useRef([])
  const sessionIdRef = useRef(null)

  const [status, setStatus] = useState("idle")
  const [error, setError] = useState("")
  const [userTranscript, setUserTranscript] = useState("")
  const [aiTranscript, setAiTranscript] = useState("")

  const isActive = status === "active"
  const isConnecting = status === "connecting"


  useEffect(() => {
    return () => {
      closeLiveConnection()
    }
  }, [])


  async function startConversation() {
    if (isActive || isConnecting) return

    setStatus("connecting")
    setError("")
    setUserTranscript("")
    setAiTranscript("")

    try {
      const [sessionResponse, tokenResponse] =
        await Promise.all([
          api.post("/chat/api/sessions/", {
            title: "Live speaking practice",
            level: "Beginner",
          }),
          api.post("/ai/live-token/"),
        ])

      sessionIdRef.current = sessionResponse.data.id

      const token = tokenResponse.data.token
      const model = tokenResponse.data.model

      const mediaStream =
        await navigator.mediaDevices.getUserMedia({
          audio: {
            channelCount: 1,
            echoCancellation: true,
            noiseSuppression: true,
            autoGainControl: true,
          },
        })

      mediaStreamRef.current = mediaStream

      outputContextRef.current = new AudioContext({
        sampleRate: 24000,
      })

      await outputContextRef.current.resume()

      const socketUrl =
        "wss://generativelanguage.googleapis.com/ws/" +
        "google.ai.generativelanguage.v1alpha." +
        "GenerativeService.BidiGenerateContentConstrained" +
        `?access_token=${encodeURIComponent(token)}`

      const socket = new WebSocket(socketUrl)
      socketRef.current = socket

      socket.onopen = () => {
        socket.send(
          JSON.stringify({
            setup: {
              model: `models/${model}`,

              generationConfig: {
                responseModalities: ["AUDIO"],
              },

              systemInstruction: {
                parts: [
                  {
                    text: `
You are SpeakAI, a real-time English speaking partner
for an Uzbek learner.

Your goal is spoken English practice, not general chatting.

Rules:
- Speak naturally and keep answers short.
- Adapt your English to the student's level.
- Ask only one question at a time.
- Let the student speak more than you.
- Correct important English mistakes gently.
- If the student speaks Uzbek, understand them.
- Briefly explain in Uzbek when necessary.
- Then show the natural English sentence and ask
  the student to repeat it in English.
- Never say that you cannot speak Uzbek.
- Encourage the student without excessive praise.
- Stay focused on English speaking practice.
                    `,
                  },
                ],
              },

              inputAudioTranscription: {},
              outputAudioTranscription: {},
            },
          })
        )
      }

      socket.onmessage = async(event) => {
        const rawData = 
        event.data instanceof Blob 
        ? await event.data.text()
        : event.data
      const response = JSON.parse(rawData)

        if (response.setupComplete) {
          startMicrophoneStreaming(mediaStream, socket)
          setStatus("active")

          socket.send(
            JSON.stringify({
              realtimeInput: {
                text:
                  "Start the speaking practice. " +
                  "Greet the student briefly and ask " +
                  "one easy English question.",
              },
            })
          )

          return
        }

        const serverContent = response.serverContent

        if (!serverContent) return

        if (serverContent.interrupted) {
          stopPlayingAudio()
        }

        if (serverContent.inputTranscription?.text) {
          setUserTranscript((current) =>
            `${current} ${serverContent.inputTranscription.text}`
              .trim()
          )
        }

        if (serverContent.outputTranscription?.text) {
          setAiTranscript((current) =>
            `${current} ${serverContent.outputTranscription.text}`
              .trim()
          )
        }

        const parts =
          serverContent.modelTurn?.parts || []

        for (const part of parts) {
          const audioData = part.inlineData?.data

          if (
            audioData &&
            outputContextRef.current
          ) {
            const source = playBase64PCM(
              audioData,
              outputContextRef.current,
              nextStartTimeRef
            )

            audioSourcesRef.current.push(source)
          }
        }

        if (serverContent.turnComplete) {
          setTimeout(() => {
            setUserTranscript("")
            setAiTranscript("")
          }, 3500)
        }
      }

      socket.onerror = () => {
        setError(
          "Gemini Live bilan bog‘lanishda xatolik yuz berdi."
        )
        setStatus("idle")
        closeLiveConnection()
      }

      socket.onclose = ( event) => {
        console.error(
          "Gemini WebSocket yopildi",
          "code:",event.code,
          "reason:",event.reason
        
        
        )
        
        setError(
          `Gemini ulanishi yopildi. Kod: ${event.code}. ${event.reason}`

        )

        setStatus("idle")
      }
    } catch (err) {
      console.error(err)

      setError(
        err.response?.data?.detail ||
          err.response?.data?.error ||
          "Ovozli suhbatni boshlashda xatolik yuz berdi."
      )

      setStatus("idle")
      closeLiveConnection()
    }
  }


  function startMicrophoneStreaming(stream, socket) {
    const inputContext = new AudioContext({
      sampleRate: 16000,
    })

    inputContextRef.current = inputContext

    const source =
      inputContext.createMediaStreamSource(stream)

    const processor =
      inputContext.createScriptProcessor(
        4096,
        1,
        1
      )

    const silentGain = inputContext.createGain()
    silentGain.gain.value = 0

    processor.onaudioprocess = (event) => {
      if (socket.readyState !== WebSocket.OPEN) {
        return
      }

      const audioData =
        event.inputBuffer.getChannelData(0)

      const base64Audio =
        float32ToBase64PCM(audioData)

      socket.send(
        JSON.stringify({
          realtimeInput: {
            audio: {
              data: base64Audio,
              mimeType: "audio/pcm;rate=16000",
            },
          },
        })
      )
    }

    source.connect(processor)
    processor.connect(silentGain)
    silentGain.connect(inputContext.destination)

    processorRef.current = processor
    inputContext.resume()
  }


  function stopPlayingAudio() {
    for (const source of audioSourcesRef.current) {
      try {
        source.stop()
      } catch {
        // Audio allaqachon tugagan bo‘lishi mumkin.
      }
    }

    audioSourcesRef.current = []
    nextStartTimeRef.current = 0
  }


  function closeLiveConnection() {
    stopPlayingAudio()

    if (processorRef.current) {
      processorRef.current.disconnect()
      processorRef.current = null
    }

    if (mediaStreamRef.current) {
      for (const track of mediaStreamRef.current.getTracks()) {
        track.stop()
      }

      mediaStreamRef.current = null
    }

    if (inputContextRef.current) {
      inputContextRef.current.close()
      inputContextRef.current = null
    }

    if (outputContextRef.current) {
      outputContextRef.current.close()
      outputContextRef.current = null
    }

    if (socketRef.current) {
      socketRef.current.onclose = null
      socketRef.current.close()
      socketRef.current = null
    }
  }


  async function finishConversation() {
    setStatus("finishing")
    closeLiveConnection()

    try {
      if (sessionIdRef.current) {
        await api.post(
          `/chat/api/sessions/${sessionIdRef.current}/finish/`
        )
      }

      navigate("/analytics")
    } catch (err) {
      console.error(err)
      setError("Sessiyani yakunlab bo‘lmadi.")
      setStatus("idle")
    }
  }


  return (
    <div className="min-h-screen bg-[#f5f7fb]">
      <header className="border-b border-[#e4e7ec] bg-white">
        <div className="mx-auto flex h-20 max-w-6xl items-center justify-between px-5">
          <Link
            to="/dashboard"
            className="flex items-center gap-2 font-semibold text-[#667085]"
          >
            <ArrowLeft size={19} />
            Dashboard
          </Link>

          <div className="text-center">
            <h1 className="font-bold text-[#182033]">
              Live speaking
            </h1>

            <p className="text-xs text-[#198267]">
              {isActive
                ? "Real-time suhbat faol"
                : "AI speaking partner"}
            </p>
          </div>

          <button
            type="button"
            onClick={finishConversation}
            disabled={status === "finishing"}
            className="flex items-center gap-2 rounded-xl bg-red-50 px-4 py-2.5 font-bold text-red-600 disabled:opacity-50"
          >
            <PhoneOff size={18} />
            Tugatish
          </button>
        </div>
      </header>

      <main className="mx-auto max-w-6xl px-5 py-10">
        {error && (
          <div className="mb-6 rounded-xl border border-red-200 bg-red-50 px-4 py-3 text-red-700">
            {error}
          </div>
        )}

        <section className="rounded-[32px] border border-[#e4e7ec] bg-white p-7 text-center shadow-sm md:p-12">
          <div className="relative mx-auto flex h-56 w-56 items-center justify-center">
            {isActive && (
              <>
                <span className="absolute inset-0 animate-ping rounded-full bg-[#3457d5]/10" />
                <span className="absolute inset-5 animate-pulse rounded-full bg-[#3457d5]/10" />
              </>
            )}

            <div
              className={`relative flex h-40 w-40 items-center justify-center rounded-full ${
                isActive
                  ? "bg-[#3457d5] text-white"
                  : "bg-[#edf0ff] text-[#3457d5]"
              }`}
            >
              {isConnecting ? (
                <LoaderCircle
                  size={58}
                  className="animate-spin"
                />
              ) : isActive ? (
                <Radio size={58} />
              ) : (
                <Mic size={58} />
              )}
            </div>
          </div>

          <h2 className="mt-5 text-3xl font-bold text-[#182033]">
            {isConnecting
              ? "Gemini ulanmoqda..."
              : isActive
                ? "Gapiring, SpeakAI sizni tinglayapti"
                : "Ovozli suhbatni boshlang"}
          </h2>

          <p className="mx-auto mt-3 max-w-xl leading-7 text-[#667085]">
            Inglizcha gapiring. Tushunmasangiz o‘zbekcha
            so‘rashingiz mumkin — SpeakAI tushuntirib,
            suhbatni yana inglizchaga qaytaradi.
          </p>

          {!isActive && !isConnecting && (
            <button
              type="button"
              onClick={startConversation}
              className="mt-8 inline-flex items-center gap-3 rounded-2xl bg-[#3457d5] px-8 py-4 font-bold text-white hover:bg-[#2948bd]"
            >
              <Mic size={21} />
              Suhbatni boshlash
            </button>
          )}

          {isActive && (
            <button
              type="button"
              onClick={finishConversation}
              className="mt-8 inline-flex items-center gap-3 rounded-2xl bg-red-500 px-8 py-4 font-bold text-white hover:bg-red-600"
            >
              <PhoneOff size={21} />
              Suhbatni tugatish
            </button>
          )}
        </section>

        <section className="mt-6 grid gap-5 md:grid-cols-2">
          <TranscriptCard
            icon={User}
            title="Siz"
            text={
              userTranscript ||
              "Gapirganingiz shu yerda ko‘rinadi..."
            }
          />

          <TranscriptCard
            icon={Bot}
            title="SpeakAI"
            text={
              aiTranscript ||
              "AI javobining matni shu yerda ko‘rinadi..."
            }
            speaking={isActive}
          />
        </section>

        <div className="mt-6 flex items-center justify-center gap-2 text-sm text-[#667085]">
          <Volume2 size={18} />
          AI javobi ovoz orqali eshitiladi
        </div>
      </main>
    </div>
  )
}


function TranscriptCard({
  icon: Icon,
  title,
  text,
  speaking = false,
}) {
  return (
    <article className="rounded-3xl border border-[#e4e7ec] bg-white p-6">
      <div className="flex items-center gap-3">
        <span className="flex h-10 w-10 items-center justify-center rounded-full bg-[#edf0ff] text-[#3457d5]">
          <Icon size={20} />
        </span>

        <div>
          <h3 className="font-bold text-[#182033]">
            {title}
          </h3>

          {speaking && (
            <p className="text-xs text-[#198267]">
              Live
            </p>
          )}
        </div>
      </div>

      <p className="mt-5 min-h-16 leading-7 text-[#667085]">
        {text}
      </p>
    </article>
  )
}


export default Speaking