"""
Graph Controller
================
REST API endpoints for graph data (using uploaded CSV)
"""

from flask import jsonify
from app.api import api_bp
from app.api.controllers.upload_controller import get_current_graph
from app.services.graph_builder import GraphBuilder
from app.utils.response import success_response, error_response


@api_bp.route('/graph', methods=['GET'])
def get_graph():
    """
    Get complete network graph (nodes + edges)
    
    GET /api/graph
    
    Returns:
        200: Network graph with nodes and edges
        404: No data uploaded
        500: Error retrieving graph
    """
    try:
        G = upload_controller.get_current_graph()
        
        if G is None:
            return error_response("No graph data uploaded. Please upload a CSV file first.", 404)
        
        nodes = GraphBuilder.get_nodes_data(G)
        edges = GraphBuilder.get_edges_data(G)
        
        return success_response(
            data={
                'nodes': nodes,
                'edges': edges
            },
            message=f"Successfully retrieved graph with {len(nodes)} nodes and {len(edges)} edges"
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
        404: No data uploaded
        500: Error retrieving nodes
    """
    try:
        G = upload_controller.get_current_graph()
        
        if G is None:
            return error_response("No graph data uploaded. Please upload a CSV file first.", 404)
        
        nodes = GraphBuilder.get_nodes_data(G)
        
        return success_response(
            data=nodes,
            message=f"Successfully retrieved {len(nodes)} nodes"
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
        404: No data uploaded  
        500: Error retrieving edges
    """
    try:
        G = upload_controller.get_current_graph()
        
        if G is None:
            return error_response("No graph data uploaded. Please upload a CSV file first.", 404)
        
        edges = GraphBuilder.get_edges_data(G)
        
        return success_response(
            data=edges,
            message=f"Successfully retrieved {len(edges)} edges"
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
        404: No data uploaded
        500: Error calculating statistics
    """
    try:
        G = upload_controller.get_current_graph()
        
        if G is None:
            return error_response("No graph data uploaded. Please upload a CSV file first.", 404)
        
        stats = GraphBuilder.get_graph_statistics(G)
        
        return success_response(
            data=stats,
            message="Successfully calculated graph statistics"
        )
    except Exception as e:
        return error_response(str(e), 500)
