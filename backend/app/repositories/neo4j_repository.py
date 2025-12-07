"""
Neo4j Repository
================
Data access layer untuk Neo4j database
"""

from typing import List, Optional, Dict, Any
from neo4j import GraphDatabase, Driver
from neo4j.exceptions import ServiceUnavailable, AuthError
from config import get_config
from app.models.graph import Node, Edge, NetworkGraph


class Neo4jRepository:
    """Repository untuk operasi Neo4j database"""

    def __init__(self):
        """Initialize Neo4j connection"""
        self._driver: Optional[Driver] = None
        self._config = get_config()
        self._connect()

    def _connect(self):
        """Establish connection to Neo4j"""
        try:
            self._driver = GraphDatabase.driver(
                self._config.NEO4J_URI,
                auth=(self._config.NEO4J_USERNAME, self._config.NEO4J_PASSWORD)
            )
            # Verify connectivity
            self._driver.verify_connectivity()
            print(f"✓ Connected to Neo4j at {self._config.NEO4J_URI}")
        except AuthError as e:
            print(f"✗ Neo4j authentication failed: {e}")
            raise
        except ServiceUnavailable as e:
            print(f"✗ Neo4j service unavailable: {e}")
            raise
        except Exception as e:
            print(f"✗ Failed to connect to Neo4j: {e}")
            raise

    def close(self):
        """Close Neo4j connection"""
        if self._driver:
            self._driver.close()
            print("✓ Neo4j connection closed")

    def verify_connection(self) -> bool:
        """Verify Neo4j connection is active"""
        try:
            if self._driver:
                self._driver.verify_connectivity()
                return True
            return False
        except Exception:
            return False

    def get_all_nodes(self) -> List[Node]:
        """
        Retrieve all Resource nodes from Neo4j
        
        Returns:
            List of Node objects
        """
        with self._driver.session(database=self._config.NEO4J_DATABASE) as session:
            result = session.run(
                """
                MATCH (n:Resource)
                RETURN id(n) as node_id, n
                """
            )
            
            nodes = []
            for record in result:
                node_data = dict(record['n'])
                node = Node(
                    id=str(record['node_id']),
                    label='Resource',
                    properties=node_data
                )
                nodes.append(node)
            
            return nodes

    def get_all_edges(self) -> List[Edge]:
        """
        Retrieve all HANDOVER_TO relationships from Neo4j
        
        Returns:
            List of Edge objects
        """
        with self._driver.session(database=self._config.NEO4J_DATABASE) as session:
            result = session.run(
                """
                MATCH (source:Resource)-[r:HANDOVER_TO]->(target:Resource)
                RETURN id(source) as source_id, id(target) as target_id, r
                """
            )
            
            edges = []
            for record in result:
                rel_data = dict(record['r']) if record['r'] else {}
                edge = Edge(
                    source=str(record['source_id']),
                    target=str(record['target_id']),
                    type='HANDOVER_TO',
                    properties=rel_data
                )
                edges.append(edge)
            
            return edges

    def get_graph(self) -> NetworkGraph:
        """
        Get complete network graph with all nodes and edges
        
        Returns:
            NetworkGraph object containing all nodes and edges
        """
        nodes = self.get_all_nodes()
        edges = self.get_all_edges()
        
        return NetworkGraph(nodes=nodes, edges=edges)

    def get_node_by_id(self, node_id: str) -> Optional[Node]:
        """
        Get specific node by ID
        
        Args:
            node_id: Node ID
            
        Returns:
            Node object or None if not found
        """
        with self._driver.session(database=self._config.NEO4J_DATABASE) as session:
            result = session.run(
                """
                MATCH (n:Resource)
                WHERE id(n) = $node_id
                RETURN id(n) as node_id, n
                """,
                node_id=int(node_id)
            )
            
            record = result.single()
            if record:
                node_data = dict(record['n'])
                return Node(
                    id=str(record['node_id']),
                    label='Resource',
                    properties=node_data
                )
            return None

    def get_neighbors(self, node_id: str) -> List[Node]:
        """
        Get neighboring nodes (both incoming and outgoing)
        
        Args:
            node_id: Node ID
            
        Returns:
            List of neighboring Node objects
        """
        with self._driver.session(database=self._config.NEO4J_DATABASE) as session:
            result = session.run(
                """
                MATCH (n:Resource)-[:HANDOVER_TO]-(neighbor:Resource)
                WHERE id(n) = $node_id
                RETURN DISTINCT id(neighbor) as node_id, neighbor
                """,
                node_id=int(node_id)
            )
            
            neighbors = []
            for record in result:
                node_data = dict(record['neighbor'])
                neighbor = Node(
                    id=str(record['node_id']),
                    label='Resource',
                    properties=node_data
                )
                neighbors.append(neighbor)
            
            return neighbors

    def get_graph_statistics(self) -> Dict[str, Any]:
        """
        Get basic graph statistics
        
        Returns:
            Dictionary with node count, edge count, and other stats
        """
        with self._driver.session(database=self._config.NEO4J_DATABASE) as session:
            result = session.run(
                """
                MATCH (n:Resource)
                OPTIONAL MATCH (n)-[r:HANDOVER_TO]->()
                RETURN count(DISTINCT n) as node_count, count(r) as edge_count
                """
            )
            
            record = result.single()
            node_count = record['node_count']
            edge_count = record['edge_count']
            
            # Calculate density for directed graph
            density = 0.0
            if node_count > 1:
                max_edges = node_count * (node_count - 1)
                density = edge_count / max_edges if max_edges > 0 else 0.0
            
            return {
                'node_count': node_count,
                'edge_count': edge_count,
                'density': round(density, 4)
            }


# Singleton instance
neo4j_repository = Neo4jRepository()
