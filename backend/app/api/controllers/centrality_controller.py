"""
Centrality Controller
=====================
REST API endpoints for centrality calculations (using uploaded CSV)
"""

from flask import request
from app.api import api_bp
from app.api.controllers import upload_controller
from app.services.centrality_service import CentralityService
from app.utils.response import success_response, error_response


@api_bp.route('/centrality/betweenness', methods=['POST', 'GET'])
def calculate_betweenness_centrality():
    """
    Calculate betweenness centrality for all nodes
    
    POST/GET /api/centrality/betweenness
    
    Query Parameters:
        normalized (bool): Whether to normalize scores (default: true)
        
    Returns:
        200: Centrality scores for all nodes
        404: No data uploaded
        500: Calculation error
    """
    try:
        G = upload_controller.get_current_graph()
        
        if G is None:
            return error_response("No graph data uploaded. Please upload a CSV file first.", 404)
        
        # Get normalization parameter
        normalized = request.args.get('normalized', 'true').lower() == 'true'
        
        results = CentralityService.calculate_betweenness_centrality(G, normalized=normalized)
        
        return success_response(
            data=results,
            message=f"Successfully calculated betweenness centrality for {len(results)} nodes"
        )
    except Exception as e:
        return error_response(f"Failed to calculate centrality: {str(e)}", 500)


@api_bp.route('/centrality/top', methods=['GET'])
def get_top_central_nodes():
    """
    Get top N most central nodes
    
    GET /api/centrality/top
    
    Query Parameters:
        n (int): Number of top nodes to return (default: 10)
        normalized (bool): Whether to normalize scores (default: true)
        
    Returns:
        200: Top N central nodes
        404: No data uploaded
        500: Calculation error
    """
    try:
        G = upload_controller.get_current_graph()
        
        if G is None:
            return error_response("No graph data uploaded. Please upload a CSV file first.", 404)
        
        # Get query parameters
        top_n = int(request.args.get('n', 10))
        normalized = request.args.get('normalized', 'true').lower() == 'true'
        
        results = CentralityService.get_top_central_nodes(G, top_n=top_n, normalized=normalized)
        
        return success_response(
            data=results,
            message=f"Successfully retrieved top {len(results)} most central nodes"
        )
    except ValueError as e:
        return error_response(f"Invalid parameter: {str(e)}", 400)
    except Exception as e:
        return error_response(f"Failed to get top nodes: {str(e)}", 500)


@api_bp.route('/centrality/node/<node_id>', methods=['GET'])
def get_node_centrality(node_id):
    """
    Get centrality score for specific node
    
    GET /api/centrality/node/<node_id>
    
    Args:
        node_id: Node ID
        
    Query Parameters:
        normalized (bool): Whether to normalize score (default: true)
        
    Returns:
        200: Node centrality
        404: Node or graph not found
        500: Calculation error
    """
    try:
        G = upload_controller.get_current_graph()
        
        if G is None:
            return error_response("No graph data uploaded. Please upload a CSV file first.", 404)
        
        # Get normalization parameter
        normalized = request.args.get('normalized', 'true').lower() == 'true'
        
        result = CentralityService.get_node_centrality(G, node_id, normalized=normalized)
        
        return success_response(
            data=result,
            message=f"Successfully retrieved centrality for node {node_id}"
        )
    except ValueError as e:
        return error_response(str(e), 404)
    except Exception as e:
        return error_response(f"Failed to get node centrality: {str(e)}", 500)
