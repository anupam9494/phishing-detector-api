import re
from urllib.parse import urlparse

def extract_features(url):
    if not str(url).startswith(('http://', 'https://')):
        url = 'http://' + str(url)
    parsed = urlparse(url)
    domain = parsed.netloc
    path = parsed.path
    
    return {
        'Have_IP': 1 if re.search(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', domain) else 0,
        'Have_At': 1 if '@' in url else 0,
        'URL_Length': len(url),
        'URL_Depth': path.count('/'),
        'Redirection': 1 if url.rfind('//') > 7 else 0,
        'https_Domain': 1 if 'https' in domain else 0,
        'TinyURL': 1 if re.search(r'bit\.ly|goo\.gl|t\.co|tinyurl', url) else 0,
        'Prefix/Suffix': 1 if '-' in domain else 0
    }