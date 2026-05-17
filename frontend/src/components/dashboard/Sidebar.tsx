'use client'

import React from 'react'
import Link from 'next/link'
import { usePathname } from 'next/navigation'

const NAV = [
  { label: 'Overview', href: '/dashboard', icon: '◈' },
  { label: 'AI Agents', href: '/dashboard/agents', icon: '🎙️' },
  { label: 'Appointments', href: '/dashboard/appointments', icon: '📅' },
  { label: 'Conversations', href: '/dashboard/conversations', icon: '💬' },
  { label: 'Patients', href: '/dashboard/patients', icon: '👤' },
  { label: 'Services', href: '/dashboard/services', icon: '🏥' },
  { label: 'Analytics', href: '/dashboard/analytics', icon: '📊' },
  { label: 'Website', href: '/dashboard/website', icon: '🌐' },
  { label: 'Widget', href: '/dashboard/widget', icon: '🔌' },
  { label: 'FAQs', href: '/dashboard/faqs', icon: '❓' },
  { label: 'Notifications', href: '/dashboard/notifications', icon: '🔔' },
]

const BOTTOM_NAV = [
  { label: 'Support', href: '/dashboard/support', icon: '💡' },
  { label: 'Settings', href: '/dashboard/settings', icon: '⚙️' },
]

export default function Sidebar() {
  const pathname = usePathname()

  const isActive = (href: string) =>
    href === '/dashboard' ? pathname === '/dashboard' : pathname.startsWith(href)

  return (
    <aside className="gradient-sidebar w-56 flex-shrink-0 flex flex-col h-screen sticky top-0">
      {/* Logo */}
      <div className="px-5 py-5 flex items-center gap-2.5 border-b" style={{ borderColor: 'rgba(255,255,255,0.08)' }}>
        <span className="text-xl">🩺</span>
        <span className="font-bold text-sm text-white">Veltrix Health</span>
      </div>

      {/* Primary nav */}
      <nav className="flex-1 px-3 py-4 flex flex-col gap-0.5 overflow-y-auto">
        <span className="section-label px-3 mb-2">Main</span>
        {NAV.map((item) => (
          <Link
            key={item.href}
            href={item.href}
            className={isActive(item.href) ? 'sidebar-link-active' : 'sidebar-link'}
          >
            <span className="text-base leading-none">{item.icon}</span>
            {item.label}
          </Link>
        ))}
      </nav>

      {/* Bottom nav */}
      <div className="px-3 pb-4 flex flex-col gap-0.5 border-t" style={{ borderColor: 'rgba(255,255,255,0.08)', paddingTop: '12px' }}>
        {BOTTOM_NAV.map((item) => (
          <Link
            key={item.href}
            href={item.href}
            className={isActive(item.href) ? 'sidebar-link-active' : 'sidebar-link'}
          >
            <span className="text-base leading-none">{item.icon}</span>
            {item.label}
          </Link>
        ))}

        {/* User pill */}
        <div className="mt-3 flex items-center gap-2.5 px-3 py-2 rounded-lg" style={{ background: 'rgba(255,255,255,0.07)' }}>
          <div className="w-7 h-7 rounded-full flex items-center justify-center text-xs font-bold text-white"
            style={{ background: 'var(--teal-600)' }}>
            G
          </div>
          <div className="flex-1 min-w-0">
            <div className="text-[12px] font-semibold text-white truncate">Gaurav Bhattacharya</div>
            <div className="text-[10px] truncate" style={{ color: 'rgba(255,255,255,0.45)' }}>gaurav@clinic.com</div>
          </div>
        </div>
      </div>
    </aside>
  )
}
