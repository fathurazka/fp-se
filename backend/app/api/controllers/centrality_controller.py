"""
Centrality Controller
=====================
REST API endpoints untuk centrality calculations
"""

from flask import request
from app.api import api_bp
from app.services.centrality_service import centrality_service
from app.api.schemas.graph_schema import centrality_results_schema, centrality_result_schema
from app.utils.response import success_response, error_response


@api_bp.route('/centrality/betweenness', methods=['POST', 'GET'])
def calculate_betweenness_centrality():
    """
    Calculate betweenness centrality for all nodes
    ---
    POST/GET /api/centrality/betweenness
    
    Query Parameters:
        normalized (bool): Whether to normalize scores (default: true)
        
    Returns:
        JSON response with centrality scores for all nodes
    """
    try:
        # Get normalization parameter
        normalized = request.args.get('normalized', 'true').lower() == 'true'
        
        results = centrality_service.calculate_betweenness_centrality(normalized=normalized)
        data = centrality_results_schema.dump(results)
        
        return success_response(
            data=data,
            message=f"Successfully calculated betweenness centrality for {len(results)} nodes"
        )
    except Exception as e:
        return error_response(
            message="Failed to calculate betweenness centrality",
            errors=str(e),
            status_code=500
        )


@api_bp.route('/centrality/top', methods=['GET'])
def get_top_central_nodes():
    """
    Get top N most central nodes
    ---
    GET /api/centrality/top
    
    Query Parameters:
        n (int): Number of top nodes to return (default: 10)
        normalized (bool): Whether to normalize scores (default: true)
        
    Returns:
        JSON response with top N central nodes
    """
    try:
        # Get query parameters
        top_n = int(request.args.get('n', 10))
        normalized = request.args.get('normalized', 'true').lower() == 'true'
        
        results = centrality_service.get_top_central_nodes(top_n=top_n, normalized=normalized)
        data = centrality_results_schema.dump(results)
        
        return success_response(
            data=data,
            message=f"Successfully retrieved top {len(results)} most central nodes"
        )
    except ValueError as e:
        return error_response(
            message="Invalid parameter value",
            errors=str(e),
            status_code=400
        )
    except Exception as e:
        return error_response(
            message="Failed to get top central nodes",
            errors=str(e),
            status_code=500
        )


@api_bp.route('/centrality/node/<node_id>', methods=['GET'])
def get_node_centrality(node_id):
    """
    Get centrality score for specific node
    ---
    GET /api/centrality/node/<node_id>
    
    Args:
        node_id: Node ID
        
    Query Parameters:
        normalized (bool): Whether to normalize score (default: true)
        
    Returns:
        JSON response with node centrality
    """
    try:
        # Get normalization parameter
        normalized = request.args.get('normalized', 'true').lower() == 'true'
        
        result = centrality_service.get_node_centrality(node_id, normalized=normalized)
        
        return success_response(
            data=result,
            message=f"Successfully retrieved centrality for node {node_id}"
        )
    except ValueError as e:
        return error_response(
            message=str(e),
            status_code=404
        )
    except Exception as e:
        return error_response(
            message="Failed to get node centrality",
            errors=str(e),
            status_code=500
        )
