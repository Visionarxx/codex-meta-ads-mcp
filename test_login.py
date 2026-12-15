import unittest
from urllib.parse import urlencode
from importlib import import_module
descobrir = import_module("skills.conectar-meta-ads.scripts.login").descobrir

class Retorno(unittest.TestCase):
    def verificar(self, host='127.0.0.1', path='/callback/abc', strict=False, app='123'):
        query = urlencode(dict(client_id=app,scope='ads_read ads_mcp_management',
            redirect_uri=f'http://{host}:18465{path}'))
        return descobrir('https://www.facebook.com/v27.0/dialog/oauth?'+query,
            18465,'123',['ads_mcp_management','ads_read'],strict)

    def test_local(self):
        self.assertEqual(self.verificar(),'http://localhost:18465/callback/abc')
        self.assertEqual(self.verificar('localhost',strict=True),self.verificar())

    def test_recusa(self):
        for opts in [dict(host='example.org'),dict(path='/callback?code=abc'),
                     dict(app='321'),dict(strict=True),dict(path='/callback/../abc')]:
            with self.subTest(opts=opts),self.assertRaises(SystemExit):
                self.verificar(**opts)

if __name__ == '__main__':
    unittest.main()
