import dotenv from 'dotenv'
import mysql from 'mysql2/promise'
import mongoose from 'mongoose'
import { mysqlModel } from '../models/todoModel_mysql.js'
import { mongoModel } from '../models/todoModel_mongo.js'

dotenv.config()

let model = null
export const memoryStore = {
  data: [],
  async list() { return [...this.data].reverse() },
  async create(t) { const id = Math.random().toString(36).slice(2); const doc = { id, ...t }; this.data.push(doc); return doc },
  async update(id, t) {
    const idx = this.data.findIndex(x => x.id == id)
    if (idx === -1) return null
    this.data[idx] = { ...this.data[idx], ...t }
    return this.data[idx]
  },
  async delete(id) { const len = this.data.length; this.data = this.data.filter(x => x.id != id); return this.data.length < len }
}

export async function connectDB() {
  const type = (process.env.DATABASE_TYPE || '').toLowerCase()
  try {
    if (type === 'mysql' && process.env.DATABASE_URL) {
      const pool = await mysql.createPool(process.env.DATABASE_URL)
      model = mysqlModel(pool)
    } else if (type === 'mongodb' && process.env.MONGODB_URI) {
      await mongoose.connect(process.env.MONGODB_URI)
      model = mongoModel()
    } else {
      model = memoryStore
    }
  } catch (e) {
    console.error('Error conectando DB:', e)
    model = memoryStore
  }
}

export function getModel() { return model || memoryStore }
