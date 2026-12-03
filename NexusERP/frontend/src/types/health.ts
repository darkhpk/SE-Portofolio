export interface HealthResponse {
    status: string
    application: string
    version: string
    environment: string
    timestamp: string
}

export interface DependencyHealth {
    status: 'healthy' | 'unavailable'
    latency_ms: number
}

export interface ReadinessResponse {
    status: 'ready' | 'not_ready'
    application: string
    dependencies: {
        database: DependencyHealth
        redis: DependencyHealth
    }

    timestamp: string
}