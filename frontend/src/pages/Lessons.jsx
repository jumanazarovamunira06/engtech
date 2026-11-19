import { useEffect, useMemo, useState } from "react"
import { Link } from "react-router-dom"
import {
  BookOpen,
  CheckCircle2,
  ChevronRight,
  LockKeyhole,
  LoaderCircle,
  Mic,
  PlayCircle,
  Star,
} from "lucide-react"

import AppSidebar from "../components/AppSidebar"
import api from "../services/api"

function Lessons() {
  const [curriculum, setCurriculum] = useState(null)
  const [exam, setExam] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState("")
  const [needsPlacement, setNeedsPlacement] = useState(false)

  useEffect(() => {
    let active = true

    async function loadLessons() {
      const [curriculumResult, examResult] =
        await Promise.allSettled([
          api.get("/levels/api/curriculum/"),
          api.get("/levels/api/stage-exam/status/"),
        ])

      if (!active) return

      if (curriculumResult.status === "fulfilled") {
        setCurriculum(curriculumResult.value.data)
      } else if (
        curriculumResult.reason.response?.status === 409
      ) {
        // Daraja hali aniqlanmagan — xato emas, ko'rsatma
        setNeedsPlacement(true)
      } else {
        setError(
          curriculumResult.reason.response?.data?.detail ||
            "Darslarni yuklab bo‘lmadi."
        )
      }

      if (examResult.status === "fulfilled") {
        setExam(examResult.value.data)
      }

      setLoading(false)
    }

    loadLessons()
    return () => {
      active = false
    }
  }, [])

  const lessons = curriculum?.stage?.lessons || []
  const progress = curriculum?.progress || []
  const progressByLesson = useMemo(
    () =>
      new Map(
        progress.map((item) => [
          Number(item.lesson),
          item,
        ])
      ),
    [progress]
  )

  const mastered = progress.filter(
    (item) => item.status === "mastered"
  ).length

  return (
    <div className="min-h-screen bg-[#f6f8fc] pb-24 text-[#172033] lg:pb-0">
      <AppSidebar active="lessons" />

      <div className="lg:pl-64">
        <PageHeader
          title="Darslar"
          subtitle="Bosqichma-bosqich speaking o‘quv yo‘lingiz"
        />

        <main className="mx-auto max-w-7xl px-5 py-7 md:px-8">
          {error && (
            <div className="rounded-xl border border-red-200 bg-red-50 p-4 text-red-700">
              {error}
            </div>
          )}

          {needsPlacement && (
            <div className="rounded-[24px] border border-[#dfe8fa] bg-white p-6 text-center shadow-[0_8px_30px_rgba(31,54,91,0.05)] md:p-10">
              <span className="mx-auto flex h-14 w-14 items-center justify-center rounded-2xl bg-[#edf4ff] text-[#1769ff]">
                <Mic size={26} />
              </span>
              <h2 className="mt-4 text-xl font-bold">
                Avval darajangizni aniqlaymiz
              </h2>
              <p className="mx-auto mt-2 max-w-md leading-7 text-[#707b91]">
                Qisqa ovozli test darajangizni aniqlaydi va sizga
                mos darslarni ochadi.
              </p>
              <Link
                to="/speaking?mode=placement"
                className="mt-6 inline-flex items-center gap-2 rounded-xl bg-[#1769ff] px-6 py-3 font-bold text-white hover:bg-[#0758e8]"
              >
                <PlayCircle size={19} />
                Testni boshlash
              </Link>
            </div>
          )}

          {loading ? (
            <div className="flex min-h-72 items-center justify-center">
              <LoaderCircle
                size={34}
                className="animate-spin text-[#1769ff]"
              />
            </div>
          ) : curriculum ? (
            <>
              <section className="rounded-[24px] border border-[#e5eaf2] bg-white p-6 shadow-[0_8px_30px_rgba(31,54,91,0.05)] md:p-8">
                <div className="flex flex-col justify-between gap-5 md:flex-row md:items-center">
                  <div>
                    <span className="rounded-full bg-[#edf4ff] px-3 py-1.5 text-sm font-bold text-[#1769ff]">
                      {curriculum.stage.name}
                    </span>
                    <h1 className="mt-4 text-3xl font-bold">
                      O‘quv dasturi
                    </h1>
                    <p className="mt-2 max-w-2xl leading-7 text-[#707b91]">
                      Har bir darsni o‘zlashtirgach keyingi
                      dars avtomatik ochiladi.
                    </p>
                  </div>

                  <div className="w-full max-w-xs">
                    <div className="flex justify-between text-sm font-bold text-[#667085]">
                      <span>Jarayon</span>
                      <span>
                        {mastered}/{lessons.length}
                      </span>
                    </div>
                    <div className="mt-2 h-2.5 overflow-hidden rounded-full bg-[#e7edf7]">
                      <div
                        className="h-full rounded-full bg-[#1769ff]"
                        style={{
                          width: `${
                            lessons.length
                              ? (mastered / lessons.length) *
                                100
                              : 0
                          }%`,
                        }}
                      />
                    </div>
                  </div>
                </div>
              </section>

              <section className="mt-6 grid gap-4 md:grid-cols-2 xl:grid-cols-3">
                {lessons.map((lesson) => (
                  <LessonCard
                    key={lesson.id}
                    lesson={lesson}
                    progress={progressByLesson.get(
                      Number(lesson.id)
                    )}
                  />
                ))}
              </section>

              {exam?.exam_available && (
                <section className="mt-6 flex flex-col justify-between gap-5 rounded-[24px] border border-[#dce7fb] bg-[#f1f6ff] p-6 md:flex-row md:items-center">
                  <div>
                    <p className="font-bold text-[#1769ff]">
                      Bosqich yakuni
                    </p>
                    <h2 className="mt-1 text-2xl font-bold">
                      Imtihon siz uchun ochildi
                    </h2>
                  </div>
                  <Link
                    to="/speaking?mode=stage-exam"
                    className="inline-flex items-center justify-center gap-2 rounded-xl bg-[#1769ff] px-5 py-3 font-bold text-white"
                  >
                    <Star size={18} />
                    Imtihonni boshlash
                  </Link>
                </section>
              )}
            </>
          ) : null}
        </main>
      </div>
    </div>
  )
}

