"""
Graph Controller
================
REST API endpoints untuk graph operations
"""

from flask import jsonify
from app.api import api_bp
from app.services.graph_service import graph_service
from app.api.schemas.graph_schema import network_graph_schema, nodes_schema, edges_schema
from app.utils.response import success_response, error_response


@api_bp.route('/graph', methods=['GET'])
def get_graph():
    """
    Get complete network graph
    ---
    GET /api/graph
    
    Returns:
        JSON response with nodes and edges
    """
    try:
        network_graph = graph_service.get_network_graph()
        data = network_graph_schema.dump(network_graph)
        
        return success_response(
            data=data,
            message=f"Successfully retrieved graph with {len(network_graph.nodes)} nodes and {len(network_graph.edges)} edges"
        )
    except Exception as e:
        return error_response(
            message="Failed to retrieve network graph",
            errors=str(e),
            status_code=500
        )


@api_bp.route('/graph/nodes', methods=['GET'])
def get_nodes():
    """
    Get all nodes
    ---
    GET /api/graph/nodes
    
    Returns:
        JSON response with all nodes
    """
    try:
        network_graph = graph_service.get_network_graph()
        data = nodes_schema.dump(network_graph.nodes)
        
        return success_response(
            data=data,
            message=f"Successfully retrieved {len(network_graph.nodes)} nodes"
        )
    except Exception as e:
        return error_response(
            message="Failed to retrieve nodes",
            errors=str(e),
            status_code=500
        )


@api_bp.route('/graph/edges', methods=['GET'])
def get_edges():
    """
    Get all edges
    ---
    GET /api/graph/edges
    
    Returns:
        JSON response with all edges
    """
    try:
        network_graph = graph_service.get_network_graph()
        data = edges_schema.dump(network_graph.edges)
        
        return success_response(
            data=data,
            message=f"Successfully retrieved {len(network_graph.edges)} edges"
        )
    except Exception as e:
        return error_response(
            message="Failed to retrieve edges",
            errors=str(e),
            status_code=500
        )


@api_bp.route('/graph/statistics', methods=['GET'])
def get_statistics():
    """
    Get graph statistics
    ---
    GET /api/graph/statistics
    
    Returns:
        JSON response with graph statistics
    """
    try:
        stats = graph_service.get_graph_statistics()
        
        return success_response(
            data=stats,
            message="Successfully calculated graph statistics"
        )
    except Exception as e:
        return error_response(
            message="Failed to calculate statistics",
            errors=str(e),
            status_code=500
        )


@api_bp.route('/graph/node/<node_id>', methods=['GET'])
def get_node_details(node_id):
    """
    Get node details with neighbors
    ---
    GET /api/graph/node/<node_id>
    
    Args:
        node_id: Node ID
        
    Returns:
        JSON response with node details
    """
    try:
        details = graph_service.get_node_details(node_id)
        
        return success_response(
            data=details,
            message=f"Successfully retrieved details for node {node_id}"
        )
    except ValueError as e:
        return error_response(
            message=str(e),
            status_code=404
        )
    except Exception as e:
        return error_response(
            message="Failed to retrieve node details",
            errors=str(e),
            status_code=500
        )
