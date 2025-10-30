from odoo import http
from odoo.http import request
import json

class PowerBIController(http.Controller):

    @http.route('/powerbi/dataset/<int:dataset_id>', type='http', auth='user', methods=['GET'], csrf=False)
    def get_dataset(self, dataset_id, **kwargs):
        dataset = request.env['power.bi.dataset'].sudo().browse(dataset_id)
        if not dataset:
            return http.Response(json.dumps({'error': 'Dataset not found'}), status=404)
        return http.Response(json.dumps({
            'name': dataset.name,
            'model': dataset.model_name
        }), status=200, content_type='application/json')
