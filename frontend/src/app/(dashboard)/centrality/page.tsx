'use client';

import { useState } from 'react';
import type { CentralityResult } from '@/features/network';
import {
    Card,
    CardContent,
    CardDescription,
    CardHeader,
    CardTitle,
    Table,
    TableBody,
    TableCell,
    TableHead,
    TableHeader,
    TableRow,
    Button,
    Badge,
} from '@/shared/components/ui';
import { useCentrality } from '@/features/network';
import { ArrowUpDown, Trophy } from 'lucide-react';

export default function CentralityPage() {
    const [normalized, setNormalized] = useState(true);
    const { data: centralityResults, isLoading, error } = useCentrality(normalized);

    if (isLoading) {
        return (
            <div className="flex h-full items-center justify-center">
                <div className="text-center">
                    <div className="mb-4 inline-block h-8 w-8 animate-spin rounded-full border-4 border-solid border-current border-r-transparent"></div>
                    <p className="text-muted-foreground">Calculating centrality scores...</p>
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
                            Failed to calculate centrality scores. Please check your backend connection.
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
                    <h1 className="text-3xl font-bold">Betweenness Centrality</h1>
                    <p className="text-muted-foreground">
                        Node importance based on network position
                    </p>
                </div>
                <Button
                    variant="outline"
                    onClick={() => setNormalized(!normalized)}
                >
                    <ArrowUpDown className="mr-2 h-4 w-4" />
                    {normalized ? 'Normalized' : 'Raw'} Scores
                </Button>
            </div>

            <Card>
                <CardHeader>
                    <CardTitle>Centrality Rankings</CardTitle>
                    <CardDescription>
                        All {centralityResults?.length || 0} nodes ranked by betweenness centrality
                    </CardDescription>
                </CardHeader>
                <CardContent>
                    <Table>
                        <TableHeader>
                            <TableRow>
                                <TableHead className="w-20">Rank</TableHead>
                                <TableHead>Node ID</TableHead>
                                <TableHead>Name</TableHead>
                                <TableHead className="text-right">Centrality Score</TableHead>
                            </TableRow>
                        </TableHeader>
                        <TableBody>
                            {centralityResults?.map((result: CentralityResult) => (
                                <TableRow key={result.node_id}>
                                    <TableCell>
                                        {result.rank <= 3 ? (
                                            <Badge variant={result.rank === 1 ? 'default' : 'secondary'}>
                                                <Trophy className="mr-1 h-3 w-3" />
                                                #{result.rank}
                                            </Badge>
                                        ) : (
                                            <span className="text-muted-foreground">#{result.rank}</span>
                                        )}
                                    </TableCell>
                                    <TableCell className="font-mono">{result.node_id}</TableCell>
                                    <TableCell>
                                        {result.properties?.name || '-'}
                                    </TableCell>
                                    <TableCell className="text-right font-mono">
                                        {result.score.toFixed(6)}
                                    </TableCell>
                                </TableRow>
                            ))}
                        </TableBody>
                    </Table>
                </CardContent>
            </Card>

            <Card>
                <CardHeader>
                    <CardTitle>About Betweenness Centrality</CardTitle>
                </CardHeader>
                <CardContent className="space-y-2 text-sm text-muted-foreground">
                    <p>
                        <strong>Betweenness centrality</strong> measures how often a node appears on the
                        shortest paths between other nodes in the network.
                    </p>
                    <p>
                        Nodes with high betweenness centrality act as bridges or brokers in the network,
                        controlling the flow of information or resources between different parts of
                        the network.
                    </p>
                    <p>
                        In the context of work handovers, high-centrality resources are critical
                        connection points that facilitate collaboration between different parts of
                        the organization.
                    </p>
                </CardContent>
            </Card>
        </div>
    );
}
