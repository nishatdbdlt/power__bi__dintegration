from odoo import models, fields

class Student(models.Model):
    _name = "manage.user.student"
    _description = "Student"

    name = fields.Char(string="Student Name", required=True)
    roll = fields.Integer(string="Roll Number")
    student_class_id = fields.Many2one('edu.class', string="Class")
    section_id = fields.Many2one('edu.section', string="Section")
    active_member = fields.Boolean(string="Active Member", default=True)

from odoo import models, fields

class EduClass(models.Model):
    _name = "edu.class"
    _description = "Class"

    name = fields.Char(string="Class Name", required=True)

class EduSection(models.Model):
    _name = "edu.section"
    _description = "Section"

    name = fields.Char(string="Section Name", required=True)
    class_id = fields.Many2one('edu.class', string="Class")
