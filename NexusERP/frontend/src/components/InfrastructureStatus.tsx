import { useQuery } from '@tanstack/react-query'
import {
    Database, Server, Activity
} from 'lucide-react'

import { getReadiness } from '../api/health'

export default function InfrastructureStatus() {
    const {
        data, isPending, isError
    } = useQuery({
        queryKey: ['system-readiness'],
        queryFn: getReadiness,
        refetchInterval: 10000
    })

    const database = isError ? undefined : data?.dependencies.database
    const redis = isError ? undefined : data?.dependencies.redis
    const ready = !isError && data?.status === 'ready'

    return (
        <section className='infrastructure'>
            <h2>Infrastructure</h2>
            <div className='status-grid'>
                <article className='status-card'>
                    <Database size={24} />
                    <h2>PostgreSQL</h2>
                    <div className={
                        database?.status === 'healthy' ? 'status healthy' : 'status neutral'
                    }>
                        {isPending ? 'Checking' : database?.status ?? 'Unknown'}
                    </div>

                    <p className='latency'>
                        {database ? `${database.latency_ms} ms` : 'No measurement'}
                    </p>
                </article>
                <article className='status-card'>
                    <Server size={24} />
                    <h2>Redis</h2>
                    <div className={
                        redis?.status === 'healthy' ? 'status healthy' : 'status neutral'
                    }>
                        {isPending ? 'Checking' : redis?.status ?? 'Unknown'}
                    </div>

                    <p className='latency'>
                        {redis ? `${redis.latency_ms} ms` : 'No measurement'}
                    </p>
                </article>
                <article className="status-card">

                    <Activity size={24} />

                    <h2>Application readiness</h2>

                    <div className={
                        ready
                            ? 'status healthy'
                            : 'status neutral'
                    }>

                        {isPending
                            ? 'Checking'
                            : isError
                                ? 'Unknown'
                                : ready
                                    ? 'Ready'
                                    : 'Not ready'}

                    </div>

                    <p className="latency">

                        {ready
                            ? 'All dependencies available'
                            : 'Check infrastructure'}

                    </p>

                </article>

            </div>

        </section>
    )
}