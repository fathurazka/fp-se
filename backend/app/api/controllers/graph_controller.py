"""
Graph Controller
================
REST API endpoints untuk graph data
"""

from flask import jsonify, request
from app.api import api_bp
from app.services.graph_service import graph_service
from app.api.schemas.graph_schema import (
    network_graph_schema,
    nodes_schema,
    edges_schema
)
from app.utils.response import success_response, error_response


@api_bp.route('/graph', methods=['GET'])
def get_graph():
    """
    Get complete network graph (nodes + edges)
    
    GET /api/graph
    
    Returns:
        200: Network graph with nodes and edges
        500: Error retrieving graph
    """
    try:
        graph = graph_service.get_network_graph()
        serialized = network_graph_schema.dump(graph)
        
        return success_response(
            data=serialized,
            message=f"Successfully retrieved graph with {len(graph.nodes)} nodes and {len(graph.edges)} edges"
        )
    except Exception as e:
        return error_response(str(e), 500)


@api_bp.route('/graph/nodes', methods=['GET'])
def get_nodes():
    """
    Get all nodes
    
    GET /api/graph/nodes
    
    Returns:
        200: List of all nodes
        500: Error retrieving nodes
    """
    try:
        graph = graph_service.get_network_graph()
        serialized = nodes_schema.dump(graph.nodes, many=True)
        
        return success_response(
            data=serialized,
            message=f"Successfully retrieved {len(graph.nodes)} nodes"
        )
    except Exception as e:
        return error_response(str(e), 500)


@api_bp.route('/graph/edges', methods=['GET'])
def get_edges():
    """
    Get all edges
    
    GET /api/graph/edges
    
    Returns:
        200: List of all edges
        500: Error retrieving edges
    """
    try:
        graph = graph_service.get_network_graph()
        serialized = edges_schema.dump(graph.edges, many=True)
        
        return success_response(
            data=serialized,
            message=f"Successfully retrieved {len(graph.edges)} edges"
        )
    except Exception as e:
        return error_response(str(e), 500)


@api_bp.route('/graph/statistics', methods=['GET'])
def get_graph_statistics():
    """
    Get graph statistics (node count, edge count, density, avg degree)
    
    GET /api/graph/statistics
    
    Returns:
        200: Graph statistics
        500: Error calculating statistics
    """
    try:
        stats = graph_service.get_graph_statistics()
        
        return success_response(
            data=stats,
            message="Successfully calculated graph statistics"
        )
    except Exception as e:
        return error_response(str(e), 500)


@api_bp.route('/graph/node/<string:node_id>', methods=['GET'])
def get_node_details(node_id):
    """
    Get specific node details with neighbors
    
    GET /api/graph/node/<node_id>
    
    Args:
        node_id: Node ID to retrieve
    
    Returns:
        200: Node details with neighbors
        404: Node not found
        500: Error retrieving node
    """
    try:
        node_details = graph_service.get_node_details(node_id)
        
        if not node_details:
            return error_response(f"Node {node_id} not found", 404)
        
        return success_response(
            data=node_details,
            message=f"Successfully retrieved details for node {node_id}"
        )
    except Exception as e:
        return error_response(str(e), 500)
