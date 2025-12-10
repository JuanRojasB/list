export default function validateTodo(req, res, next) {
  const { title } = req.body || {}
  if (!title || !title.trim()) {
    return res.status(400).json({ message: 'El título es obligatorio' })
  }
  next()
}
