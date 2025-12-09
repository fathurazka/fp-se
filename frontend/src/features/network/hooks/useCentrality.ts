import { useQuery } from '@tanstack/react-query';
import { centralityApi } from '../api/centralityApi';

export const useCentrality = (normalized: boolean = true) => {
    return useQuery({
        queryKey: ['centrality', normalized],
        queryFn: () => centralityApi.getCentrality(normalized),
    });
};

export const useTopCentralNodes = (limit: number = 5) => {
    return useQuery({
        queryKey: ['topCentralNodes', limit],
        queryFn: () => centralityApi.getTopCentralNodes(limit),
    });
};

export const useGraphStatistics = () => {
    return useQuery({
        queryKey: ['graphStatistics'],
        queryFn: () => centralityApi.getGraphStatistics(),
    });
};
