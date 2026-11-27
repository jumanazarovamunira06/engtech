import { useEffect, useMemo, useRef, useState } from "react"
import {
  Link,
  useNavigate,
  useSearchParams,
} from "react-router-dom"
import {
  ArrowLeft,
  Bot,
  CheckCircle2,
  Circle,
  Clock3,
  LoaderCircle,
  Mic,
  Pause,
  PhoneOff,
  Play,
  RotateCcw,
  Target,
  User,
} from "lucide-react"

import AppSidebar from "../components/AppSidebar"
import api from "../services/api"
import {
  float32ToBase64PCM,
  playBase64PCM,
} from "../utils/liveAudio"

const LIVE_SAMPLE_RATE = 16000
const PRONUNCIATION_SAMPLE_SECONDS = 90
const MAX_RECORDED_AUDIO_BYTES =
  LIVE_SAMPLE_RATE *
  2 *
  PRONUNCIATION_SAMPLE_SECONDS
// Shundan baland ovoz o'quvchi gapirayotgan vaqt deb hisoblanadi
const VOICE_RMS_THRESHOLD = 0.015

// AI ustoz bosqich tugaganini shu tool orqali taklif qiladi,
// qarorni backend qabul qiladi (levels/lesson_flow.py)
const LESSON_STAGE_TOOL = {
  functionDeclarations: [
    {
      name: "update_lesson_stage",
      description:
        "Report that the current lesson stage is finished " +
        "(completed) or not needed (skipped). The application " +
        "validates it and returns the next instruction.",
      parameters: {
        type: "OBJECT",
        properties: {
          stage: {
            type: "STRING",
            enum: [
              "explanation",
              "guided_practice",
              "correction",
              "free_speaking",
              "final_check",
            ],
          },
          status: {
            type: "STRING",
            enum: ["completed", "skipped"],
          },
        },
        required: ["stage", "status"],
      },
    },
  ],
}

