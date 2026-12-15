"""Descobre o retorno local sem imprimir a URL OAuth. Python 3.11+."""
import argparse
import os
from pathlib import Path
import re
import subprocess
import tomllib
from urllib.parse import parse_qs, urlsplit

def descobrir(texto, porta, cliente, escopos, estrito=False):
    for url in re.findall(r'https://[^\s]+', texto):
        u = urlsplit(url)
        if u.netloc not in ('www.facebook.com', 'facebook.com') or not u.path.endswith('/dialog/oauth'):
            continue
        q = parse_qs(u.query)
        if q.get('client_id') != [cliente] or set(q.get('scope', [''])[0].split()) != set(escopos):
            raise SystemExit('App ou permissões diferentes do esperado. Confira a configuração efetiva.')
        r = urlsplit(q['redirect_uri'][0])
        if (r.scheme == 'http' and r.netloc in (f'127.0.0.1:{porta}', f'localhost:{porta}')
                and re.fullmatch(r'/callback(?:/[A-Za-z0-9_-]+)?', r.path)
                and (not estrito or r.hostname == 'localhost') and not r.query and not r.fragment):
            return f'http://localhost:{porta}{r.path}'
    raise SystemExit('Retorno local não reconhecido. Confira a versão do Codex e o app. Nenhum login aberto.')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--entrar', action='store_true', help='Abrir o consentimento no navegador')
    args = parser.parse_args()
    home = Path(os.environ.get('CODEX_HOME') or Path.home()/'.codex')
    with (home/'config.toml').open('rb') as f:
        cfg = tomllib.load(f)['mcp_servers']['meta_ads']
    if cfg['url'] != 'https://mcp.facebook.com/ads':
        raise SystemExit('Confira o endereço oficial do servidor.')
    oauth = cfg['oauth']
    port, app = oauth['callback_port'], oauth['client_id']
    if not (isinstance(port, int) and 1024 <= port <= 65535 and re.fullmatch('[0-9]+',app)):
        raise SystemExit('Use porta local alta e ID numérico em texto.')
    cmd = ['codex','mcp','login','meta_ads','--scopes',','.join(cfg['scopes'])]
    def probe(extra):
        p = subprocess.run(cmd+extra+['--no-browser'],stdin=subprocess.DEVNULL,
                           capture_output=True,text=True,timeout=45)
        return descobrir(p.stdout+'\n'+p.stderr,port,app,cfg['scopes'],bool(extra))
    uri = probe([])
    extra = ['-c', f'mcp_oauth_callback_url="{uri}"', '-c',f'mcp_servers.meta_ads.oauth.callback_url="{uri}"']
    print('Retorno local:',uri,flush=True)
    if args.entrar:
        # O segundo ensaio deve confirmar o host literal, além do caminho.
        if probe(extra) != uri:
            raise SystemExit('A rota mudou. Confira a versão antes de continuar.')
        p = subprocess.run(cmd+extra,capture_output=True,text=True)
        if p.returncode:
            err = p.stdout+p.stderr
            reason = next((k for k in ('invalid_client_metadata','invalid_scope','access_denied','invalid_grant','Address already in use','timeout') if k.lower() in err.lower()),'confira o aviso no navegador e a porta')
            raise SystemExit('Login não concluído: '+reason)
        print('Login concluído. Teste ads_get_ad_accounts em uma nova conversa.')
if __name__ == '__main__':
    main()
