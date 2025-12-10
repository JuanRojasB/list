import { Router } from 'express'
import { listTodos, createTodo, updateTodo, deleteTodo } from '../controllers/todosController.js'
import validateTodo from '../middleware/validateTodo.js'

const router = Router()

router.get('/', async (req, res, next) => {
  try { res.json(await listTodos()) } catch (e) { next(e) }
})

router.post('/', validateTodo, async (req, res, next) => {
  try { const t = await createTodo(req.body); res.status(201).json(t) } catch (e) { next(e) }
})

router.put('/:id', async (req, res, next) => {
  try { const t = await updateTodo(req.params.id, req.body); if (!t) return res.status(404).json({ message: 'No encontrado' }); res.json(t) } catch (e) { next(e) }
})

router.delete('/:id', async (req, res, next) => {
  try { const ok = await deleteTodo(req.params.id); if (!ok) return res.status(404).json({ message: 'No encontrado' }); res.status(204).send() } catch (e) { next(e) }
})

export default router
