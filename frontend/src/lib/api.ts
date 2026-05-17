// Relative paths — Next.js rewrites /api/* → FastAPI backend via next.config.mjs
async function apiFetch<T = unknown>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(path, {
    headers: { 'Content-Type': 'application/json', ...options?.headers },
    ...options,
  })
  if (!res.ok) {
    const error = await res.text()
    throw new Error(error || `API error ${res.status}`)
  }
  return res.json() as Promise<T>
}

function authHeaders(token: string): HeadersInit {
  return { Authorization: `Bearer ${token}` }
}

export const api = {
  // ── Business ──────────────────────────────────────────────────────────────
  business: {
    get: (token: string) =>
      apiFetch('/api/business/me', { headers: authHeaders(token) }),
    update: (token: string, data: unknown) =>
      apiFetch('/api/business/me', { method: 'PUT', body: JSON.stringify(data), headers: authHeaders(token) }),
  },

  // ── Agents ────────────────────────────────────────────────────────────────
  agents: {
    list: (token: string, businessId: string) =>
      apiFetch(`/api/agents?business_id=${businessId}`, { headers: authHeaders(token) }),
    get: (token: string, id: string) =>
      apiFetch(`/api/agents/${id}`, { headers: authHeaders(token) }),
    create: (token: string, data: unknown) =>
      apiFetch('/api/agents', { method: 'POST', body: JSON.stringify(data), headers: authHeaders(token) }),
    update: (token: string, id: string, data: unknown) =>
      apiFetch(`/api/agents/${id}`, { method: 'PUT', body: JSON.stringify(data), headers: authHeaders(token) }),
    delete: (token: string, id: string) =>
      apiFetch(`/api/agents/${id}`, { method: 'DELETE', headers: authHeaders(token) }),
  },

  // ── Appointments ──────────────────────────────────────────────────────────
  appointments: {
    list: (token: string, businessId: string) =>
      apiFetch(`/api/appointments?business_id=${businessId}`, { headers: authHeaders(token) }),
    get: (token: string, id: string) =>
      apiFetch(`/api/appointments/${id}`, { headers: authHeaders(token) }),
    create: (token: string, data: unknown) =>
      apiFetch('/api/appointments', { method: 'POST', body: JSON.stringify(data), headers: authHeaders(token) }),
    update: (token: string, id: string, data: unknown) =>
      apiFetch(`/api/appointments/${id}`, { method: 'PATCH', body: JSON.stringify(data), headers: authHeaders(token) }),
    confirm: (token: string, id: string) =>
      apiFetch(`/api/appointments/${id}/confirm`, { method: 'POST', headers: authHeaders(token) }),
    delete: (token: string, id: string) =>
      apiFetch(`/api/appointments/${id}`, { method: 'DELETE', headers: authHeaders(token) }),
  },

  // ── Conversations ─────────────────────────────────────────────────────────
  conversations: {
    list: (token: string, businessId: string) =>
      apiFetch(`/api/conversations?business_id=${businessId}`, { headers: authHeaders(token) }),
    create: (token: string, data: unknown) =>
      apiFetch('/api/conversations', { method: 'POST', body: JSON.stringify(data), headers: authHeaders(token) }),
  },

  // ── Services ──────────────────────────────────────────────────────────────
  services: {
    list: (token: string, businessId: string) =>
      apiFetch(`/api/services?business_id=${businessId}`, { headers: authHeaders(token) }),
    create: (token: string, data: unknown) =>
      apiFetch('/api/services', { method: 'POST', body: JSON.stringify(data), headers: authHeaders(token) }),
    update: (token: string, id: string, data: unknown) =>
      apiFetch(`/api/services/${id}`, { method: 'PUT', body: JSON.stringify(data), headers: authHeaders(token) }),
    delete: (token: string, id: string) =>
      apiFetch(`/api/services/${id}`, { method: 'DELETE', headers: authHeaders(token) }),
  },

  // ── FAQs ──────────────────────────────────────────────────────────────────
  faqs: {
    list: (token: string, businessId: string) =>
      apiFetch(`/api/faqs?business_id=${businessId}`, { headers: authHeaders(token) }),
    create: (token: string, data: unknown) =>
      apiFetch('/api/faqs', { method: 'POST', body: JSON.stringify(data), headers: authHeaders(token) }),
    update: (token: string, id: string, data: unknown) =>
      apiFetch(`/api/faqs/${id}`, { method: 'PUT', body: JSON.stringify(data), headers: authHeaders(token) }),
    delete: (token: string, id: string) =>
      apiFetch(`/api/faqs/${id}`, { method: 'DELETE', headers: authHeaders(token) }),
  },

  // ── Widget ────────────────────────────────────────────────────────────────
  widget: {
    getConfig: (businessId: string) =>
      apiFetch(`/api/widget/config?business_id=${businessId}`),
    saveConfig: (token: string, data: unknown) =>
      apiFetch('/api/widget/config', { method: 'POST', body: JSON.stringify(data), headers: authHeaders(token) }),
    getSlots: (businessId: string, date: string) =>
      apiFetch(`/api/widget/slots?business_id=${businessId}&date=${date}`),
  },

  // ── Website ───────────────────────────────────────────────────────────────
  website: {
    get: (token: string, businessId: string) =>
      apiFetch(`/api/website?business_id=${businessId}`, { headers: authHeaders(token) }),
    save: (token: string, data: unknown) =>
      apiFetch('/api/website', { method: 'POST', body: JSON.stringify(data), headers: authHeaders(token) }),
    publish: (token: string, businessId: string) =>
      apiFetch('/api/website/publish', { method: 'POST', body: JSON.stringify({ business_id: businessId }), headers: authHeaders(token) }),
    checkSlug: (slug: string) =>
      apiFetch(`/api/website/check-slug?slug=${slug}`),
    getBySlug: (slug: string) =>
      apiFetch(`/api/website/by-slug/${slug}`),
  },

  // ── Notifications ─────────────────────────────────────────────────────────
  notifications: {
    get: (token: string, businessId: string) =>
      apiFetch(`/api/notifications?business_id=${businessId}`, { headers: authHeaders(token) }),
    save: (token: string, data: unknown) =>
      apiFetch('/api/notifications', { method: 'PUT', body: JSON.stringify(data), headers: authHeaders(token) }),
  },

  // ── Realtime voice ────────────────────────────────────────────────────────
  realtime: {
    createSession: (data: unknown) =>
      apiFetch('/api/realtime/session', { method: 'POST', body: JSON.stringify(data) }),
  },

  // ── Portal (patient-facing) ───────────────────────────────────────────────
  portal: {
    checkEmail: (email: string, businessId: string) =>
      apiFetch(`/api/portal/check-email?email=${encodeURIComponent(email)}&business_id=${businessId}`),
    register: (data: unknown) =>
      apiFetch('/api/portal/register', { method: 'POST', body: JSON.stringify(data) }),
    login: (data: unknown) =>
      apiFetch('/api/portal/login', { method: 'POST', body: JSON.stringify(data) }),
    getAppointments: (email: string, businessId: string) =>
      apiFetch(`/api/portal/appointments?patient_email=${encodeURIComponent(email)}&business_id=${businessId}`),
    getPaymentConfig: (businessId: string) =>
      apiFetch(`/api/portal/payment-config?business_id=${businessId}`),
    recordPayment: (data: unknown) =>
      apiFetch('/api/portal/record-payment', { method: 'POST', body: JSON.stringify(data) }),
  },

  // ── Health ────────────────────────────────────────────────────────────────
  health: () => apiFetch('/api/health'),
}
