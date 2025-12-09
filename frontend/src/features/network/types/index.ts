export interface CentralityResult {
    node_id: string;
    score: number;
    rank: number;
    properties?: {
        name?: string;
        role?: string;
        [key: string]: any;
    };
}

export interface GraphStatistics {
    node_count: number;
    edge_count: number;
    density: number;
    avg_degree: number;
}
