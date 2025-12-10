import React, { useState } from 'react'
import { createTodo } from '../services/api.js'

export default function TodoForm({ setTodos }) {
  const [title, setTitle] = useState('')
  const [description, setDescription] = useState('')
  const [error, setError] = useState('')

  const onSubmit = async (e) => {
    e.preventDefault()
    setError('')
    if (!title.trim()) {
      setError('El título es obligatorio')
      return
    }
    const todo = await createTodo({ title, description })
    setTodos(prev => [todo, ...prev])
    setTitle('')
    setDescription('')
  }

  return (
    <form onSubmit={onSubmit}>
      <input placeholder="Título" value={title} onChange={e => setTitle(e.target.value)} />
      <input placeholder="Descripción" value={description} onChange={e => setDescription(e.target.value)} />
      <button type="submit">Agregar</button>
      {error && <p className="error">{error}</p>}
    </form>
  )
}
