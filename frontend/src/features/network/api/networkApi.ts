// Network API Client
// ===================

import { http } from '@/core/api';
import type {
    NetworkGraph,
    GraphStatistics,
    CentralityResult,
    NodeDetails,
    Node,
    Edge,
} from '../types/network';

export const networkApi = {
    /**
     * Get complete network graph
     */
    getGraph: async (): Promise<NetworkGraph> => {
        const response = await http.get<NetworkGraph>('/graph');
        return response.data;
    },

    /**
     * Get all nodes
     */
    getNodes: async (): Promise<Node[]> => {
        const response = await http.get<Node[]>('/graph/nodes');
        return response.data;
    },

    /**
     * Get all edges
     */
    getEdges: async (): Promise<Edge[]> => {
        const response = await http.get<Edge[]>('/graph/edges');
        return response.data;
    },

    /**
     * Get graph statistics
     */
    getStatistics: async (): Promise<GraphStatistics> => {
        const response =
            await http.get<GraphStatistics>('/graph/statistics');
        return response.data;
    },

    /**
     * Get node details
     */
    getNodeDetails: async (nodeId: string): Promise<NodeDetails> => {
        const response = await http.get<NodeDetails>(
            `/graph/node/${nodeId}`
        );
        return response.data;
    },

    /**
     * Calculate betweenness centrality for all nodes
     */
    calculateCentrality: async (
        normalized: boolean = true
    ): Promise<CentralityResult[]> => {
        const response = await http.get<CentralityResult[]>(
            `/centrality/betweenness?normalized=${normalized}`
        );
        return response.data;
    },

    /**
     * Get top N most central nodes
     */
    getTopCentralNodes: async (
        n: number = 10,
        normalized: boolean = true
    ): Promise<CentralityResult[]> => {
        const response = await http.get<CentralityResult[]>(
            `/centrality/top?n=${n}&normalized=${normalized}`
        );
        return response.data;
    },

    /**
     * Get centrality for specific node
     */
    getNodeCentrality: async (
        nodeId: string,
        normalized: boolean = true
    ): Promise<CentralityResult> => {
        const response = await http.get<CentralityResult>(
            `/centrality/node/${nodeId}?normalized=${normalized}`
        );
        return response.data;
    },
};
