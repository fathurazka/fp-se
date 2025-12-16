"""
CSV Parser Service
==================
Parse CSV file and extract graph data
"""

import pandas as pd
from datetime import datetime
from typing import List, Tuple, Dict
import io


class CSVParser:
    """Parse CSV file to extract nodes and edges for graph construction"""
    
    REQUIRED_COLUMNS = ['Case_ID', 'Resource', 'Timestamp']
    
    @staticmethod
    def parse_timestamp(timestamp_str: str) -> datetime:
        """
        Parse timestamp with flexible format: MM-DD-YY hh:mm or M-D-YY h:mm
        
        Args:
            timestamp_str: String in format "MM-DD-YY hh:mm" or variations
            
        Returns:
            datetime object
        """
        # Try common formats
        formats = [
            '%m-%d-%y %H:%M',   # 01-15-24 09:30
            '%m-%d-%y %I:%M',   # 01-15-24 9:30 (12-hour)
            '%m/%d/%y %H:%M',   # 01/15/24 09:30
            '%m/%d/%y %I:%M',   # 01/15/24 9:30
        ]
        
        for fmt in formats:
            try:
                return datetime.strptime(timestamp_str.strip(), fmt)
            except ValueError:
                continue
        
        # If all fail, raise error
        raise ValueError(f"Could not parse timestamp: {timestamp_str}")
    
    @staticmethod
    def validate_csv(df: pd.DataFrame) -> Tuple[bool, str]:
        """
        Validate CSV has required columns (order doesn't matter, extra columns allowed)
        
        Returns:
            (is_valid, error_message)
        """
        # Check for required columns (case-insensitive)
        df_columns_lower = [col.lower().strip() for col in df.columns]
        required_columns_lower = [col.lower() for col in CSVParser.REQUIRED_COLUMNS]
        
        missing_cols = []
        for req_col in CSVParser.REQUIRED_COLUMNS:
            if req_col.lower() not in df_columns_lower:
                missing_cols.append(req_col)
        
        if missing_cols:
            return False, f"Missing required columns: {', '.join(missing_cols)}. Your CSV can have extra columns, but must include: Case_ID, Resource, Timestamp"
        
        if df.empty:
            return False, "CSV file is empty"
        
        # Find actual column names (case-insensitive match)
        actual_cols = {}
        for req_col in CSVParser.REQUIRED_COLUMNS:
            for actual_col in df.columns:
                if actual_col.lower().strip() == req_col.lower():
                    actual_cols[req_col] = actual_col
                    break
        
        # Validate required columns have data
        if df[actual_cols['Resource']].isna().any():
            return False, "Resource column contains empty values"
            
        if df[actual_cols['Case_ID']].isna().any():
            return False, "Case_ID column contains empty values"
        
        return True, ""
    
    @staticmethod
    def parse_csv(file_content: bytes) -> Tuple[List[str], List[Tuple[str, str]], Dict]:
        """
        Parse CSV and extract nodes and edges (handles any column order and extra columns)
        
        Args:
            file_content: CSV file content as bytes
            
        Returns:
            (nodes, edges, metadata)
            - nodes: List of unique resource names
            - edges: List of (source, target) tuples
            - metadata: Dict with statistics
        """
        # Read CSV
        df = pd.read_csv(io.BytesIO(file_content))
        
        # Validate
        is_valid, error_msg = CSVParser.validate_csv(df)
        if not is_valid:
            raise ValueError(error_msg)
        
        # Find actual column names (case-insensitive)
        actual_cols = {}
        for req_col in CSVParser.REQUIRED_COLUMNS:
            for actual_col in df.columns:
                if actual_col.lower().strip() == req_col.lower():
                    actual_cols[req_col] = actual_col
                    break
        
        # Extract only required columns
        df_subset = df[[actual_cols['Case_ID'], actual_cols['Resource'], actual_cols['Timestamp']]].copy()
        df_subset.columns = ['Case_ID', 'Resource', 'Timestamp']  # Standardize names
        
        # Parse timestamps
        try:
            df_subset['parsed_timestamp'] = df_subset['Timestamp'].apply(CSVParser.parse_timestamp)
        except Exception as e:
            raise ValueError(f"Error parsing timestamps: {str(e)}")
        
        # Sort by Case_ID and Timestamp
        df_subset = df_subset.sort_values(['Case_ID', 'parsed_timestamp'])
        
        # Extract nodes (unique resources)
        nodes = df_subset['Resource'].unique().tolist()
        
        # Extract edges (sequential handovers within each case)
        edges = []
        edge_counts = {}  # Track multiple edges between same nodes
        
        for case_id, group in df_subset.groupby('Case_ID'):
            resources = group['Resource'].tolist()
            
            # Create sequential edges: r1 -> r2 -> r3
            for i in range(len(resources) - 1):
                source = resources[i]
                target = resources[i + 1]
                
                # Skip self-loops
                if source != target:
                    edge = (source, target)
                    edges.append(edge)
                    
                    # Count edge occurrences
                    edge_counts[edge] = edge_counts.get(edge, 0) + 1
        
        # Get unique edges
        unique_edges = list(set(edges))
        
        # Metadata
        metadata = {
            'total_cases': df_subset['Case_ID'].nunique(),
            'total_events': len(df_subset),
            'total_nodes': len(nodes),
            'total_edges': len(unique_edges),
            'total_handovers': len(edges),  # Including duplicates
            'date_range': {
                'start': df_subset['parsed_timestamp'].min().strftime('%Y-%m-%d %H:%M'),
                'end': df_subset['parsed_timestamp'].max().strftime('%Y-%m-%d %H:%M')
            }
        }
        
        return nodes, unique_edges, metadata
