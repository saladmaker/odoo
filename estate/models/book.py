from odoo import models, fields

class BookModel(models.Model):
    _name = "library.book.model"
    _description = "an library book"

    name = fields.Char(string= 'Title', required = True)
    author_name = fields.Char(string= "the author's name", required = True)
    pages = fields.Integer(string="number of pages", default = 100)
    is_read = fields.Boolean(string = " Read?" , default = False)
    description = fields.Text(help = 'a summary of the book')