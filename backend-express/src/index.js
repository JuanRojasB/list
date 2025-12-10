import express from 'express'
import cors from 'cors'
import dotenv from 'dotenv'
import todosRouter from './routes/todos.js'
import { connectDB, memoryStore } from './config/db.js'
import errorHandler from './middleware/errorHandler.js'

dotenv.config()
const app = express()
const PORT = process.env.PORT || 8080

app.use(express.json())

const allowAll = process.env.NODE_ENV !== 'production'
app.use(cors({ origin: allowAll ? '*' : process.env.FRONTEND_URL }))

connectDB().catch(() => {
  console.warn('DB no conectada, usando almacenamiento en memoria.')
})

app.get('/health', (req, res) => res.json({ ok: true }))
app.use('/api/todos', todosRouter)
app.use(errorHandler)

if (process.env.NODE_ENV !== 'test') {
  app.listen(PORT, () => console.log(`Express listening on ${PORT}`))
}

export default app
export { memoryStore }
