import React from 'react'
import TodoList from '../components/TodoList.jsx'
import TodoForm from '../components/TodoForm.jsx'

export default function Home({ todos, setTodos, loading, error }) {
  return (
    <div className="container">
      <h1>Todo List</h1>
      {error && <p className="error">{error}</p>}
      <TodoForm setTodos={setTodos} />
      {loading ? <p>Cargando...</p> : <TodoList todos={todos} setTodos={setTodos} />}
    </div>
  )
}
