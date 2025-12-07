"""
Centrality Service
==================
Business logic untuk centrality calculations
"""

from typing import List, Dict, Any
import networkx as nx
from app.models.graph import CentralityResult, NetworkGraph
from app.repositories.neo4j_repository import neo4j_repository


class CentralityService:
    """Service untuk betweenness centrality calculations"""

    def __init__(self, repository=None):
        """
        Initialize CentralityService
        
        Args:
            repository: Neo4j repository instance (default: neo4j_repository)
        """
        self.repository = repository or neo4j_repository

    def _build_networkx_graph(self, network_graph: NetworkGraph) -> nx.DiGraph:
        """
        Convert NetworkGraph to NetworkX DiGraph
        
        Args:
            network_graph: NetworkGraph object
            
        Returns:
            NetworkX DiGraph
        """
        G = nx.DiGraph()
        
        # Add nodes
        for node in network_graph.nodes:
            G.add_node(node.id, **node.properties)
        
        # Add edges
        for edge in network_graph.edges:
            G.add_edge(edge.source, edge.target, **edge.properties)
        
        return G

    def calculate_betweenness_centrality(self, normalized: bool = True) -> List[CentralityResult]:
        """
        Calculate betweenness centrality for all nodes
        
        Args:
            normalized: Whether to normalize centrality scores (default: True)
            
        Returns:
            List of CentralityResult objects sorted by score (descending)
            
        Raises:
            Exception: If unable to calculate centrality
        """
        try:
            # Get network graph from repository
            network_graph = self.repository.get_graph()
            
            if not network_graph.nodes:
                return []
            
            # Convert to NetworkX graph
            G = self._build_networkx_graph(network_graph)
            
            # Calculate betweenness centrality
            centrality_scores = nx.betweenness_centrality(G, normalized=normalized)
            
            # Create node_id to properties mapping
            node_properties = {node.id: node.properties for node in network_graph.nodes}
            
            # Convert to CentralityResult objects
            results = []
            for node_id, score in centrality_scores.items():
                result = CentralityResult(
                    node_id=node_id,
                    score=round(score, 6),
                    rank=0,  # Will be set after sorting
                    properties=node_properties.get(node_id, {})
                )
                results.append(result)
            
            # Sort by score (descending) and assign ranks
            results.sort(key=lambda x: x.score, reverse=True)
            for rank, result in enumerate(results, start=1):
                result.rank = rank
            
            return results
            
        except Exception as e:
            raise Exception(f"Failed to calculate betweenness centrality: {str(e)}")

    def get_top_central_nodes(self, top_n: int = 10, normalized: bool = True) -> List[CentralityResult]:
        """
        Get top N most central nodes
        
        Args:
            top_n: Number of top nodes to return (default: 10)
            normalized: Whether to normalize centrality scores (default: True)
            
        Returns:
            List of top N CentralityResult objects
            
        Raises:
            Exception: If unable to calculate centrality
        """
        try:
            all_results = self.calculate_betweenness_centrality(normalized=normalized)
            return all_results[:top_n]
        except Exception as e:
            raise Exception(f"Failed to get top central nodes: {str(e)}")

    def get_node_centrality(self, node_id: str, normalized: bool = True) -> Dict[str, Any]:
        """
        Get centrality score for a specific node
        
        Args:
            node_id: Node ID
            normalized: Whether to normalize centrality score (default: True)
            
        Returns:
            Dictionary with node centrality information
            
        Raises:
            Exception: If node not found or unable to calculate
        """
        try:
            all_results = self.calculate_betweenness_centrality(normalized=normalized)
            
            # Find the specific node
            for result in all_results:
                if result.node_id == node_id:
                    return result.to_dict()
            
            raise ValueError(f"Node with ID {node_id} not found in graph")
            
        except ValueError as e:
            raise e
        except Exception as e:
            raise Exception(f"Failed to get node centrality: {str(e)}")


# Singleton instance
centrality_service = CentralityService()
