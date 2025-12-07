"""
Graph Service
=============
Business logic untuk graph operations
"""

from typing import Dict, Any
from app.models.graph import NetworkGraph
from app.repositories.neo4j_repository import neo4j_repository


class GraphService:
    """Service untuk graph operations"""

    def __init__(self, repository=None):
        """
        Initialize GraphService
        
        Args:
            repository: Neo4j repository instance (default: neo4j_repository)
        """
        self.repository = repository or neo4j_repository

    def get_network_graph(self) -> NetworkGraph:
        """
        Get complete network graph
        
        Returns:
            NetworkGraph object with all nodes and edges
            
        Raises:
            Exception: If unable to retrieve graph data
        """
        try:
            return self.repository.get_graph()
        except Exception as e:
            raise Exception(f"Failed to retrieve network graph: {str(e)}")

    def get_graph_statistics(self) -> Dict[str, Any]:
        """
        Calculate basic graph statistics
        
        Returns:
            Dictionary containing:
                - node_count: Total number of nodes
                - edge_count: Total number of edges
                - density: Graph density (0.0 to 1.0)
                
        Raises:
            Exception: If unable to calculate statistics
        """
        try:
            stats = self.repository.get_graph_statistics()
            
            # Additional calculated metrics
            stats['avg_degree'] = (
                (2 * stats['edge_count'] / stats['node_count'])
                if stats['node_count'] > 0 else 0.0
            )
            stats['avg_degree'] = round(stats['avg_degree'], 2)
            
            return stats
        except Exception as e:
            raise Exception(f"Failed to calculate graph statistics: {str(e)}")

    def get_node_details(self, node_id: str) -> Dict[str, Any]:
        """
        Get detailed information about a specific node
        
        Args:
            node_id: Node ID
            
        Returns:
            Dictionary with node details and neighbors
            
        Raises:
            Exception: If node not found or unable to retrieve details
        """
        try:
            node = self.repository.get_node_by_id(node_id)
            if not node:
                raise ValueError(f"Node with ID {node_id} not found")
            
            neighbors = self.repository.get_neighbors(node_id)
            
            return {
                'node': node.to_dict(),
                'neighbors': [n.to_dict() for n in neighbors],
                'neighbor_count': len(neighbors)
            }
        except ValueError as e:
            raise e
        except Exception as e:
            raise Exception(f"Failed to retrieve node details: {str(e)}")


# Singleton instance
graph_service = GraphService()
