import mongoose from 'mongoose'

const TodoSchema = new mongoose.Schema({
  title: { type: String, required: true },
  description: { type: String, default: '' },
  status: { type: String, enum: ['pending', 'completed'], default: 'pending' },
  created_at: { type: Date, default: Date.now }
})

const Todo = mongoose.models.Todo || mongoose.model('Todo', TodoSchema)

export function mongoModel() {
  return {
    async list() { return Todo.find().sort({ _id: -1 }).lean() },
    async create(t) { const doc = await Todo.create(t); return doc.toObject() },
    async update(id, t) {
      const doc = await Todo.findByIdAndUpdate(id, t, { new: true }).lean()
      return doc
    },
    async delete(id) {
      const res = await Todo.findByIdAndDelete(id)
      return !!res
    }
  }
}
