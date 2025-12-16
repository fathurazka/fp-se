"""
File Upload Controller
======================
Handle CSV file uploads and graph building
"""

from flask import request, session
from app.api import api_bp
from app.services.csv_parser import CSVParser
from app.services.graph_builder import GraphBuilder
from app.utils.response import success_response, error_response
import uuid


# In-memory storage for graphs (session-based)
# Key: session_id, Value: NetworkX DiGraph
GRAPH_STORE = {}


@api_bp.route('/upload', methods=['POST'])
def upload_csv():
    """
    Upload CSV file and build graph
    
    POST /api/upload
    
    Form Data:
        file: CSV file (required)
        
    Returns:
        200: Upload successful with metadata
        400: Validation error or missing file
        500: Processing error
    """
    try:
        # Check if file is in request
        if 'file' not in request.files:
            return error_response("No file provided", 400)
        
        file = request.files['file']
        
        if file.filename == '':
            return error_response("No file selected", 400)
        
        if not file.filename.endswith('.csv'):
            return error_response("File must be a CSV file", 400)
        
        # Read file content
        file_content = file.read()
        
        # Parse CSV
        try:
            nodes, edges, metadata = CSVParser.parse_csv(file_content)
        except ValueError as e:
            return error_response(f"CSV validation error: {str(e)}", 400)
        except Exception as e:
            return error_response(f"CSV parsing error: {str(e)}", 500)
        
        # Build graph
        G = GraphBuilder.build_graph(nodes, edges)
        
        # Generate or get session ID
        if 'graph_id' not in session:
            session['graph_id'] = str(uuid.uuid4())
        
        graph_id = session['graph_id']
        
        # Store graph
        GRAPH_STORE[graph_id] = G
        
        # Get graph statistics
        stats = GraphBuilder.get_graph_statistics(G)
        
        # Combine metadata
        response_data = {
            'graph_id': graph_id,
            'upload_metadata': metadata,
            'graph_statistics': stats,
            'filename': file.filename
        }
        
        return success_response(
            data=response_data,
            message=f"Successfully uploaded and processed {file.filename}"
        )
        
    except Exception as e:
        return error_response(f"Upload failed: {str(e)}", 500)


@api_bp.route('/upload/status', methods=['GET'])
def get_upload_status():
    """
    Check if graph data is uploaded
    
    GET /api/upload/status
    
    Returns:
        200: Status information
    """
    graph_id = session.get('graph_id')
    
    if graph_id and graph_id in GRAPH_STORE:
        G = GRAPH_STORE[graph_id]
        stats = GraphBuilder.get_graph_statistics(G)
        
        return success_response(
            data={
                'uploaded': True,
                'graph_id': graph_id,
                'statistics': stats
            },
            message="Graph data is available"
        )
    else:
        return success_response(
            data={'uploaded': False},
            message="No graph data uploaded"
        )


def get_current_graph():
    """
    Helper function to get current graph from session
    
    Returns:
        NetworkX DiGraph or None
    """
    graph_id = session.get('graph_id')
    if graph_id and graph_id in GRAPH_STORE:
        return GRAPH_STORE[graph_id]
    return None
