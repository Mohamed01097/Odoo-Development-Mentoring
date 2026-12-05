# from odoo import http


# class Solaf(http.Controller):
#     @http.route('/solaf/solaf', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/solaf/solaf/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('solaf.listing', {
#             'root': '/solaf/solaf',
#             'objects': http.request.env['solaf.solaf'].search([]),
#         })

#     @http.route('/solaf/solaf/objects/<model("solaf.solaf"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('solaf.object', {
#             'object': obj
#         })

