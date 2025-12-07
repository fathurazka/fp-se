"""
Graph API Schemas
==================
Validation schemas untuk graph endpoints
"""

from marshmallow import Schema, fields


class NodeSchema(Schema):
    """Schema untuk Node"""
    id = fields.Str(required=True)
    label = fields.Str(required=True)
    properties = fields.Dict(required=True)


class EdgeSchema(Schema):
    """Schema untuk Edge"""
    source = fields.Str(required=True)
    target = fields.Str(required=True)
    type = fields.Str(required=True)
    properties = fields.Dict(required=True)


class NetworkGraphSchema(Schema):
    """Schema untuk NetworkGraph"""
    nodes = fields.List(fields.Nested(NodeSchema), required=True)
    edges = fields.List(fields.Nested(EdgeSchema), required=True)


class CentralityResultSchema(Schema):
    """Schema untuk CentralityResult"""
    node_id = fields.Str(required=True)
    score = fields.Float(required=True)
    rank = fields.Int(required=True)
    properties = fields.Dict()


# Schema instances
node_schema = NodeSchema()
nodes_schema = NodeSchema(many=True)
edge_schema = EdgeSchema()
edges_schema = EdgeSchema(many=True)
network_graph_schema = NetworkGraphSchema()
centrality_result_schema = CentralityResultSchema()
centrality_results_schema = CentralityResultSchema(many=True)
