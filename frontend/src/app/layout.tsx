import React from 'react'
import type { Metadata } from 'next'
import '../styles/globals.css'

export const metadata: Metadata = {
  title: 'Veltrix Health — AI Voice Agents for Healthcare',
  description: 'Automate patient appointments, calls, and triage with AI voice agents built for healthcare.',
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
