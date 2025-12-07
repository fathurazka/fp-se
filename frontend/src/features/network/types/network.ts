// Network Types
// ==============

export interface NodeProperties {
    name?: string;
    role?: string;
    [key: string]: any;
}

export interface EdgeProperties {
    [key: string]: any;
}

export interface Node {
    id: string;
    label: string;
    properties: NodeProperties;
}

export interface Edge {
    source: string;
    target: string;
    type: string;
    properties: EdgeProperties;
}

export interface NetworkGraph {
    nodes: Node[];
    edges: Edge[];
}

export interface GraphStatistics {
    node_count: number;
    edge_count: number;
    density: number;
    avg_degree: number;
}

export interface CentralityResult {
    node_id: string;
    score: number;
    rank: number;
    properties?: NodeProperties;
}

export interface NodeDetails {
    node: Node;
    neighbors: Node[];
    neighbor_count: number;
}

// API Response types
export interface ApiResponse<T> {
    success: boolean;
    message: string;
    data: T;
}
