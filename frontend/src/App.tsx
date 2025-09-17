import { useState } from 'react'

function App() {
  const [health, setHealth] = useState<string>('')
  
  async function ping() {
    try {
      const r = await fetch('http://localhost:8000/health')
      const j = await r.json()
      setHealth(JSON.stringify(j, null, 2))
    } catch (e) {
      setHealth(`Error: ${e}`)
    }
  }

  return (
    <div className="p-6">
      <h1 className="text-2xl font-semibold mb-4">OT Performance Assurance</h1>
      <div className="space-y-4">
        <button 
          className="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700" 
          onClick={ping}
        >
          Ping API
        </button>
        {health && (
          <pre className="bg-gray-100 p-4 rounded text-sm overflow-auto">
            {health}
          </pre>
        )}
      </div>
    </div>
  )
}

export default App
