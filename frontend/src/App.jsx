import React, { useEffect, useState } from 'react'
import Home from './pages/Home.jsx'
import { listTodos } from './services/api.js'

export default function App() {
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [todos, setTodos] = useState([])

  useEffect(() => {
    const load = async () => {
      setLoading(true)
      setError('')
      try {
        const data = await listTodos()
        setTodos(data)
      } catch (e) {
        setError('No se pudo cargar la lista.')
      } finally {
        setLoading(false)
      }
    }
    load()
  }, [])

  return (
    <Home todos={todos} setTodos={setTodos} loading={loading} error={error} />
  )
}
