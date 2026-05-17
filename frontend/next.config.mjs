/** @type {import('next').NextConfig} */
const nextConfig = {
  output: 'standalone',
  images: {
    remotePatterns: [
      { protocol: 'https', hostname: '*.supabase.co' },
    ],
  },
  // Proxy /api/* to the FastAPI backend so browser same-origin rules are satisfied
  async rewrites() {
    const backendUrl = process.env.API_URL || 'http://localhost:8000'
    return [
      { source: '/api/:path*', destination: `${backendUrl}/api/:path*` },
    ]
  },
}

export default nextConfig
