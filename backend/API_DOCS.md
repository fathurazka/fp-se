Server running at: **http://localhost:5000**

## API Endpoints

### Root Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` |Welcome message & info |
| GET | `/health` | Health check with Neo4j status |
| GET | `/api/` | API documentation |

### Graph Data
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/graph` | Get complete network graph (nodes + edges) |
| GET | `/api/graph/nodes` | Get all Resource nodes |
| GET | `/api/graph/edges` | Get all HANDOVER_TO relationships |
| GET | `/api/graph/statistics` | Get network statistics |
| GET | `/api/graph/node/<id>` | Get node details with neighbors |

### Betweenness Centrality
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET/POST | `/api/centrality/betweenness` | Calculate centrality for all nodes |
| GET | `/api/centrality/top?n=10` | Get top N most central nodes |
| GET | `/api/centrality/node/<id>` | Get centrality score for specific node |

## Usage Examples

### 1. Get Complete Graph

```bash
curl http://localhost:5000/api/graph
```

**Response:**
```json
{
  "success": true,
  "message": "Successfully retrieved graph with 50 nodes and 120 edges",
  "data": {
    "nodes": [
      {
        "id": "0",
        "label": "Resource",
        "properties": { "name": "John Doe", "role": "Engineer" }
      }
    ],
    "edges": [
      {
        "source": "0",
        "target": "1",
        "type": "HANDOVER_TO",
        "properties": {}
      }
    ]
  }
}
```

### 2. Get Graph Statistics

```bash
curl http://localhost:5000/api/graph/statistics
```

**Response:**
```json
{
  "success": true,
  "message": "Successfully calculated graph statistics",
  "data": {
    "node_count": 50,
    "edge_count": 120,
    "density": 0.049,
    "avg_degree": 4.8
  }
}
```

### 3. Calculate Betweenness Centrality

```bash
curl http://localhost:5000/api/centrality/betweenness
```

**Response:**
```json
{
  "success": true,
  "message": "Successfully calculated betweenness centrality for 50 nodes",
  "data": [
    {
      "node_id": "25",
      "score": 0.182456,
      "rank": 1,
      "properties": { "name": "Alice Smith" }
    },
    {
      "node_id": "10",
      "score": 0.156789,
      "rank": 2,
      "properties": { "name": "Bob Johnson" }
    }
  ]
}
```

### 4. Get Top 5 Most Central Nodes

```bash
curl "http://localhost:5000/api/centrality/top?n=5"
```

## Neo4j Graph Schema

This API works with the following Neo4j schema:

- **Node Label**: `Resource` (represents a person in the network)
- **Relationship Type**: `HANDOVER_TO` (represents work handover between people)
- **Graph Type**: Directed graph

Example Cypher query to verify your data:
```cypher
MATCH (n:Resource)-[r:HANDOVER_TO]->(m:Resource)
RETURN n, r, m LIMIT 25
```

## Configuration

### Environment Variables

Edit `.env` file:

```env
# Neo4j Connection
NEO4J_URI=neo4j://127.0.0.1:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=your-password
NEO4J_DATABASE=neo4j

# Flask
FLASK_ENV=development
FLASK_DEBUG=1

# CORS
CORS_ORIGINS=http://localhost:3000,http://localhost:5051
```

## Development

### Project Dependencies

Key dependencies:
- `flask` - Web framework
- `neo4j` - Neo4j database driver
- `networkx` - Graph analysis and centrality calculations
- `marshmallow` - Serialization and validation
- `flask-cors` - CORS support

### Adding New Features

Follow the clean architecture pattern:

1. **Create Model** (Domain Layer) - `app/models/`
2. **Create Repository** (Data Access Layer) - `app/repositories/`
3. **Create Service** (Business Logic Layer) - `app/services/`
4. **Create Schema** (Validation Layer) - `app/api/schemas/`
5. **Create Controller** (Presentation Layer) - `app/api/controllers/`
6. **Import Controller** in `app/api/__init__.py`

## Troubleshooting

### Neo4j Connection Error

```bash
# Verify Neo4j is running
# Check URI, username, and password in .env
# Test connection:
python -c "from app.repositories.neo4j_repository import neo4j_repository; print(neo4j_repository.verify_connection())"
```

### ImportError

```bash
# Ensure virtual environment is activated
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Reinstall dependencies
pip install -r requirements.txt
```

### CORS Error

Edit `config.py` or `.env`:
```python
CORS_ORIGINS=http://localhost:3000,http://localhost:5051
```

## License

MIT License - See LICENSE file for details

---

**Group 6** - Social Network Mining Project
