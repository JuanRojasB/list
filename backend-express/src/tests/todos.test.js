import request from 'supertest'
import app from '../index.js'

describe('Todos API', () => {
  let createdId

  it('GET /api/todos should return 200', async () => {
    const res = await request(app).get('/api/todos')
    expect(res.statusCode).toBe(200)
    expect(Array.isArray(res.body)).toBe(true)
  })

  it('POST /api/todos should create', async () => {
    const res = await request(app).post('/api/todos').send({ title: 'Test' })
    expect(res.statusCode).toBe(201)
    expect(res.body.title).toBe('Test')
    createdId = res.body.id || res.body._id
    expect(createdId).toBeDefined()
  })

  it('DELETE /api/todos/:id should delete', async () => {
    const res = await request(app).delete(`/api/todos/${createdId}`)
    expect([200,204,404]).toContain(res.statusCode)
  })
})
