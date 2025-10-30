from odoo import http
from odoo.http import request
import json

class PowerBIController(http.Controller):

    @http.route('/powerbi/students', type='http', auth='public', methods=['GET'], csrf=False)
    def get_students(self, **kwargs):
        students = request.env['manage.user.student'].sudo().search([])
        data = []
        for s in students:
            data.append({
                'name': s.name,
                'roll': s.roll,
                'class': s.student_class_id.name if s.student_class_id else '',
                'section': s.section_id.name if s.section_id else '',
                'active_member': s.active_member
            })
        return http.Response(json.dumps(data, indent=2), content_type='application/json')
