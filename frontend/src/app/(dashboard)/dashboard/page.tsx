import React from 'react'
import Link from 'next/link'

const STATS = [
  { label: 'Total Appointments', value: '1,284', change: '+12%', icon: '📅' },
  { label: 'Active AI Agents', value: '3', change: 'Running', icon: '🎙️' },
  { label: 'Calls This Week', value: '347', change: '+8%', icon: '📞' },
  { label: 'Patient Satisfaction', value: '4.8/5', change: '+0.2', icon: '⭐' },
]

const RECENT_APPOINTMENTS = [
  { patient: 'Sarah Johnson', time: 'Today 2:30 PM', type: 'General Checkup', status: 'confirmed' },
  { patient: 'Michael Chen', time: 'Today 4:00 PM', type: 'Cardiology', status: 'pending' },
  { patient: 'Emma Williams', time: 'Tomorrow 10:00 AM', type: 'Dental', status: 'confirmed' },
  { patient: 'James Brown', time: 'Tomorrow 1:15 PM', type: 'Orthopedics', status: 'cancelled' },
]

const STATUS_STYLES: Record<string, { bg: string; color: string; label: string }> = {
  confirmed: { bg: '#f0fdf4', color: '#15803d', label: 'Confirmed' },
  pending:   { bg: '#fffbeb', color: '#b45309', label: 'Pending' },
  cancelled: { bg: '#fef2f2', color: '#b91c1c', label: 'Cancelled' },
}

export default function DashboardPage() {
  return (
    <div className="flex flex-col gap-6 animate-fade-in">
      {/* Welcome banner */}
      <div className="card-glow p-5 flex items-center justify-between"
        style={{ background: 'linear-gradient(135deg, var(--teal-800) 0%, var(--teal-600) 100%)' }}>
        <div>
          <p className="text-xs font-semibold mb-0.5" style={{ color: 'rgba(255,255,255,0.6)' }}>Good morning</p>
          <h2 className="text-lg font-bold text-white">Welcome back, Demo Clinic 👋</h2>
          <p className="text-xs mt-1" style={{ color: 'rgba(255,255,255,0.65)' }}>
            Your AI agent handled 23 calls overnight.
          </p>
        </div>
        <Link href="/dashboard/agents" className="btn-secondary text-xs px-3 py-1.5 shrink-0"
          style={{ background: 'rgba(255,255,255,0.15)', border: '1px solid rgba(255,255,255,0.25)', color: '#fff' }}>
          View agents →
        </Link>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        {STATS.map((s) => (
          <div key={s.label} className="stat-card p-4">
            <div className="flex items-center justify-between mb-3">
              <span className="text-xl">{s.icon}</span>
              <span className="text-[11px] font-semibold px-2 py-0.5 rounded-full"
                style={{ background: 'var(--teal-50)', color: 'var(--teal-700)' }}>
                {s.change}
              </span>
            </div>
            <div className="text-2xl font-bold mb-0.5" style={{ color: 'var(--text-1)' }}>{s.value}</div>
            <div className="text-xs" style={{ color: 'var(--text-3)' }}>{s.label}</div>
          </div>
        ))}
      </div>

      {/* Two-column lower section */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        {/* Recent appointments */}
        <div className="card-surface p-5 lg:col-span-2">
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-sm font-semibold" style={{ color: 'var(--text-1)' }}>Recent Appointments</h3>
            <Link href="/dashboard/appointments" className="text-xs font-medium" style={{ color: 'var(--teal-600)' }}>
              View all →
            </Link>
          </div>
          <div className="flex flex-col gap-2">
            {RECENT_APPOINTMENTS.map((a) => {
              const s = STATUS_STYLES[a.status]
              return (
                <div key={a.patient + a.time}
                  className="flex items-center justify-between py-2.5 px-3 rounded-lg"
                  style={{ background: 'var(--bg-raised)' }}>
                  <div>
                    <div className="text-[13px] font-medium" style={{ color: 'var(--text-1)' }}>{a.patient}</div>
                    <div className="text-[11px] mt-0.5" style={{ color: 'var(--text-3)' }}>{a.time} · {a.type}</div>
                  </div>
                  <span className="text-[11px] font-semibold px-2 py-0.5 rounded-full"
                    style={{ background: s.bg, color: s.color }}>
                    {s.label}
                  </span>
                </div>
              )
            })}
          </div>
        </div>

        {/* Quick actions */}
        <div className="card-surface p-5">
          <h3 className="text-sm font-semibold mb-4" style={{ color: 'var(--text-1)' }}>Quick Actions</h3>
          <div className="flex flex-col gap-2">
            {[
              { label: 'Schedule Appointment', href: '/dashboard/appointments/schedule', icon: '📅' },
              { label: 'Configure AI Agent', href: '/dashboard/agents', icon: '🎙️' },
              { label: 'Publish Website', href: '/dashboard/website', icon: '🌐' },
              { label: 'Manage FAQs', href: '/dashboard/faqs', icon: '❓' },
            ].map((a) => (
              <Link key={a.href} href={a.href}
                className="flex items-center gap-3 px-3 py-2.5 rounded-lg transition-colors hover:bg-[#eaf6f7]"
                style={{ background: 'var(--bg-raised)' }}>
                <span className="text-base">{a.icon}</span>
                <span className="text-[13px] font-medium" style={{ color: 'var(--text-2)' }}>{a.label}</span>
              </Link>
            ))}
          </div>
        </div>
      </div>
    </div>
  )
}
