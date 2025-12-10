const getBaseUrl = () => {
  const url = import.meta.env.VITE_API_URL || 'http://localhost:8080'
  return url.replace(/\/$/, '')
}

export const listTodos = async () => {
  const res = await fetch(`${getBaseUrl()}/api/todos`)
  if (!res.ok) throw new Error('Failed')
  return res.json()
}

export const createTodo = async (payload) => {
  const res = await fetch(`${getBaseUrl()}/api/todos`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  })
  if (!res.ok) throw new Error('Failed')
  return res.json()
}

export const updateTodo = async (id, payload) => {
  const res = await fetch(`${getBaseUrl()}/api/todos/${id}`, {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  })
  if (!res.ok) throw new Error('Failed')
  return res.json()
}

export const deleteTodo = async (id) => {
  const res = await fetch(`${getBaseUrl()}/api/todos/${id}`, { method: 'DELETE' })
  if (!res.ok) throw new Error('Failed')
  return { ok: true }
}

export { getBaseUrl }
