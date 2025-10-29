from odoo import http

class HelloWorldController(http.Controller):
    @http.route('/hello', auth='public')
    def hello(self, **kw):

        return "<h1>Hello, dHI hddddd ffffffffffffffffffHI  ddOdoo!</h1>"