function Speaking() {
  const navigate = useNavigate()
  const [searchParams] = useSearchParams()
  const lessonId = searchParams.get("lesson")
  const grammarId = searchParams.get("grammar")
  const requestedMode = searchParams.get("mode")
  const mode = lessonId
    ? "lesson"
    : grammarId
      ? "grammar"
      : requestedMode === "placement"
      ? "placement"
      : requestedMode === "stage-exam"
        ? "stage-exam"
        : "free"

  const socketRef = useRef(null)
  const mediaStreamRef = useRef(null)
  const inputContextRef = useRef(null)
  const outputContextRef = useRef(null)
  const processorRef = useRef(null)
  const nextStartTimeRef = useRef(0)
  const audioSourcesRef = useRef([])
  const aiPlaybackCountRef = useRef(0)
  const sessionIdRef = useRef(null)
  const assessmentAttemptIdRef = useRef(null)
  const userTranscriptRef = useRef("")
  const aiTranscriptRef = useRef("")
  const messageIdRef = useRef(0)
  const audioChunksRef = useRef([])
  const recordedAudioBytesRef = useRef(0)
  const capturedSampleCountRef = useRef(0)
  const timerRef = useRef(null)
  const questionsRef = useRef([])
  const currentQuestionIndexRef = useRef(0)
  const intentionalCloseRef = useRef(false)
  const exitDialogOpenRef = useRef(false)
  const isPausedRef = useRef(false)
  const lessonStateRef = useRef(null)
  const activeSecondsRef = useRef(0)
  const voicedSampleCountRef = useRef(0)
  // Serverga allaqachon saqlangan vaqt (qolgani keyingi safar yuboriladi)
  const sentSecondsRef = useRef(0)
  const sentSpeakingRef = useRef(0)

  const [messages, setMessages] = useState([])
  const [status, setStatus] = useState("idle")
  const [error, setError] = useState("")
  const [notice, setNotice] = useState("")
  const [userTranscript, setUserTranscript] = useState("")
  const [aiTranscript, setAiTranscript] = useState("")
  const [lesson, setLesson] = useState(null)
  const [grammarTitle, setGrammarTitle] = useState("")
  const [tasks, setTasks] = useState([])
  const [questions, setQuestions] = useState([])
  const [currentQuestionIndex, setCurrentQuestionIndex] =
    useState(0)
  const [elapsedSeconds, setElapsedSeconds] = useState(0)
  const [result, setResult] = useState(null)
  const [feedback, setFeedback] = useState(null)
  const [retryingFeedback, setRetryingFeedback] =
    useState(false)
  const [showExitDialog, setShowExitDialog] =
    useState(false)
  const [exitToDashboard, setExitToDashboard] =
    useState(true)
  const [isPaused, setIsPaused] = useState(false)
  const [isAiSpeaking, setIsAiSpeaking] =
    useState(false)
  const [scenarios, setScenarios] = useState([])
  const [scenarioId, setScenarioId] = useState(null)
  const [situation, setSituation] = useState("")

  const isRolePlay = Boolean(
    scenarioId || situation.trim()
  )
  const selectedScenario = scenarios.find(
    (scenario) => scenario.id === scenarioId
  )

  const isActive = status === "active"
  const isConnecting = status === "connecting"
  const isFinishing = status === "finishing"
  const isAssessment =
    mode === "placement" || mode === "stage-exam"

  const currentQuestion = questions[currentQuestionIndex]
  const lessonIncomplete =
    mode === "lesson" &&
    tasks.some(
      (task) => task.required && task.status !== "completed"
    )

  const pageTitle = useMemo(() => {
    if (mode === "placement") return "Darajani aniqlash"
    if (mode === "stage-exam") return "Bosqich imtihoni"
    if (lesson?.title) return lesson.title
    if (mode === "lesson") return "Dars"
    if (mode === "grammar") {
      return grammarTitle || "Grammatika mashqi"
    }
    if (isRolePlay) {
      return selectedScenario?.title || "Role play"
    }
    return "Erkin speaking"
  }, [lesson, mode, isRolePlay, selectedScenario, grammarTitle])

  useEffect(() => {
    if (mode !== "free") return

    async function loadScenarios() {
      try {
        const response = await api.get(
          "/roleplay/api/scenarios/"
        )
        setScenarios(response.data)
      } catch {
        setScenarios([])
      }
    }

    loadScenarios()
  }, [mode])

  useEffect(() => {
    // "Yakunlash"siz chiqib ketilsa ham vaqt saqlanadi
    const handlePageHide = () => saveProgress({ keepalive: true })
    window.addEventListener("pagehide", handlePageHide)

    return () => {
      window.removeEventListener("pagehide", handlePageHide)
      saveProgress({ keepalive: true })
      intentionalCloseRef.current = true
      closeLiveConnection()
    }
  }, [])

  function resetConversationState() {
    setError("")
    setNotice("")
    setResult(null)
    setFeedback(null)
    setUserTranscript("")
    setAiTranscript("")
    setMessages([])
    setIsPaused(false)
    setIsAiSpeaking(false)
    isPausedRef.current = false
    userTranscriptRef.current = ""
    aiTranscriptRef.current = ""
    // Qayta ulanishda (o'sha sessiya) vaqt hisobi davom etadi
    if (!sessionIdRef.current) {
      audioChunksRef.current = []
      recordedAudioBytesRef.current = 0
      capturedSampleCountRef.current = 0
      activeSecondsRef.current = 0
      voicedSampleCountRef.current = 0
      sentSecondsRef.current = 0
      sentSpeakingRef.current = 0
      setElapsedSeconds(0)
    }
    questionsRef.current = []
    currentQuestionIndexRef.current = 0
    setQuestions([])
    setCurrentQuestionIndex(0)
  }

  async function prepareSession() {
    if (mode === "lesson") {
      const response = await api.post(
        `/levels/api/lessons/${lessonId}/start/`
      )
      const payload = response.data
      const session = payload.session || payload
      const sessionId =
        typeof session === "object"
          ? session.id
          : session

      if (!sessionId) {
        throw new Error("Dars sessiyasi ID si qaytmadi.")
      }

      setLesson(payload.lesson || null)
      applyLessonState(payload.lesson_state)

      // Bosqich ko'rsatmalari faqat backenddan keladi
      return {
        sessionId,
        coachInstruction:
          payload.coach_instruction || "",
        initialPrompt:
          payload.lesson_state?.instruction ||
          "Start the lesson now.",
      }
    }

    if (mode === "placement") {
      const response = await api.post(
        "/levels/api/placement/start/"
      )
      const payload = response.data
      const assessment = payload.assessment
      const sessionId =
        typeof assessment?.session === "object"
          ? assessment.session.id
          : assessment?.session
      const placementQuestions = payload.questions || []

      if (!sessionId || placementQuestions.length === 0) {
        throw new Error(
          "Placement sessiyasi yoki savollari topilmadi."
        )
      }

      assessmentAttemptIdRef.current = assessment.id
      setQuestions(placementQuestions)
      questionsRef.current = placementQuestions

      return {
        sessionId,
        coachInstruction:
          buildAssessmentInstruction(
            "placement",
            placementQuestions
          ),
        initialPrompt: buildQuestionPrompt(
          placementQuestions[0],
          1,
          placementQuestions.length
        ),
      }
    }

    if (mode === "stage-exam") {
      const response = await api.post(
        "/levels/api/stage-exam/start/"
      )
      const payload = response.data
      const attempt = payload.attempt
      const sessionId =
        typeof attempt?.session === "object"
          ? attempt.session.id
          : attempt?.session
      const examQuestions = payload.questions || []

      if (!sessionId || examQuestions.length === 0) {
        throw new Error(
          "Imtihon sessiyasi yoki savollari topilmadi."
        )
      }

      assessmentAttemptIdRef.current = attempt.id
      setQuestions(examQuestions)
      questionsRef.current = examQuestions

      return {
        sessionId,
        coachInstruction:
          buildAssessmentInstruction(
            "stage-exam",
            examQuestions
          ),
        initialPrompt: buildQuestionPrompt(
          examQuestions[0],
          1,
          examQuestions.length
        ),
      }
    }

    if (mode === "grammar") {
      const response = await api.post(
        "/grammar/api/speaking/start/",
        { topic: grammarId }
      )

      setGrammarTitle(response.data.title || "")

      return {
        sessionId: response.data.session,
        coachInstruction: response.data.coach_instruction,
        initialPrompt:
          "Start now. Briefly greet the student in Uzbek, " +
          "explain the grammar point in one or two short " +
          "sentences with one example, then ask them to SAY " +
          "their own sentence using it.",
      }
    }

    if (isRolePlay) {
      const response = await api.post(
        "/roleplay/api/start/",
        scenarioId
          ? { scenario: scenarioId }
          : { situation: situation.trim() }
      )

      return {
        sessionId: response.data.session,
        coachInstruction:
          response.data.coach_instruction,
        initialPrompt:
          "Start the role-play now with one short " +
          "opening line in your role.",
      }
    }

    const response = await api.post(
      "/chat/api/sessions/",
      {
        title: "Free speaking practice",
        session_type: "practice",
      }
    )

    return {
      sessionId: response.data.id,
      coachInstruction: buildFreePracticeInstruction(),
      initialPrompt:
        "Start a short speaking practice. Greet the student " +
        "and ask one simple question suited to their level.",
    }
  }

  async function startConversation() {
    if (isActive || isConnecting || isFinishing) return

    setStatus("connecting")
    resetConversationState()
    intentionalCloseRef.current = false

    try {
      const prepared = await prepareSession()
      sessionIdRef.current = prepared.sessionId

      const tokenResponse = await api.post(
        "/ai/live-token/",
        {
          session: prepared.sessionId,
        }
      )

      const token = tokenResponse.data.token
      const model = tokenResponse.data.model
      const coachInstruction =
        prepared.coachInstruction ||
        tokenResponse.data.coach_instruction ||
        buildFreePracticeInstruction()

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
                    text: coachInstruction,
                  },
                ],
              },
              inputAudioTranscription: {},
              outputAudioTranscription: {},
              ...(mode === "lesson"
                ? { tools: [LESSON_STAGE_TOOL] }
                : {}),
            },
          })
        )
      }

      socket.onmessage = async (event) => {
        const rawData =
          event.data instanceof Blob
            ? await event.data.text()
            : event.data
        const response = JSON.parse(rawData)

        if (response.setupComplete) {
          startMicrophoneStreaming(mediaStream, socket)
          setStatus("active")
          startElapsedTimer()

          socket.send(
            JSON.stringify({
              realtimeInput: {
                text: prepared.initialPrompt,
              },
            })
          )
          return
        }

        if (response.toolCall) {
          await handleToolCall(response.toolCall, socket)
          return
        }

        const serverContent = response.serverContent
        if (!serverContent) return

        if (serverContent.interrupted) {
          stopPlayingAudio()
        }

        if (serverContent.inputTranscription?.text) {
          const transcriptPart =
            serverContent.inputTranscription.text

          if (!containsUnsupportedScript(transcriptPart)) {
            userTranscriptRef.current = (
              `${userTranscriptRef.current} ` +
              transcriptPart
            ).trim()
            setUserTranscript(userTranscriptRef.current)
          }
        }

        if (serverContent.outputTranscription?.text) {
          aiTranscriptRef.current = (
            `${aiTranscriptRef.current} ` +
            serverContent.outputTranscription.text
          ).trim()
          setAiTranscript(aiTranscriptRef.current)
        }

        const parts =
          serverContent.modelTurn?.parts || []

        for (const part of parts) {
          const audioData = part.inlineData?.data

          if (
            audioData &&
            outputContextRef.current &&
            !isPausedRef.current
          ) {
            const source = playBase64PCM(
              audioData,
              outputContextRef.current,
              nextStartTimeRef
            )

            aiPlaybackCountRef.current += 1
            setIsAiSpeaking(true)
            source.addEventListener(
              "ended",
              () => {
                aiPlaybackCountRef.current = Math.max(
                  0,
                  aiPlaybackCountRef.current - 1
                )

                if (
                  aiPlaybackCountRef.current === 0
                ) {
                  setIsAiSpeaking(false)
                }
              },
              { once: true }
            )
            audioSourcesRef.current.push(source)
          }
        }

        if (serverContent.turnComplete) {
          await handleCompletedTurn(socket)
        }
      }

      socket.onerror = () => {
        setError(
          "Gemini Live bilan bog‘lanishda xatolik yuz berdi."
        )
        setStatus("idle")
        closeLiveConnection()
      }

      socket.onclose = (event) => {
        if (intentionalCloseRef.current) return

        console.error(
          "Gemini WebSocket yopildi",
          event.code,
          event.reason
        )
        setError(
          "AI ulanishi uzildi. Darsni qayta davom " +
          "ettirishingiz mumkin."
        )
        setStatus("idle")
        stopElapsedTimer()
      }
    } catch (err) {
      console.error(err)
      setError(getErrorMessage(err))
      setStatus("idle")
      intentionalCloseRef.current = true
      closeLiveConnection()
    }
  }

  function applyLessonState(state) {
    if (!state) return

    lessonStateRef.current = state
    setTasks(state.stages || [])

    if (state.all_done) {
      setNotice(
        "Barcha bosqichlar bajarildi. Natijani ko‘rish uchun " +
          "“Yakunlash” tugmasini bosing."
      )
    }
  }

  async function saveTranscript(userText, aiText) {
    if (!sessionIdRef.current || (!userText && !aiText)) {
      return null
    }

    const payload = {
      session: sessionIdRef.current,
      user_transcript: userText,
      ai_transcript: aiText,
    }

    // Javob yo'qolmasligi uchun bir marta qayta urinadi
    for (let attempt = 0; attempt < 2; attempt += 1) {
      try {
        const response = await api.post(
          "/chat/api/live-transcript/",
          payload
        )
        return response.data
      } catch (saveError) {
        console.error(
          "Suhbat matnini saqlab bo‘lmadi:",
          saveError.response?.data || saveError.message
        )

        if (attempt === 0) {
          await new Promise((resolve) =>
            setTimeout(resolve, 1000)
          )
        }
      }
    }

    return null
  }

  function takeTranscript(sender) {
    const ref =
      sender === "user" ? userTranscriptRef : aiTranscriptRef
    const text = ref.current
    ref.current = ""

    if (sender === "user") {
      setUserTranscript("")
    } else {
      setAiTranscript("")
    }

    if (text) {
      messageIdRef.current += 1
      setMessages((previous) => [
        ...previous,
        {
          id: `${sender}-${messageIdRef.current}`,
          sender,
          text,
        },
      ])
    }

    return text
  }

  // AI tool chaqirganda o'quvchi javobi avval joriy bosqichga
  // yoziladi, keyin AI signali backendda tekshiriladi.
  async function handleToolCall(toolCall, socket) {
    const functionResponses = []

    for (const call of toolCall.functionCalls || []) {
      let result = {
        accepted: false,
        message: "Unknown tool.",
      }

      if (call.name === "update_lesson_stage") {
        try {
          const turnData = await saveTranscript(
            takeTranscript("user"),
            ""
          )
          applyLessonState(turnData?.lesson_state)

          const response = await api.post(
            `/levels/api/lessons/sessions/${sessionIdRef.current}/stage/`,
            call.args || {}
          )
          const state = response.data
          applyLessonState(state)

          result = {
            accepted: state.accepted,
            message: state.message,
            current_stage: state.current_stage,
            next_instruction:
              state.instruction ||
              turnData?.lesson_state?.instruction ||
              "",
          }
        } catch (stageError) {
          console.error(stageError)
          result = {
            accepted: false,
            message:
              "The application could not save the stage. " +
              "Continue the current stage.",
          }
        }
      }

      functionResponses.push({
        id: call.id,
        name: call.name,
        response: result,
      })
    }

    if (socket.readyState === WebSocket.OPEN) {
      socket.send(
        JSON.stringify({
          toolResponse: { functionResponses },
        })
      )
    }
  }

  async function handleCompletedTurn(socket) {
    const completedUserTranscript = takeTranscript("user")
    const completedAiTranscript = takeTranscript("ai")

    const saved = await saveTranscript(
      completedUserTranscript,
      completedAiTranscript
    )

    // Backend bosqichni o'zi almashtirgan bo'lsa (yetarli javob
    // yig'ilgan), yangi bosqich ko'rsatmasi AI'ga yuboriladi
    const state = saved?.lesson_state

    if (state) {
      applyLessonState(state)

      if (
        state.changed &&
        state.instruction &&
        socket.readyState === WebSocket.OPEN
      ) {
        socket.send(
          JSON.stringify({
            realtimeInput: { text: state.instruction },
          })
        )
      }
    }

    if (
      isAssessment &&
      completedUserTranscript &&
      questionsRef.current.length > 0
    ) {
      await saveAssessmentAnswer(
        completedUserTranscript,
        socket
      )
    }
  }

  async function saveAssessmentAnswer(transcript, socket) {
    const questionIndex =
      currentQuestionIndexRef.current
    const question =
      questionsRef.current[questionIndex]

    if (!question || isHelpRequest(transcript)) {
      return
    }

    try {
      if (mode === "placement") {
        await api.post(
          "/levels/api/placement/answer/",
          {
            question: question.id,
            transcript,
          }
        )
      } else {
        await api.post(
          "/levels/api/stage-exam/answer/",
          {
            attempt:
              assessmentAttemptIdRef.current,
            question: question.id,
            transcript,
          }
        )
      }

      const nextIndex = questionIndex + 1
      currentQuestionIndexRef.current = nextIndex
      setCurrentQuestionIndex(nextIndex)

      if (
        nextIndex < questionsRef.current.length &&
        socket.readyState === WebSocket.OPEN
      ) {
        const nextQuestion =
          questionsRef.current[nextIndex]

        socket.send(
          JSON.stringify({
            realtimeInput: {
              text: buildQuestionPrompt(
                nextQuestion,
                nextIndex + 1,
                questionsRef.current.length
              ),
            },
          })
        )
      } else {
        setNotice(
          "Barcha savollarga javob berdingiz. " +
          "Endi “Yakunlash” tugmasini bosing."
        )

        if (socket.readyState === WebSocket.OPEN) {
          socket.send(
            JSON.stringify({
              realtimeInput: {
                text:
                  "All questions are answered. Briefly tell " +
                  "the student in Uzbek to press the finish " +
                  "button. Do not ask another question.",
              },
            })
          )
        }
      }
    } catch (saveError) {
      console.error(saveError)
      setError(
        saveError.response?.data?.detail ||
          "Javobni saqlab bo‘lmadi. Qayta ayting."
      )
    }
  }

  function startMicrophoneStreaming(stream, socket) {
    const inputContext = new AudioContext({
      sampleRate: LIVE_SAMPLE_RATE,
    })
    inputContextRef.current = inputContext

    const source =
      inputContext.createMediaStreamSource(stream)
    const processor =
      inputContext.createScriptProcessor(2048, 1, 1)
    const silentGain = inputContext.createGain()
    silentGain.gain.value = 0

    processor.onaudioprocess = (event) => {
      if (
        socket.readyState !== WebSocket.OPEN ||
        exitDialogOpenRef.current ||
        isPausedRef.current
      ) {
        return
      }

      const input =
        event.inputBuffer.getChannelData(0)
      const normalized =
        resampleAudio(
          input,
          inputContext.sampleRate,
          LIVE_SAMPLE_RATE
        )
      const pcm = float32ToInt16(normalized)

      // AI gapirayotgan vaqtda mikrofon signalini Gemini'ga
      // qayta yubormaymiz. Bu karnaydagi AI ovozining user
      // transkripti sifatida yozilib qolishini oldini oladi.
      if (aiPlaybackCountRef.current > 0) return

      capturedSampleCountRef.current += pcm.length

      if (getRms(normalized) > VOICE_RMS_THRESHOLD) {
        voicedSampleCountRef.current += pcm.length
      }

      storeAudioChunk(pcm)

      socket.send(
        JSON.stringify({
          realtimeInput: {
            audio: {
              data: float32ToBase64PCM(normalized),
              mimeType:
                `audio/pcm;rate=${LIVE_SAMPLE_RATE}`,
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

  function storeAudioChunk(pcm) {
    const remainingBytes =
      MAX_RECORDED_AUDIO_BYTES -
      recordedAudioBytesRef.current

    if (remainingBytes <= 0) return

    const allowedSamples = Math.floor(
      remainingBytes / 2
    )
    const chunk =
      pcm.length <= allowedSamples
        ? pcm
        : pcm.slice(0, allowedSamples)

    audioChunksRef.current.push(chunk)
    recordedAudioBytesRef.current +=
      chunk.byteLength
  }

  // Faol dars vaqti: AI gapirgan vaqt ham kiradi, pauza kirmaydi
  function startElapsedTimer() {
    stopElapsedTimer()
    timerRef.current = window.setInterval(() => {
      activeSecondsRef.current += 1
      setElapsedSeconds(activeSecondsRef.current)

      if (activeSecondsRef.current % 15 === 0) {
        saveProgress()
      }
    }, 1000)
  }

  // Oxirgi saqlashdan keyingi vaqtni oladi va "yuborildi" deb belgilaydi
  function takeUnsentTime() {
    const speaking = Math.floor(
      voicedSampleCountRef.current / LIVE_SAMPLE_RATE
    )
    const unsent = {
      duration_seconds:
        activeSecondsRef.current - sentSecondsRef.current,
      speaking_seconds: speaking - sentSpeakingRef.current,
    }

    sentSecondsRef.current = activeSecondsRef.current
    sentSpeakingRef.current = speaking
    return unsent
  }

  function saveProgress({ keepalive = false } = {}) {
    if (!sessionIdRef.current) return

    const unsent = takeUnsentTime()
    if (unsent.duration_seconds <= 0) return

    const url = `/chat/api/sessions/${sessionIdRef.current}/progress/`

    // Sahifa yopilayotganda oddiy so'rov uzilib qoladi,
    // keepalive bilan brauzer uni oxirigacha yuboradi
    if (keepalive) {
      fetch(`${import.meta.env.VITE_API_BASE_URL || ""}${url}`, {
        method: "POST",
        keepalive: true,
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${localStorage.getItem("access_token")}`,
        },
        body: JSON.stringify(unsent),
      }).catch(() => {})
      return
    }

    api.post(url, unsent).catch(() => {
      // Saqlanmadi: keyingi safar qayta yuboriladi
      sentSecondsRef.current -= unsent.duration_seconds
      sentSpeakingRef.current -= unsent.speaking_seconds
    })
  }

  function stopElapsedTimer() {
    if (timerRef.current) {
      window.clearInterval(timerRef.current)
      timerRef.current = null
    }
  }

  function stopPlayingAudio() {
    for (const source of audioSourcesRef.current) {
      try {
        source.stop()
      } catch {
        // Audio allaqachon tugagan.
      }
    }
    audioSourcesRef.current = []
    aiPlaybackCountRef.current = 0
    setIsAiSpeaking(false)
    nextStartTimeRef.current = 0
  }

  function closeLiveConnection() {
    stopElapsedTimer()
    stopPlayingAudio()

    if (processorRef.current) {
      processorRef.current.disconnect()
      processorRef.current.onaudioprocess = null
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

  async function uploadSessionAudio() {
    // Audio faqat dars baholashida (talaffuz uchun) ishlatiladi
    if (
      mode !== "lesson" ||
      !sessionIdRef.current ||
      audioChunksRef.current.length === 0
    ) {
      return false
    }

    const audioBlob = buildWavBlob(
      audioChunksRef.current,
      LIVE_SAMPLE_RATE
    )
    const formData = new FormData()
    formData.append(
      "session",
      String(sessionIdRef.current)
    )
    formData.append(
      "audio",
      audioBlob,
      `speaking-session-${sessionIdRef.current}.wav`
    )

    await api.post("/chat/api/messages/", formData)
    return true
  }

  async function finishConversation({
    goToDashboard = false,
  } = {}) {
    if (!sessionIdRef.current || isFinishing) return

    if (
      isAssessment &&
      currentQuestionIndexRef.current <
        questionsRef.current.length
    ) {
      setError(
        `Avval barcha savollarga javob bering. ` +
          `Qolgan savollar: ${
            questionsRef.current.length -
            currentQuestionIndexRef.current
          } ta.`
      )
      return
    }

    setStatus("finishing")
    setError("")
    window.scrollTo({
      top: 0,
      behavior: "smooth",
    })
    intentionalCloseRef.current = true
    closeLiveConnection()

    try {
      try {
        await uploadSessionAudio()
      } catch (audioError) {
        console.error(
          "Audio saqlanmadi:",
          audioError.response?.data || audioError.message
        )
        setNotice(
          "Audio saqlanmadi, lekin matn bo‘yicha natija chiqariladi."
        )
      }

      let response

      if (mode === "placement") {
        response = await api.post(
          "/levels/api/placement/finish/"
        )
      } else if (mode === "stage-exam") {
        response = await api.post(
          `/levels/api/stage-exam/${assessmentAttemptIdRef.current}/finish/`
        )
      } else {
        // Faqat hali saqlanmagan qismi yuboriladi
        response = await api.post(
          `/chat/api/sessions/${sessionIdRef.current}/finish/`,
          takeUnsentTime()
        )
      }

      setResult(response.data)
      setStatus("completed")

      // Grammatika mashqi alohida bo'lim: umumiy baho chiqarilmaydi
      if (mode === "lesson" || mode === "free") {
        await loadSessionFeedback(
          response.data.feedback_created
        )
      }

      if (goToDashboard) {
        navigate("/dashboard")
      }
    } catch (err) {
      console.error(err)
      setError(getErrorMessage(err))
      setStatus("idle")
    }
  }

  function requestDashboardExit() {
    if (isFinishing) return

    const hasUnfinishedSession =
      sessionIdRef.current &&
      status !== "completed" &&
      !result

    if (!hasUnfinishedSession) {
      navigate("/dashboard")
      return
    }

    exitDialogOpenRef.current = true
    setExitToDashboard(true)
    setShowExitDialog(true)
  }

  // Majburiy bosqichlar tugamagan darsni yakunlashdan oldin
  // ogohlantiradi (backend baribir o'zlashtirilgan deb belgilamaydi)
  function requestFinish() {
    if (
      mode === "lesson" &&
      lessonStateRef.current &&
      !lessonStateRef.current.can_finish
    ) {
      exitDialogOpenRef.current = true
      setExitToDashboard(false)
      setShowExitDialog(true)
      return
    }

    finishConversation()
  }

  function togglePause() {
    const socket = socketRef.current

    if (
      !isActive ||
      !socket ||
      socket.readyState !== WebSocket.OPEN
    ) {
      return
    }

    if (!isPausedRef.current) {
      isPausedRef.current = true
      setIsPaused(true)
      stopElapsedTimer()
      stopPlayingAudio()
      setNotice(
        "Dars pauzada. Tayyor bo‘lganda davom ettiring."
      )

      socket.send(
        JSON.stringify({
          realtimeInput: {
            text:
              "Pause the lesson now. Do not ask a new " +
              "question and wait silently until the " +
              "application tells you to resume.",
          },
        })
      )
      return
    }

    isPausedRef.current = false
    setIsPaused(false)
    setNotice("")
    startElapsedTimer()

    socket.send(
      JSON.stringify({
        realtimeInput: {
          text:
            "Resume the lesson from the current unfinished " +
            "task. Do not restart the lesson and do not " +
            "repeat completed tasks. Repeat only the last " +
            "unfinished question if necessary.",
        },
      })
    )
  }

  function cancelDashboardExit() {
    exitDialogOpenRef.current = false
    setShowExitDialog(false)
  }

  async function finishAndExitToDashboard() {
    exitDialogOpenRef.current = false
    setShowExitDialog(false)

    await finishConversation({
      goToDashboard: exitToDashboard,
    })
  }

  async function loadSessionFeedback(shouldLoad) {
    if (!shouldLoad || !sessionIdRef.current) return

    try {
      const response = await api.get(
        `/chat/api/sessions/${sessionIdRef.current}/feedback/`
      )
      setFeedback(response.data)
    } catch (err) {
      if (err.response?.status !== 404) {
        console.error(err)
      }
    }
  }

  async function retryFeedback() {
    if (!sessionIdRef.current) return

    setRetryingFeedback(true)
    setError("")

    try {
      const response = await api.post(
        `/chat/api/sessions/${sessionIdRef.current}/retry-feedback/`
      )
      setFeedback(response.data.feedback)
      setResult((current) => ({
        ...current,
        feedback_created: true,
      }))
    } catch (err) {
      setError(getErrorMessage(err))
    } finally {
      setRetryingFeedback(false)
    }
  }

  return (
    <div className="min-h-screen bg-[#f6f8fc] pb-24 text-[#172033] lg:pb-0">
      <AppSidebar active="speaking" />

      <div className="lg:pl-64">
      <header className="sticky top-0 z-30 border-b border-[#e8ecf3] bg-white/95 backdrop-blur">
        <div className="mx-auto flex min-h-20 max-w-7xl items-center justify-between gap-3 px-5 md:px-8">
          <button
            type="button"
            onClick={requestDashboardExit}
            disabled={isFinishing}
            className="flex items-center gap-2 rounded-xl px-3 py-2 font-bold text-slate-600 transition hover:bg-slate-100 hover:text-slate-950"
          >
            <ArrowLeft size={19} />
            Dashboard
          </button>

          <div className="text-center">
            <h1 className="font-black tracking-tight text-slate-950">
              {pageTitle}
            </h1>
            <p className="text-xs text-[#198267]">
              {isActive
                ? isPaused
                  ? "Dars pauzada"
                  : "SpeakAI ustoz tinglayapti"
                : mode === "lesson"
                  ? "AI bilan teacher-led dars"
                  : isAssessment
                    ? "Speaking baholash"
                    : isRolePlay
                      ? "Vaziyatli suhbat"
                      : "Erkin mashq"}
            </p>
          </div>

          <button
            type="button"
            onClick={requestFinish}
            disabled={
              !sessionIdRef.current ||
              isFinishing ||
              status === "completed"
            }
            className="flex items-center gap-2 rounded-xl border border-red-100 bg-red-50 px-3 py-2.5 font-bold text-red-600 transition hover:bg-red-100 disabled:cursor-not-allowed disabled:opacity-40 sm:px-4"
          >
            <PhoneOff size={18} />
            <span className="hidden sm:inline">Yakunlash</span>
          </button>
        </div>
      </header>

      <main className="mx-auto max-w-7xl px-5 py-7 md:px-8 md:py-8">
        {error && (
          <div className="mb-6 rounded-xl border border-red-200 bg-red-50 px-4 py-3 text-red-700">
            {error}
          </div>
        )}

        {notice && (
          <div className="mb-6 rounded-xl border border-blue-200 bg-blue-50 px-4 py-3 text-blue-700">
            {notice}
          </div>
        )}

        {result ? (
          <ResultPanel
            mode={mode}
            result={result}
            feedback={feedback}
            retryingFeedback={retryingFeedback}
            onRetryFeedback={retryFeedback}
          />
        ) : (
          <>
            {isAssessment && questions.length > 0 && (
              <AssessmentProgress
                questions={questions}
                currentIndex={currentQuestionIndex}
              />
            )}

            {mode === "lesson" && tasks.length > 0 && (
              <TaskStrip tasks={tasks} />
            )}

            <section className="relative overflow-hidden rounded-[24px] border border-[#e5eaf2] bg-white px-5 py-8 text-center shadow-[0_8px_30px_rgba(31,54,91,0.06)] md:px-8 md:py-10">
              <div className="relative mx-auto mb-6 inline-flex items-center justify-center gap-2 rounded-full border border-[#e3e9f2] bg-[#f7f9fc] px-4 py-2 text-sm font-bold tabular-nums text-[#526078]">
                <Clock3 size={17} />
                {formatDuration(elapsedSeconds)}
              </div>

              <TeacherAvatar
                speaking={
                  isActive &&
                  isAiSpeaking &&
                  !isPaused
                }
                active={isActive}
                paused={isPaused}
                loading={
                  isConnecting || isFinishing
                }
              />

              <h2 className="relative mt-4 text-xl font-bold tracking-tight text-[#172033] md:text-2xl">
                {isConnecting
                  ? "Dars tayyorlanmoqda..."
                  : isFinishing
                    ? "Natija hisoblanmoqda..."
                    : isActive
                      ? isPaused
                        ? "Dars pauzada"
                        : "Gapiring, SpeakAI sizni tinglayapti"
                      : "Ovozli mashg‘ulotni boshlang"}
              </h2>

              {isAssessment && currentQuestion ? (
                <div className="relative mx-auto mt-4 max-w-2xl rounded-xl border border-[#dfe8fa] bg-[#f3f7ff] p-5 text-left">
                  <p className="text-sm font-bold text-[#1769ff]">
                    {currentQuestionIndex + 1}-savol · kamida{" "}
                    {currentQuestion.minimum_sentences} ta gap
                  </p>
                  <p className="mt-2 text-lg font-semibold leading-7 text-[#172033]">
                    {currentQuestion.question_text}
                  </p>
                </div>
              ) : (
                <p className="relative mx-auto mt-2 max-w-xl text-sm leading-6 text-[#707b91] md:text-base md:leading-7">
                  Inglizcha gapiring. Tushunmasangiz
                  o‘zbekcha so‘rashingiz mumkin — ustoz
                  tushuntirib, mashqni yana inglizchaga
                  qaytaradi.
                </p>
              )}

              {mode === "free" && status === "idle" && (
                <TopicPicker
                  scenarios={scenarios}
                  selectedScenario={selectedScenario}
                  situation={situation}
                  onSelect={(id) => {
                    setScenarioId(id)
                    setSituation("")
                  }}
                  onSituationChange={(text) => {
                    setSituation(text)
                    setScenarioId(null)
                  }}
                />
              )}

              {!isActive &&
                !isConnecting &&
                !isFinishing && (
                  <button
                    type="button"
                    onClick={startConversation}
                    className="relative mt-6 inline-flex items-center gap-3 rounded-xl bg-[#1769ff] px-7 py-3.5 font-bold text-white shadow-md shadow-blue-200 transition hover:bg-[#0758e8]"
                  >
                    <Mic size={21} />
                    {sessionIdRef.current
                      ? "Davom ettirish"
                      : "Boshlash"}
                  </button>
                )}

              {isActive && (
                <div className="relative mt-6 flex flex-col items-center justify-center gap-3 sm:flex-row">
                  <button
                    type="button"
                    onClick={togglePause}
                    className={`inline-flex items-center gap-3 rounded-2xl px-7 py-4 font-bold text-white ${
                      isPaused
                        ? "bg-emerald-600 hover:bg-emerald-700"
                        : "bg-amber-500 hover:bg-amber-600"
                    }`}
                  >
                    {isPaused ? (
                      <Play size={21} />
                    ) : (
                      <Pause size={21} />
                    )}
                    {isPaused
                      ? "Davom ettirish"
                      : "Pauza"}
                  </button>

                  <button
                    type="button"
                    onClick={requestFinish}
                    className="inline-flex items-center gap-3 rounded-2xl bg-red-500 px-8 py-4 font-bold text-white hover:bg-red-600"
                  >
                    <PhoneOff size={21} />
                    Yakunlash
                  </button>
                </div>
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
                title="SpeakAI ustoz"
                text={
                  aiTranscript ||
                  "Ustoz javobining matni shu yerda ko‘rinadi..."
                }
                speaking={isActive}
              />
            </section>

            <ConversationHistory messages={messages} />
          </>
        )}
      </main>
      </div>

      {showExitDialog && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-[#101828]/55 px-5">
          <div
            role="dialog"
            aria-modal="true"
            aria-labelledby="exit-dialog-title"
            className="w-full max-w-lg rounded-3xl bg-white p-6 shadow-2xl md:p-8"
          >
            <h2
              id="exit-dialog-title"
              className="text-2xl font-bold text-[#182033]"
            >
              Dars hali tugamagan
            </h2>

            <p className="mt-3 leading-7 text-[#667085]">
              {lessonIncomplete
                ? "Majburiy bosqichlar (tushuntirish, erkin " +
                  "gapirish, yakuniy tekshiruv) hali tugamagan. " +
                  "Hozir yakunlasangiz javoblaringiz saqlanadi va " +
                  "baholanadi, lekin dars o‘zlashtirilgan " +
                  "hisoblanmaydi."
                : "Dashboardga chiqishdan oldin dars yakunlanadi " +
                  "va hozirgacha aytgan javoblaringiz baholanadi."}
            </p>

            <div className="mt-7 flex flex-col-reverse gap-3 sm:flex-row sm:justify-end">
              <button
                type="button"
                onClick={cancelDashboardExit}
                className="rounded-xl border border-[#d0d5dd] px-5 py-3 font-bold text-[#344054] hover:bg-[#f7f8fa]"
              >
                Darsga qaytish
              </button>

              <button
                type="button"
                onClick={finishAndExitToDashboard}
                className="rounded-xl bg-[#3457d5] px-5 py-3 font-bold text-white hover:bg-[#2948bd]"
              >
                {exitToDashboard
                  ? "Yakunlash va Dashboardga chiqish"
                  : "Baribir yakunlash"}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}

function TeacherAvatar({
  speaking,
  active,
  paused,
  loading,
}) {
  return (
    <div
      className="relative mx-auto h-44 w-44"
      aria-label={
        speaking
          ? "SpeakAI ustoz gapiryapti"
          : "SpeakAI ustoz"
      }
    >
      <style>{`
        @keyframes speakai-mouth {
          0%, 100% { transform: scaleY(0.35); }
          50% { transform: scaleY(1); }
        }

        .speakai-mouth {
          transform-box: fill-box;
          transform-origin: center;
          animation: speakai-mouth 0.28s ease-in-out infinite;
        }
      `}</style>

      <div
        className={`absolute inset-1 rounded-full transition ${
          speaking
            ? "bg-[#1769ff]/10 ring-8 ring-[#1769ff]/5"
            : "bg-[#eef4ff]"
        }`}
      />

      <svg
        viewBox="0 0 180 180"
        className="relative h-full w-full drop-shadow-[0_16px_24px_rgba(31,54,91,0.16)]"
        role="img"
        aria-hidden="true"
      >
        <defs>
          <linearGradient
            id="avatarBackground"
            x1="28"
            y1="18"
            x2="154"
            y2="170"
            gradientUnits="userSpaceOnUse"
          >
            <stop stopColor="#F1F6FF" />
            <stop offset="1" stopColor="#E8E7FF" />
          </linearGradient>
          <linearGradient
            id="avatarShirt"
            x1="52"
            y1="125"
            x2="131"
            y2="178"
            gradientUnits="userSpaceOnUse"
          >
            <stop stopColor="#1769FF" />
            <stop offset="1" stopColor="#745CFF" />
          </linearGradient>
        </defs>

        <circle
          cx="90"
          cy="90"
          r="82"
          fill="url(#avatarBackground)"
          stroke="#FFFFFF"
          strokeWidth="5"
        />

        <path
          d="M38 174C41 142 59 126 90 126C121 126 139 142 142 174H38Z"
          fill="url(#avatarShirt)"
        />
        <path
          d="M76 112H104V137C97 143 83 143 76 137V112Z"
          fill="#F2BE9B"
        />

        <ellipse
          cx="90"
          cy="75"
          rx="46"
          ry="50"
          fill="#2D3550"
        />
        <circle cx="48" cy="82" r="9" fill="#F7CAA9" />
        <circle cx="132" cy="82" r="9" fill="#F7CAA9" />
        <ellipse
          cx="90"
          cy="78"
          rx="39"
          ry="45"
          fill="#FFD7B8"
        />

        <path
          d="M52 67C55 36 72 25 92 25C118 25 129 43 129 68C116 62 108 51 104 42C94 56 77 65 52 67Z"
          fill="#303852"
        />

        <path
          d="M67 75C71 72 76 72 80 75"
          fill="none"
          stroke="#4B5266"
          strokeWidth="2.4"
          strokeLinecap="round"
        />
        <path
          d="M100 75C104 72 109 72 113 75"
          fill="none"
          stroke="#4B5266"
          strokeWidth="2.4"
          strokeLinecap="round"
        />
        <circle cx="74" cy="82" r="3.2" fill="#26304A" />
        <circle cx="106" cy="82" r="3.2" fill="#26304A" />
        <circle cx="73" cy="81" r="1" fill="#FFFFFF" />
        <circle cx="105" cy="81" r="1" fill="#FFFFFF" />

        <path
          d="M90 84L87 95C89 97 92 97 94 95"
          fill="none"
          stroke="#D89B7C"
          strokeWidth="2"
          strokeLinecap="round"
          strokeLinejoin="round"
        />

        <circle
          cx="63"
          cy="96"
          r="5"
          fill="#F6A6A0"
          opacity="0.3"
        />
        <circle
          cx="117"
          cy="96"
          r="5"
          fill="#F6A6A0"
          opacity="0.3"
        />

        {speaking ? (
          <ellipse
            cx="90"
            cy="108"
            rx="8"
            ry="7"
            fill="#A94E5D"
            className="speakai-mouth"
          />
        ) : (
          <path
            d="M82 105C87 111 94 111 99 105"
            fill="none"
            stroke="#A94E5D"
            strokeWidth="3"
            strokeLinecap="round"
          />
        )}

        <path
          d="M49 72C44 45 59 30 78 24"
          fill="none"
          stroke="#1769FF"
          strokeWidth="5"
          strokeLinecap="round"
        />
        <rect
          x="43"
          y="70"
          width="10"
          height="25"
          rx="5"
          fill="#1769FF"
        />
        <path
          d="M48 94C50 106 57 112 67 114"
          fill="none"
          stroke="#1769FF"
          strokeWidth="3"
          strokeLinecap="round"
        />
        <circle cx="69" cy="114" r="4" fill="#1769FF" />
      </svg>

      <span
        className={`absolute bottom-2 right-3 flex h-8 w-8 items-center justify-center rounded-full border-4 border-white ${
          paused
            ? "bg-amber-500 text-white"
            : active
              ? "bg-emerald-500 text-white"
              : "bg-slate-300 text-white"
        }`}
      >
        {loading ? (
          <LoaderCircle
            size={15}
            className="animate-spin"
          />
        ) : paused ? (
          <Pause size={14} />
        ) : (
          <span className="h-2.5 w-2.5 rounded-full bg-white" />
        )}
      </span>
    </div>
  )
}

function TopicPicker({
  scenarios,
  selectedScenario,
  situation,
  onSelect,
  onSituationChange,
}) {
  const topics = [
    { id: null, title: "Erkin suhbat" },
    ...scenarios,
  ]
  const selectedId = situation.trim()
    ? undefined
    : selectedScenario?.id || null

  return (
    <div className="relative mx-auto mt-6 max-w-2xl text-left">
      <p className="text-sm font-bold text-[#172033]">
        Mavzuni tanlang
      </p>

      <div className="mt-3 flex flex-wrap gap-2">
        {topics.map((topic) => (
          <button
            key={topic.id}
            type="button"
            onClick={() => onSelect(topic.id)}
            className={`rounded-full border px-3.5 py-1.5 text-sm font-semibold transition ${
              selectedId === topic.id
                ? "border-[#1769ff] bg-[#1769ff] text-white shadow-sm"
                : "border-[#dfe5ee] bg-white text-[#526078] hover:border-[#1769ff] hover:text-[#1769ff]"
            }`}
          >
            {topic.title}
          </button>
        ))}
      </div>

      {selectedScenario && (
        <p className="mt-3 text-sm leading-6 text-[#707b91]">
          {selectedScenario.description}
        </p>
      )}

      <textarea
        value={situation}
        onChange={(event) =>
          onSituationChange(event.target.value)
        }
        maxLength={500}
        rows={2}
        placeholder="Yoki o‘z mavzuingizni yozing. Masalan: Men aeroportdaman, sen pasport nazoratchisisan."
        className="mt-4 w-full resize-none rounded-2xl border border-[#dfe5ee] bg-white px-4 py-3 text-sm leading-6 outline-none placeholder:text-[#98a2b3] focus:border-[#1769ff]"
      />
    </div>
  )
}

function AssessmentProgress({ questions, currentIndex }) {
  const answered = Math.min(currentIndex, questions.length)

  return (
    <section className="mb-6 rounded-3xl border border-[#e4e7ec] bg-white p-5">
      <div className="flex items-center justify-between gap-4">
        <div>
          <p className="text-sm font-semibold text-[#667085]">
            Savollar
          </p>
          <p className="mt-1 font-bold text-[#182033]">
            {answered}/{questions.length} javob saqlandi
          </p>
        </div>
        <Target className="text-[#3457d5]" />
      </div>
      <div className="mt-4 flex gap-2">
        {questions.map((question, index) => (
          <span
            key={question.id}
            className={`h-2 flex-1 rounded-full ${
              index < answered
                ? "bg-emerald-500"
                : index === currentIndex
                  ? "bg-[#3457d5]"
                  : "bg-[#e8ebf0]"
            }`}
          />
        ))}
      </div>
    </section>
  )
}

function TaskStrip({ tasks }) {
  return (
    <section className="mb-6 rounded-[22px] border border-[#e5eaf2] bg-white p-5 shadow-[0_6px_22px_rgba(31,54,91,0.05)]">
      <div>
        <p className="font-black text-slate-950">
          Bugungi dars yo‘li
        </p>
        <p className="mt-1 text-sm text-slate-500">
          Ustoz bosqichlarni tartib bilan olib boradi.
          Mashq va tuzatish kerak bo‘lmasa o‘tkazib yuboriladi.
        </p>
      </div>
      <div className="mt-4 grid gap-3 sm:grid-cols-2 lg:grid-cols-5">
        {tasks.map((task, index) => {
          const taskStatus = task.status || "pending"

          return (
            <div
              key={task.task_id || index}
              className={`rounded-2xl border p-4 ${
                taskStatus === "completed"
                  ? "border-emerald-200 bg-emerald-50"
                  : taskStatus === "in_progress"
                    ? "border-indigo-200 bg-indigo-50"
                    : "border-slate-100 bg-slate-50"
              }`}
            >
              <div className="flex items-center gap-2">
                {taskStatus === "completed" ? (
                  <CheckCircle2
                    size={17}
                    className="text-emerald-600"
                  />
                ) : (
                  <Circle
                    size={17}
                    className="text-[#98a2b3]"
                  />
                )}
                <span className="text-xs font-bold text-[#667085]">
                  {index + 1}-qadam
                  {task.required ? " · majburiy" : ""}
                </span>
              </div>
              <p className="mt-2 text-sm font-semibold text-[#182033]">
                {getLocalizedTaskTitle(task.stage, task.title, index)}
              </p>
              <p className="mt-1 text-xs leading-5 text-slate-500">
                {taskStatus === "skipped"
                  ? "Kerak bo‘lmadi, o‘tkazib yuborildi"
                  : getTaskDescription(task.stage)}
              </p>
            </div>
          )
        })}
      </div>
    </section>
  )
}

function ResultPanel({
  mode,
  result,
  feedback,
  retryingFeedback,
  onRetryFeedback,
}) {
  const lessonResult = result.lesson_result
  const isGrammar = mode === "grammar"
  const scoreSource =
    mode === "placement" || mode === "stage-exam"
      ? result
      : isGrammar
        ? null
        : feedback
  const taskResults = lessonResult?.tasks || []
  const feedbackUnavailable =
    (mode === "lesson" || mode === "free") && !feedback
  // Bosqichli dars baholashi tafsilotlari
  const details =
    feedback?.details?.understanding_score !== undefined
      ? feedback.details
      : null

  return (
    <section className="rounded-[32px] border border-white bg-white/95 p-6 shadow-2xl shadow-slate-200/60 md:p-9">
      <div className="flex flex-col justify-between gap-5 md:flex-row md:items-center">
        <div>
          <p className="font-bold text-emerald-600">
            Mashg‘ulot yakunlandi
          </p>
          <h2 className="mt-2 text-3xl font-bold text-[#182033]">
            {mode === "placement"
              ? `${result.assigned_stage_name || "Daraja"} bosqichi`
              : mode === "stage-exam"
                ? result.passed
                  ? "Imtihondan o‘tdingiz"
                  : "Yana mashq kerak"
                : isGrammar
                  ? "Zo‘r mashq bo‘ldi!"
                  : lessonResult?.lesson_complete === false
                    ? "Dars to‘liq yakunlanmadi"
                    : lessonResult?.progress?.status ===
                        "mastered"
                      ? "Dars o‘zlashtirildi"
                      : "Natijangiz tayyor"}
          </h2>
          <p className="mt-2 max-w-2xl leading-7 text-[#667085]">
            {isGrammar
              ? "Gapirib mashq qildingiz — eng muhimi shu. Yana " +
                "mashq qilsangiz, bu grammatika og‘zaki nutqingizda " +
                "mustahkamlanadi."
              : scoreSource?.feedback ||
                feedback?.feedback ||
                "Natijalar quyida ko‘rsatilgan."}
          </p>
        </div>

        <Link
          to="/dashboard"
          className="inline-flex items-center justify-center gap-2 rounded-2xl bg-gradient-to-r from-indigo-600 to-violet-600 px-6 py-3.5 font-bold text-white shadow-lg shadow-indigo-200 transition hover:-translate-y-0.5"
        >
          Dashboardga qaytish
        </Link>
      </div>

      {lessonResult?.lesson_complete === false && (
        <div className="mt-6 rounded-2xl border border-amber-200 bg-amber-50 p-4 text-sm leading-6 text-amber-800">
          Majburiy bosqichlar tugamagani uchun dars
          o‘zlashtirilgan deb hisoblanmadi. Javoblaringiz
          saqlandi — darsni qayta boshlab davom ettiring.
        </div>
      )}

      {details && (
        <div className="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          <ScoreCard label="Umumiy natija" value={details.overall_score} />
          <ScoreCard label="Tushunish" value={details.understanding_score} />
          <ScoreCard label="Qo‘llash" value={details.application_score} />
          <ScoreCard label="Ravonlik" value={feedback.fluency_score} />
          <ScoreCard label="Grammatika" value={feedback.grammar_score} />
          <ScoreCard
            label="Talaffuz"
            value={
              details.pronunciation_assessed
                ? feedback.pronunciation_score
                : null
            }
          />
        </div>
      )}

      {scoreSource && !details && (
        <div className="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          <ScoreCard
            label="Grammatika"
            value={scoreSource.grammar_score}
          />
          <ScoreCard
            label="Ravonlik"
            value={scoreSource.fluency_score}
          />
          <ScoreCard
            label="Lug‘at"
            value={scoreSource.vocabulary_score}
          />
          <ScoreCard
            label="Talaffuz"
            value={scoreSource.pronunciation_score}
          />
        </div>
      )}

      {taskResults.length > 0 && (
        <div className="mt-8">
          <h3 className="text-xl font-bold text-[#182033]">
            Dars bosqichlari
          </h3>
          <div className="mt-4 grid gap-3 md:grid-cols-2">
            {taskResults.map((task, index) => (
              <div
                key={task.task__number || index}
                className={`rounded-2xl border p-5 ${
                  task.status === "completed"
                    ? "border-emerald-200 bg-emerald-50"
                    : task.status === "skipped"
                      ? "border-slate-200 bg-slate-50"
                      : "border-amber-200 bg-amber-50"
                }`}
              >
                <div className="flex items-center justify-between gap-3">
                  <p className="font-bold text-[#182033]">
                    {getLocalizedTaskTitle(
                      task.task__task_type,
                      task.task__title,
                      index
                    )}
                  </p>
                  <span className="font-bold">
                    {task.status === "completed"
                      ? `${task.score}%`
                      : task.status === "skipped"
                        ? "O‘tkazib yuborildi"
                        : "Bajarilmadi"}
                  </span>
                </div>
                <p className="mt-2 text-sm leading-6 text-[#667085]">
                  {task.feedback}
                </p>
              </div>
            ))}
          </div>
        </div>
      )}

      {details && (
        <div className="mt-8 grid gap-4 md:grid-cols-2">
          <ResultList title="Kuchli tomonlar" items={details.strengths} />
          <ResultList
            title="Qayta o‘rganish kerak"
            items={details.review_rules}
          />
          <ResultList
            title="Xatolar va tushuntirish"
            items={(details.mistakes || []).map(
              (item) =>
                `${item.mistake} → ${item.correction}. ${item.explanation}`
            )}
          />
          <ResultText
            title="Keyingi dars uchun tavsiya"
            text={details.next_lesson_tips}
          />
        </div>
      )}

      {feedback?.mistakes && !details && (
        <div className="mt-8 grid gap-4 md:grid-cols-2">
          <ResultText
            title="Xatolar"
            text={
              Array.isArray(feedback.mistakes)
                ? feedback.mistakes.join("; ")
                : feedback.mistakes
            }
          />
          <ResultText
            title="Tavsiya"
            text={feedback.suggestions}
          />
        </div>
      )}

      {feedbackUnavailable && (
        <div className="mt-8 rounded-2xl border border-amber-200 bg-amber-50 p-5">
          <p className="font-bold text-amber-800">
            AI baholash hali yaratilmagan
          </p>
          <p className="mt-2 text-sm leading-6 text-amber-700">
            Yetarli suhbat bo‘lgan bo‘lsa, baholashni qayta
            ishga tushiring.
          </p>
          <button
            type="button"
            onClick={onRetryFeedback}
            disabled={retryingFeedback}
            className="mt-4 inline-flex items-center gap-2 rounded-xl bg-amber-700 px-4 py-2.5 font-bold text-white disabled:opacity-50"
          >
            {retryingFeedback ? (
              <LoaderCircle
                size={18}
                className="animate-spin"
              />
            ) : (
              <RotateCcw size={18} />
            )}
            Baholashni qayta urinish
          </button>
        </div>
      )}
    </section>
  )
}

function ScoreCard({ label, value }) {
  return (
    <div className="rounded-2xl border border-slate-100 bg-slate-50 p-5">
      <p className="text-sm font-semibold text-[#667085]">
        {label}
      </p>
      <p className="mt-2 text-3xl font-bold text-[#182033]">
        {value === null || value === undefined
          ? "—"
          : `${value}%`}
      </p>
    </div>
  )
}

function ResultList({ title, items }) {
  return (
    <div className="rounded-2xl border border-slate-100 bg-slate-50 p-5">
      <p className="font-bold text-[#182033]">{title}</p>
      {items?.length ? (
        <ul className="mt-2 list-disc space-y-1 pl-5 leading-7 text-[#667085]">
          {items.map((item) => (
            <li key={item}>{item}</li>
          ))}
        </ul>
      ) : (
        <p className="mt-2 text-[#667085]">—</p>
      )}
    </div>
  )
}

function ResultText({ title, text }) {
  return (
    <div className="rounded-2xl border border-slate-100 bg-slate-50 p-5">
      <p className="font-bold text-[#182033]">{title}</p>
      <p className="mt-2 leading-7 text-[#667085]">
        {text || "—"}
      </p>
    </div>
  )
}

function ConversationHistory({ messages }) {
  return (
    <section className="mt-6 rounded-[28px] border border-white bg-white/90 p-6 shadow-lg shadow-slate-200/40">
      <h3 className="text-xl font-bold text-[#182033]">
        Suhbat tarixi
      </h3>

      {messages.length === 0 ? (
        <p className="mt-5 text-[#667085]">
          Suhbat boshlanganda barcha gaplar shu yerda
          ko‘rinadi.
        </p>
      ) : (
        <div className="mt-5 flex max-h-[500px] flex-col gap-4 overflow-y-auto">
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
                className={`max-w-[85%] rounded-2xl px-5 py-3 md:max-w-[75%] ${
                  message.sender === "user"
                    ? "bg-gradient-to-br from-indigo-600 to-violet-600 text-white shadow-md shadow-indigo-100"
                    : "border border-slate-100 bg-slate-50 text-slate-700"
                }`}
              >
                <p className="mb-1 text-xs font-bold opacity-70">
                  {message.sender === "user"
                    ? "Siz"
                    : "SpeakAI"}
                </p>
                <p className="leading-7">
                  {message.text}
                </p>
              </div>
            </div>
          ))}
        </div>
      )}
    </section>
  )
}

function TranscriptCard({
  icon: Icon,
  title,
  text,
  speaking = false,
}) {
  return (
    <article className="rounded-[26px] border border-white bg-white/90 p-6 shadow-lg shadow-slate-200/40">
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

function getLocalizedTaskTitle(
  taskType,
  fallbackTitle,
  index
) {
  const titles = {
    explanation: "Qoidani tushunish",
    guided_practice: "Yo‘naltirilgan mashq",
    correction: "Xatolar ustida ishlash",
    roleplay: "Haqiqiy vaziyatda inglizcha gapirish",
    free_speaking: "Erkin gapirish",
    final_check: "Yakuniy tekshiruv",
  }

  return (
    titles[taskType] ||
    fallbackTitle ||
    `${index + 1}-topshiriq`
  )
}

function getTaskDescription(taskType) {
  const descriptions = {
    explanation: "Ustoz asosiy qoidani misollar bilan tushuntiradi",
    guided_practice: "Ustoz yordamida 1–2 ta mashq",
    correction: "Faqat haqiqiy xatolar tushuntiriladi",
    roleplay: "Kichik hayotiy vaziyatda tabiiy javob berish",
    free_speaking: "Mavzu bo‘yicha mustaqil fikr bildirish",
    final_check: "Yordamsiz yangi savollarga javob berish",
  }

  return descriptions[taskType] || "Speaking ko‘nikmasi"
}

function buildAssessmentInstruction(type, questions) {
  const title =
    type === "placement"
      ? "English placement assessment"
      : "English stage exam"
  const questionList = questions
    .map(
      (question, index) =>
        `${index + 1}. ${question.question_text} ` +
        `(minimum ${question.minimum_sentences} sentences)`
    )
    .join("\n")

  return `
You are SpeakAI conducting an ${title} for an Uzbek learner.

QUESTIONS:
${questionList}

RULES:
- This is an assessment, not a teaching lesson.
- Ask only the exact question supplied by the application.
- Ask one question at a time and keep your response short.
- Do not answer the question for the student.
- Do not correct the answer during the assessment.
- If the student says "tushunmadim", "bilmayman", or asks
  for clarification in Uzbek, briefly explain the question
  in simple Uzbek without giving a full answer, then invite
  the student to answer in English.
- Never interpret Uzbek speech as Korean, Chinese, Japanese
  or Russian. Transcribe with Latin letters.
- After a normal answer, acknowledge it briefly and wait.
  The application will supply the next question.
`
}

function buildFreePracticeInstruction() {
  return `
You are SpeakAI, a patient English speaking teacher for an
Uzbek learner.

Teach instead of merely chatting. Ask one thing at a time.
Adapt English to the student's level. Let the student speak
more than you. Correct only important mistakes and ask the
student to repeat the corrected sentence.

If the student speaks Uzbek, says "bilmayman" or
"tushunmadim", immediately explain in simple Uzbek, give one
short English example, then gently return to English.

Never interpret Uzbek speech as Korean, Chinese, Japanese,
Russian or another language. Use Latin letters. Keep every
teacher response short and conversational.
`
}

function buildQuestionPrompt(question, number, total) {
  return (
    `Ask question ${number} of ${total} now. ` +
    `Use this exact English question: "${question.question_text}". ` +
    `The student should answer in at least ` +
    `${question.minimum_sentences} sentences. ` +
    "Do not answer it yourself."
  )
}

function isHelpRequest(text) {
  return /(^|\s)(bilmayman|tushunmadim|tushunmayapman|yordam|qanday javob|nima degani)(\s|$)/i.test(
    text
  )
}

function containsUnsupportedScript(text) {
  return /[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]/u.test(
    text
  )
}

function getErrorMessage(error) {
  return (
    error.response?.data?.detail ||
    error.response?.data?.error ||
    error.message ||
    "Xatolik yuz berdi. Qayta urinib ko‘ring."
  )
}

function formatDuration(totalSeconds) {
  const minutes = Math.floor(totalSeconds / 60)
  const seconds = totalSeconds % 60
  return `${String(minutes).padStart(2, "0")}:${String(
    seconds
  ).padStart(2, "0")}`
}

function getRms(samples) {
  let sum = 0

  for (let index = 0; index < samples.length; index += 1) {
    sum += samples[index] * samples[index]
  }

  return Math.sqrt(sum / Math.max(1, samples.length))
}

function float32ToInt16(floatData) {
  const output = new Int16Array(floatData.length)

  for (let index = 0; index < floatData.length; index += 1) {
    const sample = Math.max(
      -1,
      Math.min(1, floatData[index])
    )
    output[index] =
      sample < 0
        ? sample * 0x8000
        : sample * 0x7fff
  }

  return output
}

function resampleAudio(input, sourceRate, targetRate) {
  if (sourceRate === targetRate) {
    return new Float32Array(input)
  }

  const outputLength = Math.max(
    1,
    Math.round(
      input.length * (targetRate / sourceRate)
    )
  )
  const output = new Float32Array(outputLength)
  const ratio = sourceRate / targetRate

  for (
    let outputIndex = 0;
    outputIndex < outputLength;
    outputIndex += 1
  ) {
    const sourcePosition = outputIndex * ratio
    const leftIndex = Math.floor(sourcePosition)
    const rightIndex = Math.min(
      leftIndex + 1,
      input.length - 1
    )
    const fraction = sourcePosition - leftIndex
    output[outputIndex] =
      input[leftIndex] * (1 - fraction) +
      input[rightIndex] * fraction
  }

  return output
}

function buildWavBlob(chunks, sampleRate) {
  const totalSamples = chunks.reduce(
    (sum, chunk) => sum + chunk.length,
    0
  )
  const buffer = new ArrayBuffer(44 + totalSamples * 2)
  const view = new DataView(buffer)

  writeAscii(view, 0, "RIFF")
  view.setUint32(4, 36 + totalSamples * 2, true)
  writeAscii(view, 8, "WAVE")
  writeAscii(view, 12, "fmt ")
  view.setUint32(16, 16, true)
  view.setUint16(20, 1, true)
  view.setUint16(22, 1, true)
  view.setUint32(24, sampleRate, true)
  view.setUint32(28, sampleRate * 2, true)
  view.setUint16(32, 2, true)
  view.setUint16(34, 16, true)
  writeAscii(view, 36, "data")
  view.setUint32(40, totalSamples * 2, true)

  let offset = 44

  for (const chunk of chunks) {
    for (let index = 0; index < chunk.length; index += 1) {
      view.setInt16(offset, chunk[index], true)
      offset += 2
    }
  }

  return new Blob([buffer], {
    type: "audio/wav",
  })
}

function writeAscii(view, offset, value) {
  for (let index = 0; index < value.length; index += 1) {
    view.setUint8(
      offset + index,
      value.charCodeAt(index)
    )
  }
}

export default Speaking