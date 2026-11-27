import { useEffect, useState } from "react"
import { Link } from "react-router-dom"
import {
  CheckCircle2,
  ChevronDown,
  ChevronRight,
  LoaderCircle,
  SpellCheck,
} from "lucide-react"

import AppSidebar from "../components/AppSidebar"
import api from "../services/api"

function Grammar() {
  const [data, setData] = useState(null)
  const [error, setError] = useState("")
  const [openId, setOpenId] = useState(null)

  useEffect(() => {
    api
      .get("/grammar/api/curriculum/")
      .then((response) => setData(response.data))
      .catch(() => setError("Grammatikani yuklab bo‘lmadi."))
  }, [])

  const target = data?.target_correct || 5

  function toggle(id) {
    setOpenId((current) => (current === id ? null : id))
  }

  return (
    <div className="min-h-screen bg-[#f6f8fc] pb-24 text-[#172033] lg:pb-0">
      <AppSidebar active="grammar" />

      <div className="lg:pl-64">
        <header className="sticky top-0 z-30 border-b border-[#e8ecf3] bg-white/95 backdrop-blur">
          <div className="mx-auto flex min-h-20 max-w-6xl items-center gap-3 px-5 md:px-8">
            <span className="flex h-10 w-10 items-center justify-center rounded-xl bg-[#1769ff] text-white">
              <SpellCheck size={20} />
            </span>
            <div>
              <h1 className="text-xl font-bold">Grammatika</h1>
              <p className="hidden text-sm text-[#7b8498] sm:block">
                Darajani tanlang, mavzular ichida ochiladi
              </p>
            </div>
          </div>
        </header>

        <main className="mx-auto max-w-6xl px-4 py-7 md:px-8">
          {error && (
            <div className="rounded-xl border border-red-200 bg-red-50 p-4 text-red-700">
              {error}
            </div>
          )}

          {!data && !error && (
            <div className="flex min-h-72 items-center justify-center">
              <LoaderCircle
                size={34}
                className="animate-spin text-[#1769ff]"
              />
            </div>
          )}

          {data && (
            <div className="space-y-4">
              <p className="max-w-2xl leading-7 text-[#667085]">
                Darajani bosib oching, mavzuni tanlang va kamida{" "}
                {target} ta gap tuzing. Barcha darajalar ochiq —
                xohlagan tartibda mashq qiling.
              </p>

              <div className="space-y-3">
                {data.levels.map((level) => (
                  <LevelSection
                    key={level.id}
                    level={level}
                    target={target}
                    open={openId === level.id}
                    onToggle={() => toggle(level.id)}
                  />
                ))}
              </div>
            </div>
          )}
        </main>
      </div>
    </div>
  )
}

function LevelSection({ level, target, open, onToggle }) {
  const sections = level.sections || []
  const allTopics = sections.flatMap((section) => section.topics)
  const total = level.topic_count ?? allTopics.length
  const done = allTopics.filter(
    (topic) => topic.correct_count >= target
  ).length

  return (
    <section className="overflow-hidden rounded-[18px] border border-[#e5eaf2] bg-white shadow-[0_6px_22px_rgba(31,54,91,0.04)]">
      <button
        type="button"
        onClick={onToggle}
        aria-expanded={open}
        className="flex w-full items-center gap-4 px-5 py-4 text-left transition hover:bg-[#f7f9fd] sm:px-6"
      >
        <span
          className={`flex h-11 w-11 shrink-0 items-center justify-center rounded-xl text-sm font-bold transition ${
            open
              ? "bg-[#1769ff] text-white"
              : "bg-[#eef3ff] text-[#1769ff]"
          }`}
        >
          {level.number}
        </span>

        <span className="min-w-0 flex-1">
          <span className="flex flex-wrap items-baseline gap-x-2.5">
            <span className="text-lg font-bold">{level.name}</span>
            <span className="text-sm text-[#98a2b3]">
              {total} ta mavzu
            </span>
          </span>
          <span className="mt-0.5 block truncate text-sm text-[#667085]">
            {level.description}
          </span>
        </span>

        <span className="hidden shrink-0 items-center gap-1.5 text-sm font-semibold text-[#667085] sm:flex">
          {done > 0 && (
            <CheckCircle2 size={16} className="text-emerald-600" />
          )}
          {done}/{total}
        </span>

        <ChevronDown
          size={20}
          className={`shrink-0 text-[#98a2b3] transition-transform ${
            open ? "rotate-180" : ""
          }`}
        />
      </button>

      {open && (
        <div className="space-y-6 border-t border-[#eef1f6] px-5 pb-6 pt-5 sm:px-6">
          {sections.map((section) => (
            <div key={section.number}>
              <p className="mb-3 flex items-center gap-2 text-sm font-bold text-[#475467]">
                <span className="flex h-6 w-6 items-center justify-center rounded-md bg-[#eef3ff] text-xs text-[#1769ff]">
                  {section.number}
                </span>
                {section.title}
              </p>
              <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
                {section.topics.map((topic) => (
                  <TopicCard
                    key={topic.id}
                    topic={topic}
                    target={target}
                  />
                ))}
              </div>
            </div>
          ))}
        </div>
      )}
    </section>
  )
}

function TopicCard({ topic, target }) {
  const done = topic.correct_count >= target
  const percent = Math.min((topic.correct_count / target) * 100, 100)

  return (
    <Link
      to={`/grammar/${topic.id}`}
      className="group flex flex-col rounded-[16px] border border-[#e5eaf2] bg-[#fbfcfe] p-5 transition hover:-translate-y-0.5 hover:border-[#cbdcff] hover:bg-white"
    >
      <div className="flex items-start justify-between gap-2">
        <p className="font-bold leading-6">{topic.title}</p>
        {done ? (
          <CheckCircle2
            size={19}
            className="shrink-0 text-emerald-600"
          />
        ) : (
          <ChevronRight
            size={18}
            className="shrink-0 text-[#98a2b3] group-hover:text-[#1769ff]"
          />
        )}
      </div>

      {topic.summary && (
        <p className="mt-1.5 text-sm leading-6 text-[#667085]">
          {topic.summary}
        </p>
      )}

      {topic.pattern && (
        <p className="mt-3 rounded-lg bg-[#f3f6ff] px-3 py-2 text-sm font-semibold text-[#3457d5]">
          {topic.pattern}
        </p>
      )}

      <div className="mt-4 flex items-center gap-3">
        <div className="h-2 flex-1 overflow-hidden rounded-full bg-[#eef1f6]">
          <div
            className={`h-full rounded-full ${
              done ? "bg-emerald-500" : "bg-[#1769ff]"
            }`}
            style={{ width: `${percent}%` }}
          />
        </div>
        <span className="text-xs font-semibold text-[#98a2b3]">
          {topic.correct_count}/{target}
        </span>
      </div>
    </Link>
  )
}

export default Grammar
