import { getModel } from '../config/db.js'

export async function listTodos() {
  const model = getModel()
  return model.list()
}

export async function createTodo(body) {
  if (!body || !body.title || !body.title.trim()) {
    const err = new Error('El título es obligatorio')
    err.status = 400
    throw err
  }
  const model = getModel()
  return model.create({ title: body.title.trim(), description: body.description || '', status: 'pending' })
}

export async function updateTodo(id, body) {
  const model = getModel()
  return model.update(id, body)
}

export async function deleteTodo(id) {
  const model = getModel()
  return model.delete(id)
}
