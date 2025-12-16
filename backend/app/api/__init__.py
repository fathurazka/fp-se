"""
API Module
==========
REST API Blueprint

Social Network Mining: Betweenness Centrality Calculation

Endpoints:
- File Upload: /api/upload
- Graph Data: /api/graph
- Centrality: /api/centrality
"""

from flask import Blueprint, jsonify

api_bp = Blueprint('api', __name__)


@api_bp.route('/', methods=['GET'])
def api_info():
    """
    API Information

    GET /api/
    """
    return jsonify({
        'success': True,
        'version': '2.0.0',
        'message': 'Social Network Mining API - CSV Upload Edition',
        'description': 'Upload CSV files to analyze work handover networks and calculate betweenness centrality',
        'endpoints': {
            'upload': {
                'POST /api/upload': 'Upload CSV file with Case_ID, Resource, Timestamp columns',
                'GET /api/upload/status': 'Check if graph data is uploaded'
            },
            'graph': {
                'GET /api/graph': 'Get complete network graph (nodes + edges)',
                'GET /api/graph/nodes': 'Get all nodes',
                'GET /api/graph/edges': 'Get all edges',
                'GET /api/graph/statistics': 'Get network statistics (node/edge count, density, avg degree)',
                'GET /api/graph/node/<id>': 'Get specific node details with neighbors'
            },
            'centrality': {
                'POST /api/centrality/betweenness': 'Calculate betweenness centrality for all nodes',
                'GET /api/centrality/betweenness': 'Calculate betweenness centrality for all nodes',
                'GET /api/centrality/top': 'Get top N most central nodes',
                'GET /api/centrality/node/<id>': 'Get centrality score for specific node'
            }
        },
        'documentation': 'See README.md for full documentation'
    })


# Import controllers (must be after blueprint definition)
from app.api.controllers import upload_controller, graph_controller, centrality_controller
