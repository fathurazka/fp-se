'use client';

import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { Card, CardContent, CardDescription, CardHeader, CardTitle, Button } from '@/shared/components/ui';
import { useGraphStatistics, useTopCentralNodes } from '@/features/network';
import { uploadApi } from '@/features/network/api/uploadApi';
import { Activity, Network, TrendingUp, Users, Upload, AlertCircle } from 'lucide-react';

export default function DashboardPage() {
  const router = useRouter();
  const [hasData, setHasData] = useState<boolean | null>(null);
  const { data: stats, isLoading: statsLoading, error: statsError } = useGraphStatistics();
  const { data: topNodes, isLoading: topLoading, error: topError } = useTopCentralNodes(5);

  useEffect(() => {
    uploadApi.getStatus().then(status => {
      setHasData(status.uploaded);
    });
  }, []);

  // Show upload prompt if no data
  if (hasData === false || (statsError && topError)) {
    return (
      <div className="flex h-full items-center justify-center p-8">
        <Card className="max-w-2xl">
          <CardHeader className="text-center">
            <div className="mx-auto mb-4 flex h-16 w-16 items-center justify-center rounded-full bg-primary/10">
              <Upload className="h-8 w-8 text-primary" />
            </div>
            <CardTitle className="text-2xl">No Data Uploaded</CardTitle>
            <CardDescription className="text-base">
              Upload a CSV file to start analyzing your work handover network
            </CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            <p className="text-sm text-muted-foreground text-center">
              Your CSV should contain Case_ID, Resource, and Timestamp columns
            </p>
            <Button
              onClick={() => router.push('/upload')}
              className="w-full"
              size="lg"
            >
              <Upload className="mr-2 h-4 w-4" />
              Upload CSV File
            </Button>
          </CardContent>
        </Card>
      </div>
    );
  }

  if (statsLoading || topLoading || hasData === null) {
    return (
      <div className="flex h-full items-center justify-center">
        <div className="text-center">
          <div className="mb-4 inline-block h-8 w-8 animate-spin rounded-full border-4 border-solid border-current border-r-transparent"></div>
          <p className="text-muted-foreground">Loading...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold">Social Network Mining</h1>
        <p className="text-muted-foreground">
          Network analysis with betweenness centrality calculation
        </p>
      </div>

      {/* Statistics Cards */}
      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Total Nodes</CardTitle>
            <Users className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{stats?.node_count || 0}</div>
            <p className="text-xs text-muted-foreground">Resources in network</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Total Edges</CardTitle>
            <Network className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{stats?.edge_count || 0}</div>
            <p className="text-xs text-muted-foreground">Handover relationships</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Network Density</CardTitle>
            <Activity className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">
              {stats?.density.toFixed(4) || '0.0000'}
            </div>
            <p className="text-xs text-muted-foreground">Connection ratio</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Avg Degree</CardTitle>
            <TrendingUp className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">
              {stats?.avg_degree.toFixed(2) || '0.00'}
            </div>
            <p className="text-xs text-muted-foreground">Connections per node</p>
          </CardContent>
        </Card>
      </div>

      {/* Top Central Nodes */}
      <Card>
        <CardHeader>
          <CardTitle>Top Central Nodes</CardTitle>
          <CardDescription>
            Resources with highest betweenness centrality scores
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            {topNodes?.map((node, index) => (
              <div
                key={node.node_id}
                className="flex items-center justify-between border-b pb-2 last:border-0"
              >
                <div className="flex items-center space-x-4">
                  <div className="flex h-8 w-8 items-center justify-center rounded-full bg-primary text-primary-foreground">
                    {index + 1}
                  </div>
                  <div>
                    <p className="font-medium">
                      {node.properties?.name || `Node ${node.node_id}`}
                    </p>
                    <p className="text-sm text-muted-foreground">
                      ID: {node.node_id}
                    </p>
                  </div>
                </div>
                <div className="text-right">
                  <p className="font-mono text-sm font-semibold">
                    {node.score.toFixed(6)}
                  </p>
                  <p className="text-xs text-muted-foreground">Centrality Score</p>
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* Quick Link */}
      <Card className="cursor-pointer transition-colors hover:bg-accent"
        onClick={() => window.location.href = '/centrality'}>
        <CardHeader>
          <CardTitle>Centrality Analysis</CardTitle>
          <CardDescription>
            Analyze betweenness centrality scores for all nodes
          </CardDescription>
        </CardHeader>
      </Card>
    </div>
  );
}
