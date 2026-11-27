import BootstrapDemo from "./BootstrapDemo"
import {
  BrowserRouter,
  Navigate,
  Route,
  Routes,
} from "react-router-dom"
import Home from "./pages/Home"
import AuthPage from "./pages/AuthPage"
import ContactPage from "./pages/ContactPage"
import Dashboard from "./pages/Dashboard"
import Speaking from "./pages/Speaking"
import Analytics from "./pages/Analytics"
import Profile from "./pages/Profile"
import History from "./pages/History"
import Lessons from "./pages/Lessons"
import Chat from "./pages/Chat"
import Grammar from "./pages/Grammar"
import GrammarTopic from "./pages/GrammarTopic"
import ProtectedRoute from "./components/ProtectedRoute"

function App() {
  return (
    <BrowserRouter>
      <style>{`
        .app-root {
          min-width: 0;
          overflow-x: clip;
        }

        .app-root main,
        .app-root main * {
          min-width: 0;
        }

        .app-root p,
        .app-root a,
        .app-root span {
          overflow-wrap: anywhere;
        }
      `}</style>

      <div className="app-root">
        <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/bootstrap-demo" element={<BootstrapDemo />} />
        <Route path="/auth/:type" element={<AuthPage />} />
        <Route path="/contact" element={<ContactPage />} />

        <Route
          path="/dashboard"
          element={
            <ProtectedRoute>
              <Dashboard />
            </ProtectedRoute>
          }
        />
        

        <Route
          path="/speaking"
          element={
            <ProtectedRoute>
              <Speaking />
            </ProtectedRoute>
          }
        />

        <Route
          path="/lessons"
          element={
            <ProtectedRoute>
              <Lessons />
            </ProtectedRoute>
          }
        />

        <Route
          path="/chat"
          element={
            <ProtectedRoute>
              <Chat />
            </ProtectedRoute>
          }
        />

        <Route
          path="/grammar"
          element={
            <ProtectedRoute>
              <Grammar />
            </ProtectedRoute>
          }
        />

        <Route
          path="/grammar/:id"
          element={
            <ProtectedRoute>
              <GrammarTopic />
            </ProtectedRoute>
          }
        />

        <Route
          path="/analytics"
          element={
            <ProtectedRoute>
              <Analytics />
            </ProtectedRoute>
          }
        />

        <Route
          path="/profile"
          element={
            <ProtectedRoute>
              <Profile />
            </ProtectedRoute>
          }
        />
        <Route
          path="/history"
          element={
            <ProtectedRoute>
              <History />
            </ProtectedRoute>
          }
        />
        <Route
          path="*"
          element={<Navigate to="/dashboard" replace />}
        />
        </Routes>
      </div>
    </BrowserRouter>
  )
}

export default App