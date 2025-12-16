'use client';

import { useState, useCallback } from 'react';
import { useRouter } from 'next/navigation';
import { useQueryClient } from '@tanstack/react-query';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/shared/components/ui/card';
import { Button } from '@/shared/components/ui/button';
import { Upload, FileText, CheckCircle2, XCircle, Download } from 'lucide-react';
import { uploadApi, type UploadResponse } from '@/features/network/api/uploadApi';

export default function UploadPage() {
    const router = useRouter();
    const queryClient = useQueryClient();
    const [file, setFile] = useState<File | null>(null);
    const [uploading, setUploading] = useState(false);
    const [uploadResult, setUploadResult] = useState<UploadResponse | null>(null);
    const [error, setError] = useState<string | null>(null);
    const [dragActive, setDragActive] = useState(false);

    const handleDrag = useCallback((e: React.DragEvent) => {
        e.preventDefault();
        e.stopPropagation();
        if (e.type === 'dragenter' || e.type === 'dragover') {
            setDragActive(true);
        } else if (e.type === 'dragleave') {
            setDragActive(false);
        }
    }, []);

    const handleDrop = useCallback((e: React.DragEvent) => {
        e.preventDefault();
        e.stopPropagation();
        setDragActive(false);

        if (e.dataTransfer.files && e.dataTransfer.files[0]) {
            const droppedFile = e.dataTransfer.files[0];
            if (droppedFile.name.endsWith('.csv')) {
                setFile(droppedFile);
                setError(null);
            } else {
                setError('Please upload a CSV file');
            }
        }
    }, []);

    const handleFileInput = (e: React.ChangeEvent<HTMLInputElement>) => {
        if (e.target.files && e.target.files[0]) {
            const selectedFile = e.target.files[0];
            if (selectedFile.name.endsWith('.csv')) {
                setFile(selectedFile);
                setError(null);
            } else {
                setError('Please select a CSV file');
            }
        }
    };

    const handleUpload = async () => {
        if (!file) return;

        setUploading(true);
        setError(null);

        try {
            const result = await uploadApi.uploadCSV(file);
            setUploadResult(result);

            // Invalidate queries to refresh data on dashboard/centrality pages
            queryClient.invalidateQueries({ queryKey: ['graphStatistics'] });
            queryClient.invalidateQueries({ queryKey: ['topCentralNodes'] });
            queryClient.invalidateQueries({ queryKey: ['centrality'] }); // For centrality page
        } catch (err: any) {
            setError(err.message || 'Upload failed. Please check your CSV format.');
        } finally {
            setUploading(false);
        }
    };

    const downloadSample = () => {
        const sampleCSV = `Case_ID,Resource,Timestamp
C001,Alice,1-15-24 9:30
C001,Bob,1-15-24 10:45
C001,Charlie,1-15-24 14:20
C002,Bob,1-16-24 8:00
C002,David,1-16-24 11:30
C003,Alice,1-17-24 9:00
C003,Charlie,1-17-24 13:15`;

        const blob = new Blob([sampleCSV], { type: 'text/csv' });
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'sample_handover_data.csv';
        a.click();
        window.URL.revokeObjectURL(url);
    };

    return (
        <div className="space-y-6">
            <div>
                <h1 className="text-3xl font-bold">Upload Data</h1>
                <p className="text-muted-foreground">
                    Upload your CSV file to analyze work handover networks
                </p>
            </div>

            {/* Upload Section */}
            {!uploadResult && (
                <>
                    <Card>
                        <CardHeader>
                            <CardTitle>CSV File Requirements</CardTitle>
                            <CardDescription>
                                Your CSV must have these columns (in any order, extra columns allowed)
                            </CardDescription>
                        </CardHeader>
                        <CardContent className="space-y-4">
                            <div className="grid gap-2 text-sm">
                                <div><strong>Case_ID:</strong> Unique identifier for each work case</div>
                                <div><strong>Resource:</strong> Person/resource name handling the case</div>
                                <div><strong>Timestamp:</strong> Event timestamp (MM-DD-YY hh:mm format)</div>
                            </div>
                            <div className="text-xs text-muted-foreground">
                                Note: Column names are case-insensitive. Columns can be in any order. Extra columns will be ignored.
                            </div>

                            <Button variant="outline" onClick={downloadSample} className="w-full">
                                <Download className="mr-2 h-4 w-4" />
                                Download Sample CSV
                            </Button>
                        </CardContent>
                    </Card>

                    <Card>
                        <CardHeader>
                            <CardTitle>Upload File</CardTitle>
                        </CardHeader>
                        <CardContent className="space-y-4">
                            {/* Drop Zone */}
                            <div
                                className={`border-2 border-dashed rounded-lg p-8 text-center transition-colors ${dragActive
                                    ? 'border-primary bg-primary/5'
                                    : 'border-muted-foreground/25'
                                    }`}
                                onDragEnter={handleDrag}
                                onDragLeave={handleDrag}
                                onDragOver={handleDrag}
                                onDrop={handleDrop}
                            >
                                <Upload className="mx-auto h-12 w-12 text-muted-foreground mb-4" />

                                {file ? (
                                    <div className="space-y-2">
                                        <div className="flex items-center justify-center gap-2 text-primary">
                                            <FileText className="h-5 w-5" />
                                            <span className="font-medium">{file.name}</span>
                                        </div>
                                        <p className="text-sm text-muted-foreground">
                                            {(file.size / 1024).toFixed(2)} KB
                                        </p>
                                    </div>
                                ) : (
                                    <>
                                        <p className="text-lg font-medium mb-2">
                                            Drag and drop your CSV file here
                                        </p>
                                        <p className="text-sm text-muted-foreground mb-4">
                                            or click to browse
                                        </p>
                                    </>
                                )}

                                <input
                                    type="file"
                                    accept=".csv"
                                    onChange={handleFileInput}
                                    className="hidden"
                                    id="file-input"
                                    ref={(input) => {
                                        if (input) {
                                            (window as any).fileInput = input;
                                        }
                                    }}
                                />
                                <Button
                                    variant="outline"
                                    type="button"
                                    onClick={() => document.getElementById('file-input')?.click()}
                                >
                                    Browse Files
                                </Button>
                            </div>

                            {error && (
                                <div className="bg-destructive/15 text-destructive px-4 py-3 rounded-md flex items-center gap-2">
                                    <XCircle className="h-4 w-4" />
                                    <span className="text-sm">{error}</span>
                                </div>
                            )}

                            <Button
                                onClick={handleUpload}
                                disabled={!file || uploading}
                                className="w-full"
                                size="lg"
                            >
                                {uploading ? 'Uploading...' : 'Upload and Process'}
                            </Button>
                        </CardContent>
                    </Card>
                </>
            )}

            {/* Success Result */}
            {uploadResult && (
                <Card className="border-green-500">
                    <CardHeader>
                        <div className="flex items-center gap-2">
                            <CheckCircle2 className="h-6 w-6 text-green-500" />
                            <CardTitle className="text-green-700 dark:text-green-400">
                                Upload Successful!
                            </CardTitle>
                        </div>
                        <CardDescription>
                            Your data has been processed and is ready for analysis
                        </CardDescription>
                    </CardHeader>
                    <CardContent className="space-y-6">
                        {/* Statistics Grid */}
                        <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
                            <Card>
                                <CardHeader className="pb-3">
                                    <CardDescription>Total Cases</CardDescription>
                                    <CardTitle className="text-3xl">
                                        {uploadResult.upload_metadata.total_cases}
                                    </CardTitle>
                                </CardHeader>
                            </Card>
                            <Card>
                                <CardHeader className="pb-3">
                                    <CardDescription>Resources</CardDescription>
                                    <CardTitle className="text-3xl">
                                        {uploadResult.graph_statistics.node_count}
                                    </CardTitle>
                                </CardHeader>
                            </Card>
                            <Card>
                                <CardHeader className="pb-3">
                                    <CardDescription>Handovers</CardDescription>
                                    <CardTitle className="text-3xl">
                                        {uploadResult.graph_statistics.edge_count}
                                    </CardTitle>
                                </CardHeader>
                            </Card>
                            <Card>
                                <CardHeader className="pb-3">
                                    <CardDescription>Density</CardDescription>
                                    <CardTitle className="text-3xl">
                                        {uploadResult.graph_statistics.density.toFixed(3)}
                                    </CardTitle>
                                </CardHeader>
                            </Card>
                        </div>

                        {/* Actions */}
                        <div className="flex gap-4">
                            <Button onClick={() => router.push('/')} className="flex-1">
                                View Dashboard
                            </Button>
                            <Button
                                onClick={() => router.push('/centrality')}
                                variant="outline"
                                className="flex-1"
                            >
                                Analyze Centrality
                            </Button>
                        </div>

                        <Button
                            onClick={() => {
                                setUploadResult(null);
                                setFile(null);
                            }}
                            variant="ghost"
                            className="w-full"
                        >
                            Upload Another File
                        </Button>
                    </CardContent>
                </Card>
            )}
        </div>
    );
}
