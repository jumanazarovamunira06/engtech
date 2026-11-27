import { useEffect, useState } from "react"
import { Link } from "react-router-dom"
import {
  CheckCircle2,
  ChevronRight,
  LoaderCircle,
  SpellCheck,
} from "lucide-react"

import AppSidebar from "../components/AppSidebar"
import api from "../services/api"

function Grammar() {
  const [data, setData] = useState(null)
  const [error, setError] = useState("")

  useEffect(() => {
    api
      .get("/grammar/api/curriculum/")
      .then((response) => setData(response.data))
      .catch(() => setError("Grammatikani yuklab bo‘lmadi."))
  }, [])

  const target = data?.target_correct || 5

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
                Har bir mavzuni gap tuzib mashq qiling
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
                Mavzuni tanlang, qoidani hayotiy misollar bilan
                o‘rganing va kamida {target} ta gap tuzing. Barcha
                mavzular ochiq — xohlagan tartibda mashq qiling.
              </p>

              {data.levels.map((level) => (
                <section key={level.id}>
                  <div className="mt-4 flex items-baseline gap-3">
                    <h2 className="text-lg font-bold">{level.name}</h2>
                    <span className="text-sm text-[#98a2b3]">
                      {level.topics.length} ta mavzu
                    </span>
                  </div>
                  <p className="mt-0.5 text-sm text-[#667085]">
                    {level.description}
                  </p>

                  <div className="mt-4 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
                    {level.topics.map((topic) => (
                      <TopicCard
                        key={topic.id}
                        topic={topic}
                        target={target}
                      />
                    ))}
                  </div>
                </section>
              ))}
            </div>
          )}
        </main>
      </div>
    </div>
  )
}

function TopicCard({ topic, target }) {
  const done = topic.correct_count >= target
  const percent = Math.min((topic.correct_count / target) * 100, 100)

  return (
    <Link
      to={`/grammar/${topic.id}`}
      className="group flex flex-col rounded-[18px] border border-[#e5eaf2] bg-white p-5 shadow-[0_6px_22px_rgba(31,54,91,0.04)] transition hover:-translate-y-0.5 hover:border-[#cbdcff]"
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
