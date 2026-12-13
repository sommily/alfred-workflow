import html
import ipaddress
import json
import re
import os
import subprocess
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HOME = 'https://ip111.cn/'
ROUTES = [('国内', HOME), ('国外', 'https://us.ip111.cn/ip.php'),
          ('谷歌', 'https://sspanel.net/ip.php')]


def parse(page):
    for match in re.finditer(r'>([\da-fA-F:.\s]+)<br\s*/?>\s*([^<]*)', page, re.I):
        try:
            address = str(ipaddress.ip_address(match[1].strip()))
        except ValueError:
            continue
        return address, ' '.join(html.unescape(match[2]).split())
    raise ValueError('missing address')


def query(route):
    name, url = route
    cmd = ['/usr/bin/curl', '-q', '-sS', '--max-time', '7', '--max-filesize', '262144',
           '--write-out', '\n%{http_code}']
    if url != HOME:
        cmd.extend(['--referer', HOME])
    env = os.environ.copy()
    proxy = urllib.request.getproxies().get('https')
    if proxy and not urllib.request.proxy_bypass(urllib.parse.urlsplit(url).hostname):
        env['https_proxy'] = proxy
    try:
        result = subprocess.run(cmd + [url], capture_output=True, env=env, check=True)
        body, status = result.stdout.rsplit(b'\n', 1)
        if status != b'200':
            return {'title': f'{name}  ·  查询失败', 'subtitle': 'HTTP ' + status.decode(), 'valid': False}
        address, location = parse(body.decode('utf-8'))
        return {'title': f'{name}  ·  {address}', 'subtitle': (location or '未知归属地') + '    ↩ 复制 IP',
                'arg': address, 'text': {'copy': address, 'largetype': address}}
    except (OSError, subprocess.CalledProcessError):
        reason = '连接失败或超时，请检查网络和系统代理'
    except ValueError:
        reason = '未识别出 IP，请检查网站响应'
    return {'title': f'{name}  ·  查询失败', 'subtitle': reason, 'valid': False}


if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=len(ROUTES)) as pool:
        print(json.dumps({'items': list(pool.map(query, ROUTES))}, ensure_ascii=False))
