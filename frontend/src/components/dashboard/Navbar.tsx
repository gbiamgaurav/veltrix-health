'use client'

import React from 'react'
import { usePathname } from 'next/navigation'

const PAGE_TITLES: Record<string, string> = {
  '/dashboard': 'Overview',
  '/dashboard/agents': 'AI Agents',
  '/dashboard/appointments': 'Appointments',
  '/dashboard/conversations': 'Conversations',
  '/dashboard/patients': 'Patients',
  '/dashboard/services': 'Services',
  '/dashboard/analytics': 'Analytics',
  '/dashboard/website': 'Website Builder',
  '/dashboard/widget': 'Voice Widget',
  '/dashboard/faqs': 'FAQs',
  '/dashboard/notifications': 'Notifications',
  '/dashboard/settings': 'Settings',
  '/dashboard/support': 'Support',
}

export default function Navbar() {
  const pathname = usePathname()
  const title = PAGE_TITLES[pathname] ?? 'Dashboard'

  return (
    <header className="h-14 flex items-center justify-between px-6 border-b bg-white"
      style={{ borderColor: 'var(--border)' }}>
      <h1 className="text-[15px] font-semibold" style={{ color: 'var(--text-1)' }}>{title}</h1>
      <div className="flex items-center gap-3">
        <div className="flex items-center gap-1.5 px-2.5 py-1 rounded-full text-[11px] font-semibold"
          style={{ background: 'var(--teal-50)', color: 'var(--teal-700)', border: '1px solid var(--border-hi)' }}>
          <span className="w-1.5 h-1.5 rounded-full bg-green-400 inline-block" />
          Agent active
        </div>
        <div className="w-8 h-8 rounded-full flex items-center justify-center text-xs font-bold text-white"
          style={{ background: 'var(--teal-600)' }}>
          D
        </div>
      </div>
    </header>
  )
}
