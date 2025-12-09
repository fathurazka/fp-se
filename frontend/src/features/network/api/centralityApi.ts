import { http } from '@/core/api';
import type { CentralityResult, GraphStatistics } from '../types';

export const centralityApi = {
    getCentrality: async (normalized: boolean = true): Promise<CentralityResult[]> => {
        const response = await http.get<CentralityResult[]>(
            `/centrality/betweenness?normalized=${normalized}`
        );
        return response.data;
    },

    getTopCentralNodes: async (limit: number = 5): Promise<CentralityResult[]> => {
        const response = await http.get<CentralityResult[]>(
            `/centrality/top?n=${limit}`
        );
        return response.data;
    },

    getGraphStatistics: async (): Promise<GraphStatistics> => {
        const response = await http.get<GraphStatistics>(
            `/graph/statistics`
        );
        return response.data;
    },
};
