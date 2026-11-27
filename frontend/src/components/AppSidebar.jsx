import { Link } from "react-router-dom"
import {
  BarChart3,
  BookOpen,
  SpellCheck,
  Bot,
  Flame,
  History,
  Home,
  Mic,
  User,
} from "lucide-react"

const navigation = [
  {
    key: "dashboard",
    to: "/dashboard",
    label: "Bosh sahifa",
    icon: Home,
  },
  {
    key: "lessons",
    to: "/lessons",
    label: "Darslar",
    icon: BookOpen,
  },
  {
    key: "grammar",
    to: "/grammar",
    label: "Grammatika",
    icon: SpellCheck,
  },
  {
    key: "speaking",
    to: "/speaking",
    label: "Ovozli mashq",
    icon: Mic,
  },
  {
    key: "chat",
    to: "/chat",
    label: "Chatbot",
    icon: Bot,
  },
  {
    key: "history",
    to: "/history",
    label: "Tarix",
    icon: History,
  },
  {
    key: "analytics",
    to: "/analytics",
    label: "Tahlil",
    icon: BarChart3,
  },
  {
    key: "profile",
    to: "/profile",
    label: "Profil",
    icon: User,
  },
]

const mobileKeys = new Set([
  "dashboard",
  "lessons",
  "grammar",
  "speaking",
  "chat",
])

function AppSidebar({ active }) {
  return (
    <>
      <aside className="fixed inset-y-0 left-0 z-40 hidden w-64 flex-col border-r border-[#e8ecf3] bg-white lg:flex">
        <Link
          to="/dashboard"
          className="flex h-20 items-center gap-3 border-b border-[#eef1f6] px-7"
        >
          <span className="flex h-10 w-10 items-center justify-center rounded-xl bg-[#1769ff] text-white">
            <Mic size={20} />
          </span>
          <span className="text-xl font-extrabold text-[#1769ff]">
            SpeakAI
          </span>
        </Link>

        <nav className="flex-1 space-y-1.5 px-4 py-6">
          {navigation.map(
            ({ key, to, label, icon: Icon }) => (
              <Link
                key={key}
                to={to}
                className={`flex items-center gap-3 rounded-lg px-4 py-3 text-sm font-semibold transition ${
                  active === key
                    ? "bg-[#1769ff] text-white shadow-sm"
                    : "text-[#687389] hover:bg-[#f2f6ff] hover:text-[#1769ff]"
                }`}
              >
                <Icon size={18} />
                {label}
              </Link>
            )
          )}
        </nav>

        <div className="border-t border-[#eef1f6] p-4">
          <div className="rounded-xl bg-[#fff8eb] p-4">
            <p className="flex items-center gap-2 text-sm font-bold text-[#d97806]">
              <Flame size={17} />
              Kichik qadamlar bilan davom eting!
            </p>
            <p className="mt-1 text-xs leading-5 text-[#8a6b3d]">
              Har kuni ozgina mashq — katta natijalar kaliti.
            </p>
          </div>
        </div>
      </aside>

      <nav className="fixed inset-x-0 bottom-0 z-50 grid grid-cols-5 border-t border-[#e2e7ef] bg-white px-1 pb-[max(0.35rem,env(safe-area-inset-bottom))] pt-1.5 shadow-[0_-8px_28px_rgba(31,54,91,0.08)] lg:hidden">
        {navigation
          .filter((item) => mobileKeys.has(item.key))
          .map(({ key, to, label, icon: Icon }) => (
            <Link
              key={key}
              to={to}
              className={`flex min-w-0 flex-col items-center gap-1 rounded-lg px-1 py-1.5 text-[10px] font-bold ${
                active === key
                  ? "text-[#1769ff]"
                  : "text-[#7b8498]"
              }`}
            >
              <Icon size={19} />
              <span className="w-full truncate text-center">
                {label === "Ovozli mashq"
                  ? "Mashq"
                  : label === "Grammatika"
                    ? "Grammar"
                    : label}
              </span>
            </Link>
          ))}
      </nav>
    </>
  )
}

export default AppSidebar
