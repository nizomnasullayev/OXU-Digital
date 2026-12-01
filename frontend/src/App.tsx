import { useEffect, useState } from 'react'

export default function App() {
  const [status, setStatus] = useState('loading...')

  useEffect(() => {
    fetch('/api/health')
      .then((r) => r.json())
      .then((d) => setStatus(`${d.status}, database ${d.database}`))
      .catch(() => setStatus('backend not reachable'))
  }, [])

  return <h1>OXU Digital: {status}</h1>
}