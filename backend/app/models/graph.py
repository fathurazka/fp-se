from dataclasses import dataclass
from typing import Optional, List, Dict, Any


@dataclass
class Node:
    """Represents a node in the network graph"""
    id: str
    label: str
    properties: Dict[str, Any]

    def to_dict(self):
        """Convert node to dictionary"""
        return {
            'id': self.id,
            'label': self.label,
            'properties': self.properties
        }


@dataclass
class Edge:
    """Represents an edge/relationship in the network graph"""
    source: str
    target: str
    type: str
    properties: Dict[str, Any]

    def to_dict(self):
        """Convert edge to dictionary"""
        return {
            'source': self.source,
            'target': self.target,
            'type': self.type,
            'properties': self.properties
        }


@dataclass
class NetworkGraph:
    """Represents the complete network graph"""
    nodes: List[Node]
    edges: List[Edge]

    def to_dict(self):
        """Convert network graph to dictionary"""
        return {
            'nodes': [node.to_dict() for node in self.nodes],
            'edges': [edge.to_dict() for edge in self.edges]
        }


@dataclass
class CentralityResult:
    """Represents betweenness centrality result for a node"""
    node_id: str
    score: float
    rank: int
    properties: Optional[Dict[str, Any]] = None

    def to_dict(self):
        """Convert centrality result to dictionary"""
        result = {
            'node_id': self.node_id,
            'score': self.score,
            'rank': self.rank
        }
        if self.properties:
            result['properties'] = self.properties
        return result
