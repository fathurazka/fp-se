import { http } from '@/core/api';
import type { CentralityResult, GraphStatistics } from '../types';

export const centralityApi = {
    getCentrality: async (normalized: boolean = true): Promise<CentralityResult[]> => {
        const response = await http.get<{ success: boolean; data: CentralityResult[] }>(
            `/centrality/betweenness?normalized=${normalized}`
        );
        return response.data.data;
    },

    getTopCentralNodes: async (limit: number = 5): Promise<CentralityResult[]> => {
        const response = await http.get<{ success: boolean; data: CentralityResult[] }>(
            `/centrality/top?limit=${limit}`
        );
        return response.data.data;
    },

    getGraphStatistics: async (): Promise<GraphStatistics> => {
        const response = await http.get<{ success: boolean; data: GraphStatistics }>(
            `/graph/statistics`
        );
        return response.data.data;
    },
};
