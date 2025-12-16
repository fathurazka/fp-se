"""
Graph Builder Service
=====================
Build NetworkX graph from parsed CSV data
"""

import networkx as nx
from typing import List, Tuple, Dict, Any


class GraphBuilder:
    """Build and manage in-memory NetworkX graph"""
    
    @staticmethod
    def build_graph(nodes: List[str], edges: List[Tuple[str, str]]) -> nx.DiGraph:
        """
        Build directed graph from nodes and edges
        
        Args:
            nodes: List of node names (resources)
            edges: List of (source, target) tuples
            
        Returns:
            NetworkX DiGraph
        """
        G = nx.DiGraph()
        
        # Add nodes
        for node in nodes:
            G.add_node(node, name=node)
        
        # Add edges
        for source, target in edges:
            if G.has_edge(source, target):
                # Increment weight if edge already exists
                G[source][target]['weight'] += 1
            else:
                G.add_edge(source, target, weight=1)
        
        return G
    
    @staticmethod
    def get_graph_statistics(G: nx.DiGraph) -> Dict[str, Any]:
        """
        Calculate graph statistics
        
        Returns:
            Dictionary with statistics
        """
        num_nodes = G.number_of_nodes()
        num_edges = G.number_of_edges()
        
    
        # Calculate density for directed graph
        max_edges = num_nodes * (num_nodes - 1) if num_nodes > 1 else 0
        density = num_edges / max_edges if max_edges > 0 else 0.0
        
        # Average degree
        if num_nodes > 0:
            total_degree = sum(dict(G.degree()).values())
            avg_degree = total_degree / num_nodes
        else:
            avg_degree = 0.0
        
        return {
            'node_count': num_nodes,
            'edge_count': num_edges,
            'density': round(density, 4),
            'avg_degree': round(avg_degree, 2)
        }
    
    @staticmethod
    def get_nodes_data(G: nx.DiGraph) -> List[Dict]:
        """Get all nodes with properties"""
        nodes = []
        for node_id in G.nodes():
            node_data = G.nodes[node_id]
            nodes.append({
                'id': node_id,
                'properties': {
                    'name': node_data.get('name', node_id)
                }
            })
        return nodes
    
    @staticmethod
    def get_edges_data(G: nx.DiGraph) -> List[Dict]:
        """Get all edges with properties"""
        edges = []
        for source, target, data in G.edges(data=True):
            edges.append({
                'source': source,
                'target': target,
                'weight': data.get('weight', 1)
            })
        return edges