function PageHeader({ title, subtitle }) {
  return (
    <header className="sticky top-0 z-30 border-b border-[#e8ecf3] bg-white/95 backdrop-blur">
      <div className="mx-auto flex min-h-20 max-w-7xl items-center gap-3 px-5 md:px-8">
        <span className="flex h-10 w-10 items-center justify-center rounded-xl bg-[#1769ff] text-white lg:hidden">
          <Mic size={19} />
        </span>
        <div>
          <h1 className="text-xl font-bold">{title}</h1>
          <p className="hidden text-sm text-[#7b8498] sm:block">
            {subtitle}
          </p>
        </div>
      </div>
    </header>
  )
}

function LessonCard({ lesson, progress }) {
  const status = progress?.status || "locked"
  const locked = status === "locked"
  const mastered = status === "mastered"

  const content = (
    <article
      className={`h-full rounded-[22px] border p-5 transition ${
        locked
          ? "border-[#e8ecf2] bg-[#f1f3f7]"
          : mastered
            ? "border-emerald-200 bg-emerald-50/50 hover:-translate-y-0.5"
            : "border-[#dfe6f2] bg-white shadow-[0_6px_22px_rgba(31,54,91,0.05)] hover:-translate-y-0.5 hover:border-[#9fc0ff]"
      }`}
    >
      <div className="flex items-start justify-between gap-3">
        <span
          className={`flex h-11 w-11 items-center justify-center rounded-xl ${
            locked
              ? "bg-[#e4e7ed] text-[#929bad]"
              : mastered
                ? "bg-emerald-100 text-emerald-700"
                : "bg-[#edf4ff] text-[#1769ff]"
          }`}
        >
          {locked ? (
            <LockKeyhole size={19} />
          ) : mastered ? (
            <CheckCircle2 size={20} />
          ) : (
            <BookOpen size={20} />
          )}
        </span>
        <span className="rounded-full bg-white px-2.5 py-1 text-xs font-bold text-[#778196]">
          {lesson.number}-dars
        </span>
      </div>

      <h2 className="mt-4 text-lg font-bold">
        {lesson.title}
      </h2>
      <p className="mt-2 line-clamp-3 text-sm leading-6 text-[#707b91]">
        {lesson.description || lesson.objective}
      </p>

      <div className="mt-5 flex items-center justify-between">
        <span
          className={`text-sm font-bold ${
            locked
              ? "text-[#98a2b3]"
              : mastered
                ? "text-emerald-700"
                : "text-[#1769ff]"
          }`}
        >
          {locked
            ? "Yopiq"
            : mastered
              ? `${progress.best_score || 0}% · Takrorlash`
              : status === "in_progress"
                ? "Davom ettirish"
                : "Boshlash"}
        </span>
        {!locked &&
          (status === "in_progress" ? (
            <PlayCircle size={18} />
          ) : (
            <ChevronRight size={18} />
          ))}
      </div>
    </article>
  )

  return locked ? (
    content
  ) : (
    <Link to={`/speaking?lesson=${lesson.id}`}>
      {content}
    </Link>
  )
}

export default Lessons
