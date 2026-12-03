import { apiClient } from './client'
import type { HealthResponse, ReadinessResponse } from '../types/health'

export async function getHealth(): Promise<HealthResponse> {
    const response = await apiClient.get<HealthResponse>('/health')

    return response.data
}

export async function getReadiness(): Promise<ReadinessResponse> {
    const response = await apiClient.get<ReadinessResponse>(
        '/health/ready',
        {
            validateStatus: status => status === 200 || status === 503
        }
    )
    
    return response.data
}