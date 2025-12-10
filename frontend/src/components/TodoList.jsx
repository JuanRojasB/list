import React from 'react'
import { deleteTodo, updateTodo } from '../services/api.js'

export default function TodoList({ todos, setTodos }) {
  const onDelete = async (id) => {
    await deleteTodo(id)
    setTodos((prev) => prev.filter(t => t.id !== id))
  }

  const toggleStatus = async (todo) => {
    const updated = await updateTodo(todo.id, { status: todo.status === 'pending' ? 'completed' : 'pending' })
    setTodos((prev) => prev.map(t => t.id === todo.id ? updated : t))
  }

  return (
    <ul>
      {todos.map(todo => (
        <li key={todo.id} className={todo.status === 'completed' ? 'done' : ''}>
          <strong>{todo.title}</strong> {todo.description ? `- ${todo.description}` : ''}
          <button onClick={() => toggleStatus(todo)}>{todo.status === 'pending' ? 'Completar' : 'Reabrir'}</button>
          <button className="danger" onClick={() => onDelete(todo.id)}>Eliminar</button>
        </li>
      ))}
    </ul>
  )
}
