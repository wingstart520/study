import configparser
import requests


def load_config():
    # 读取配置文件
    cfg = configparser.ConfigParser()
    cfg.read('config.ini', encoding='utf-8')
    return {
        'api_key': cfg.get('llm', 'api_key'),
        'base_url': cfg.get('llm', 'base_url'),
        'model_name': cfg.get('llm', 'model_name'),
        'temperature': float(cfg['llm']['temperature']) if cfg['llm']['temperature'].strip() else 0.7,
    }


def chat(prompt, cfg):
    # 调用OpenAI兼容接口
    url = cfg['base_url'].rstrip('/') + '/chat/completions'
    headers = {
        'Authorization': f'Bearer {cfg["api_key"]}',
        'Content-Type': 'application/json',
    }
    payload = {
        'model': cfg['model_name'],
        'temperature': cfg['temperature'],
        'messages': [{'role': 'user', 'content': prompt}],
    }
    resp = requests.post(url, headers=headers, json=payload, timeout=60)
    resp.raise_for_status()
    return resp.json()['choices'][0]['message']['content']


if __name__ == '__main__':
    cfg = load_config()
    prompt = input('请输入提示词: ')
    try:
        print(chat(prompt, cfg))
    except Exception as e:
        print(f'请求失败: {e}')
