import React from 'react'
import Link from 'next/link'

export default function HomePage() {
  return (
    <main className="min-h-screen gradient-mesh flex flex-col">
      {/* Nav */}
      <nav className="flex items-center justify-between px-8 py-5 max-w-7xl mx-auto w-full">
        <div className="flex items-center gap-2">
          <span className="text-2xl">🩺</span>
          <span className="font-bold text-lg" style={{ color: 'var(--teal-800)' }}>Veltrix Health</span>
        </div>
        <div className="flex items-center gap-3">
          <Link href="/login" className="btn-secondary text-sm">Sign in</Link>
          <Link href="/signup" className="btn-primary text-sm">Get started</Link>
        </div>
      </nav>

      {/* Hero */}
      <section className="flex-1 flex flex-col items-center justify-center text-center px-6 py-24">
        <div className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full text-xs font-semibold mb-8 border"
          style={{ background: 'var(--teal-50)', borderColor: 'var(--border-hi)', color: 'var(--teal-700)' }}>
          <span className="w-1.5 h-1.5 rounded-full bg-green-400 animate-pulse inline-block" />
          AI-powered · HIPAA-ready · Real-time voice
        </div>

        <h1 className="text-5xl sm:text-6xl font-bold leading-tight mb-6 max-w-3xl">
          <span className="text-gradient-hero">AI Voice Agents</span>
          <br />
          <span style={{ color: 'var(--text-1)' }}>for Modern Healthcare</span>
        </h1>

        <p className="text-lg max-w-xl mb-10 leading-relaxed" style={{ color: 'var(--text-2)' }}>
          Automate patient intake, appointment scheduling, triage calls, and follow-ups —
          24/7, without increasing staff.
        </p>

        <div className="flex items-center gap-4 flex-wrap justify-center">
          <Link href="/signup" className="btn-primary px-6 py-2.5 text-sm">
            Start free trial
          </Link>
          <Link href="/dashboard" className="btn-secondary px-6 py-2.5 text-sm">
            View dashboard →
          </Link>
        </div>

        {/* Feature grid */}
        <div className="mt-24 grid grid-cols-1 sm:grid-cols-3 gap-5 max-w-3xl w-full">
          {[
            { icon: '🎙️', title: 'Real-time Voice', desc: 'OpenAI Realtime API powers natural, low-latency patient conversations.' },
            { icon: '📅', title: 'Smart Scheduling', desc: 'Agents book, reschedule, and confirm appointments automatically.' },
            { icon: '🏥', title: 'Multi-practice', desc: 'Manage unlimited clinics, each with their own AI agent and website.' },
          ].map((f) => (
            <div key={f.title} className="card-surface p-6 text-left">
              <div className="text-2xl mb-3">{f.icon}</div>
              <div className="font-semibold text-sm mb-1.5" style={{ color: 'var(--text-1)' }}>{f.title}</div>
              <div className="text-xs leading-relaxed" style={{ color: 'var(--text-3)' }}>{f.desc}</div>
            </div>
          ))}
        </div>
      </section>

      <footer className="text-center py-6 text-xs" style={{ color: 'var(--text-4)' }}>
        © {new Date().getFullYear()} Veltrix Health — Healthcare AI Platform
      </footer>
    </main>
  )
}
