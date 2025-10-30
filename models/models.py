from odoo import models, fields, api
import requests
import json

class PowerBIDataset(models.Model):
    _name = 'power.bi.dataset'
    _description = 'Power BI Dataset'

    name = fields.Char(string="Dataset Name", required=True)
    group_id = fields.Char(string="Workspace ID")
    dataset_id = fields.Char(string="Dataset ID")
    active = fields.Boolean(default=True)
    model_name = fields.Char(string="Odoo Model", required=True)
    description = fields.Text()
    access_token = fields.Text(string="Power BI Access Token")

    def send_to_powerbi(self):
        """Send Odoo model data to Power BI as a dataset table"""
        for record in self:
            model = self.env[record.model_name]
            data = model.search([]).read()
            if not data:
                continue

            api_url = f"https://api.powerbi.com/v1.0/myorg/groups/{record.group_id}/datasets/{record.dataset_id}/tables/OdooData/rows"

            headers = {
                'Content-Type': 'application/json',
                'Authorization': f'Bearer {record.access_token}'
            }

            payload = {"rows": data}
            response = requests.post(api_url, headers=headers, data=json.dumps(payload))
            if response.status_code == 200:
                return {'effect': {'fadeout': 'slow', 'message': 'Data sent to Power BI successfully!'}}
            else:
                raise ValueError(f"Power BI Error: {response.text}")




from odoo import models, fields

class PowerBIDashboard(models.Model):
    _name = 'power.bi.dashboard'
    _description = 'Power BI Embedded Dashboard'

    name = fields.Char(string="Dashboard Name", required=True)
    embed_url = fields.Char(string="Embed URL", required=True)
    group_id = fields.Char(string="Workspace ID")
    report_id = fields.Char(string="Report ID")
    access_token = fields.Text(string="Access Token")
