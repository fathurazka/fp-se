'use client';

import type { NetworkGraph } from '@/features/network';
import { useState } from 'react';
import {
    Card,
    CardContent,
    CardDescription,
    CardHeader,
    CardTitle,
    Badge,
    Button,
} from '@/shared/components/ui';
import { useNetworkGraph } from '@/features/network';
import { Network as NetworkIcon, Maximize2, Minimize2 } from 'lucide-react';

export default function NetworkPage() {
    const { data: networkGraph, isLoading, error } = useNetworkGraph();
    const [selectedNode, setSelectedNode] = useState<string | null>(null);

    if (isLoading) {
        return (
            <div className="flex h-full items-center justify-center">
                <div className="text-center">
                    <div className="mb-4 inline-block h-8 w-8 animate-spin rounded-full border-4 border-solid border-current border-r-transparent"></div>
                    <p className="text-muted-foreground">Loading network graph...</p>
                </div>
            </div>
        );
    }

    if (error) {
        return (
            <div className="flex h-full items-center justify-center">
                <Card className="max-w-md">
                    <CardHeader>
                        <CardTitle>Error Loading Data</CardTitle>
                        <CardDescription>
                            Failed to load network graph. Please check your backend connection.
                        </CardDescription>
                    </CardHeader>
                </Card>
            </div>
        );
    }

    return (
        <div className="space-y-6">
            <div className="flex items-center justify-between">
                <div>
                    <h1 className="text-3xl font-bold">Network Visualization</h1>
                    <p className="text-muted-foreground">
                        Explore the work handover network
                    </p>
                </div>
            </div>

            {/* Network Stats */}
            <div className="grid gap-4 md:grid-cols-3">
                <Card>
                    <CardHeader className="pb-3">
                        <CardTitle className="text-sm font-medium">Total Nodes</CardTitle>
                    </CardHeader>
                    <CardContent>
                        <div className="text-2xl font-bold">{networkGraph?.nodes.length || 0}</div>
                    </CardContent>
                </Card>
                <Card>
                    <CardHeader className="pb-3">
                        <CardTitle className="text-sm font-medium">Total Edges</CardTitle>
                    </CardHeader>
                    <CardContent>
                        <div className="text-2xl font-bold">{networkGraph?.edges.length || 0}</div>
                    </CardContent>
                </Card>
                <Card>
                    <CardHeader className="pb-3">
                        <CardTitle className="text-sm font-medium">Avg Connections</CardTitle>
                    </CardHeader>
                    <CardContent>
                        <div className="text-2xl font-bold">
                            {networkGraph && networkGraph.nodes.length > 0
                                ? ((networkGraph.edges.length * 2) / networkGraph.nodes.length).toFixed(1)
                                : '0.0'}
                        </div>
                    </CardContent>
                </Card>
            </div>

            {/* Network Visualization Placeholder */}
            <Card>
                <CardHeader>
                    <CardTitle>Network Graph</CardTitle>
                    <CardDescription>
                        Visual representation of HANDOVER_TO relationships between resources
                    </CardDescription>
                </CardHeader>
                <CardContent>
                    <div className="flex min-h-[500px] items-center justify-center rounded-lg border-2 border-dashed bg-muted/20">
                        <div className="text-center">
                            <NetworkIcon className="mx-auto mb-4 h-12 w-12 text-muted-foreground" />
                            <h3 className="mb-2 font-semibold">Graph Visualization</h3>
                            <p className="mb-4 text-sm text-muted-foreground">
                                Network graph with {networkGraph?.nodes.length || 0} nodes and{' '}
                                {networkGraph?.edges.length || 0} edges
                            </p>
                            <p className="text-xs text-muted-foreground">
                                For advanced visualization, consider using libraries like D3.js, Cytoscape.js, or ForceGraph
                            </p>
                        </div>
                    </div>
                </CardContent>
            </Card>

            {/* Node List */}
            <Card>
                <CardHeader>
                    <CardTitle>Network Nodes</CardTitle>
                    <CardDescription>All resources in the network</CardDescription>
                </CardHeader>
                <CardContent>
                    <div className="grid gap-2 md:grid-cols-2 lg:grid-cols-3">
                        {networkGraph?.nodes.map((node) => (
                            <Card
                                key={node.id}
                                className="cursor-pointer transition-colors hover:bg-accent"
                                onClick={() => setSelectedNode(node.id)}
                            >
                                <CardContent className="p-4">
                                    <div className="flex items-start justify-between">
                                        <div>
                                            <p className="font-medium">
                                                {node.properties.name || `Node ${node.id}`}
                                            </p>
                                            <p className="text-xs text-muted-foreground">ID: {node.id}</p>
                                        </div>
                                        <Badge variant="outline">{node.label}</Badge>
                                    </div>
                                    {node.properties.role && (
                                        <p className="mt-2 text-sm text-muted-foreground">
                                            {node.properties.role}
                                        </p>
                                    )}
                                </CardContent>
                            </Card>
                        ))}
                    </div>
                </CardContent>
            </Card>
        </div>
    );
}
