import { useQuery } from "@tanstack/react-query"

import {
  Activity,
  Server,
  Layers,
  RefreshCw
} from 'lucide-react'

import InfrastructureStatus from "./components/InfrastructureStatus"

import { getHealth } from "./api/health"

import './App.css'

function App() {
  const {
    data,
    isPending,
    isError,
    isFetching,
    refetch
  } = useQuery({
    queryKey: ['system-health'],
    queryFn: getHealth,
    refetchInterval: 10000
  })

  const isHealthy = !isError && data?.status === 'healthy'
  const status = isPending ? 'Connecting' : isHealthy ? 'Operational' : 'Unavailable'

  return (
    <div className="application">
      <header className="header">
        <div className="brand">
          <Layers size={30} />
          <span>NexusERP</span>
        </div>
        <span className="version">
          v{data?.version ?? '0.1.1'}
        </span>
      </header>

      <main className="container">
        <p className="eyebrow">
          DEVELOPMENT ENVIRONMENT
        </p>
        
        <h1>System overview</h1>

        <p className="subtitle">
          Enterprise Resource Planning Platform
        </p>

        <div className="status-grid">
          <article className="status_card">
            <Activity size={24} />
            <h2>Backend status</h2>
            <div className={
              isHealthy ? 'status healthy' : 'status neutral'
            }>
              {status}
            </div>
          </article>
          <article className="status-card">
            <Server size={24} />
            <h2>Environment</h2>
            <div className="status">
              {data?.environment ?? 'Unknown'}
            </div>
          </article>
          <article className="status-card">
            <Layers size={24} />
            <h2>API version</h2>
            <div  className="status">
              {data?.version ?? 'Unknown'}
            </div>
          </article>
        </div>

        <section className="details">
          <div className="details-header">
            <h2>API connection</h2>
            <button onClick={() => refetch()} disabled={isFetching}>
              <RefreshCw size={16} />
              Refresh
            </button>
          </div>

          {isPending && (
            <p>Connecting to NexusERP API...</p>
          )}

          {isError && (
            <p className="error">
              Unable to connect to the backend.
            </p>
          )}

          {data && !isError && (
            <pre>
              {JSON.stringify(data, null, 2)}
            </pre>
          )}
        </section>
        <InfrastructureStatus />
        
        <footer>
          NexusERP · Software Engineering Portfolio
        </footer>
      </main>
    </div>
  )
}

export default App