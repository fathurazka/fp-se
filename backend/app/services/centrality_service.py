"""
Centrality Service
==================
Calculate betweenness centrality for graph nodes
"""

import networkx as nx
from typing import List, Dict, Any


class CentralityService:
    """Calculate centrality metrics for NetworkX graph"""
    
    @staticmethod
    def calculate_betweenness_centrality(G: nx.DiGraph, normalized: bool = True) -> List[Dict[str, Any]]:
        """
        Calculate betweenness centrality for all nodes
        
        Args:
            G: NetworkX DiGraph
            normalized: If True, normalize scores to 0-1 range
            
        Returns:
            List of dicts with node_id, score, rank, properties
        """
        if G.number_of_nodes() == 0:
            return []
        
        # Calculate centrality
        centrality_scores = nx.betweenness_centrality(G, normalized=normalized)
        
        # Convert to list of results
        results = []
        for node_id, score in centrality_scores.items():
            node_data = G.nodes[node_id]
            results.append({
                'node_id': node_id,
                'score': score,
                'properties': {
                    'name'  : node_data.get('name', node_id)
                }
            })
        
        # Sort by score descending
        results.sort(key=lambda x: x['score'], reverse=True)
        
        # Add ranks
        for rank, result in enumerate(results, start=1):
            result['rank'] = rank
        
        return results
    
    @staticmethod
    def get_top_central_nodes(G: nx.DiGraph, top_n: int = 10, normalized: bool = True) -> List[Dict[str, Any]]:
        """
        Get top N most central nodes
        
        Args:
            G: NetworkX DiGraph
            top_n: Number of top nodes to return
            normalized: If True, normalize scores
            
        Returns:
            List of top N central nodes
        """
        all_results = CentralityService.calculate_betweenness_centrality(G, normalized)
        return all_results[:top_n]
    
    @staticmethod
    def get_node_centrality(G: nx.DiGraph, node_id: str, normalized: bool = True) -> Dict[str, Any]:
        """
        Get centrality score for specific node
        
        Args:
            G: NetworkX DiGraph
            node_id: Node identifier
            normalized: If True, normalize score
            
        Returns:
            Dict with node centrality info
            
        Raises:
            ValueError: If node not found
        """
        if node_id not in G.nodes:
            raise ValueError(f"Node '{node_id}' not found in graph")
        
        all_results = CentralityService.calculate_betweenness_centrality(G, normalized)
        
        for result in all_results:
            if result['node_id'] == node_id:
                return result
        
        # Should not reach here
        raise ValueError(f"Node '{node_id}' not found in centrality results")


# Create singleton instance
centrality_service = CentralityService()
