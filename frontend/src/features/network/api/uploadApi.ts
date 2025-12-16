import { http } from '@/core/api';

export interface UploadResponse {
    graph_id: string;
    upload_metadata: {
        total_cases: number;
        total_events: number;
        total_nodes: number;
        total_edges: number;
        total_handovers: number;
        date_range: {
            start: string;
            end: string;
        };
    };
    graph_statistics: {
        node_count: number;
        edge_count: number;
        density: number;
        avg_degree: number;
    };
    filename: string;
}

export interface UploadStatus {
    uploaded: boolean;
    graph_id?: string;
    statistics?: {
        node_count: number;
        edge_count: number;
        density: number;
        avg_degree: number;
    };
}

export const uploadApi = {
    uploadCSV: async (file: File): Promise<UploadResponse> => {
        const formData = new FormData();
        formData.append('file', file);

        const response = await http.post<UploadResponse>('/upload', formData, {
            headers: {
                'Content-Type': 'multipart/form-data',
            },
        });

        return response.data;
    },

    getStatus: async (): Promise<UploadStatus> => {
        const response = await http.get<UploadStatus>('/upload/status');
        return response.data;
    },
};
