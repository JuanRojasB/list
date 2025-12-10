import mysql from 'mysql2/promise'

export function mysqlModel(pool) {
  return {
    async list() {
      const [rows] = await pool.query('CREATE TABLE IF NOT EXISTS todos (id INT AUTO_INCREMENT PRIMARY KEY, title VARCHAR(255) NOT NULL, description TEXT, status VARCHAR(20) DEFAULT "pending", created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP); SELECT * FROM todos ORDER BY id DESC')
      const result = Array.isArray(rows) ? rows.pop() : rows
      return result
    },
    async create(t) {
      await pool.query('INSERT INTO todos(title, description, status) VALUES(?,?,?)', [t.title, t.description, t.status])
      const [rows] = await pool.query('SELECT * FROM todos ORDER BY id DESC LIMIT 1')
      return rows[0]
    },
    async update(id, t) {
      const [rows] = await pool.query('SELECT * FROM todos WHERE id=?', [id])
      if (!rows.length) return null
      const upd = { title: t.title ?? rows[0].title, description: t.description ?? rows[0].description, status: t.status ?? rows[0].status }
      await pool.query('UPDATE todos SET title=?, description=?, status=? WHERE id=?', [upd.title, upd.description, upd.status, id])
      const [rows2] = await pool.query('SELECT * FROM todos WHERE id=?', [id])
      return rows2[0]
    },
    async delete(id) {
      const [res] = await pool.query('DELETE FROM todos WHERE id=?', [id])
      return res.affectedRows > 0
    }
  }
}
