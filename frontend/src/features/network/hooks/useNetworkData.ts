// Network Data Hooks
// ===================

import { useQuery } from '@tanstack/react-query';
import { networkApi } from '../api/networkApi';

/**
 * Hook to fetch and cache network graph data
 */
export const useNetworkGraph = () => {
    return useQuery({
        queryKey: ['network', 'graph'],
        queryFn: networkApi.getGraph,
        staleTime: 5 * 60 * 1000, // 5 minutes
    });
};

/**
 * Hook to fetch graph statistics
 */
export const useGraphStatistics = () => {
    return useQuery({
        queryKey: ['network', 'statistics'],
        queryFn: networkApi.getStatistics,
        staleTime: 5 * 60 * 1000,
    });
};

/**
 * Hook to fetch betweenness centrality data
 */
export const useCentrality = (normalized: boolean = true) => {
    return useQuery({
        queryKey: ['network', 'centrality', normalized],
        queryFn: () => networkApi.calculateCentrality(normalized),
        staleTime: 10 * 60 * 1000, // 10 minutes (calculation is expensive)
    });
};

/**
 * Hook to fetch top central nodes
 */
export const useTopCentralNodes = (n: number = 10, normalized: boolean = true) => {
    return useQuery({
        queryKey: ['network', 'top-central', n, normalized],
        queryFn: () => networkApi.getTopCentralNodes(n, normalized),
        staleTime: 10 * 60 * 1000,
    });
};

/**
 * Hook to fetch node details
 */
export const useNodeDetails = (nodeId: string | null) => {
    return useQuery({
        queryKey: ['network', 'node', nodeId],
        queryFn: () => networkApi.getNodeDetails(nodeId!),
        enabled: !!nodeId,
        staleTime: 5 * 60 * 1000,
    });
};
