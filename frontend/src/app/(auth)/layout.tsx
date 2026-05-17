import React from 'react'
import Link from 'next/link'

export default function AuthLayout({ children }: { children: React.ReactNode }) {
  return (
    <div className="min-h-screen gradient-mesh flex flex-col items-center justify-center px-4">
      <Link href="/" className="flex items-center gap-2 mb-8">
        <span className="text-2xl">🩺</span>
        <span className="font-bold text-lg" style={{ color: 'var(--teal-800)' }}>Veltrix Health</span>
      </Link>
      <div className="card-raised w-full max-w-sm p-8">
        {children}
      </div>
    </div>
  )
}
