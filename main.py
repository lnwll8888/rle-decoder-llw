import os, re

PAIR = re.compile(rb'([a-z])([0-9]+)').findall

def main():
    inp = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(inp):
        if not name.endswith('.in'):
            continue
        with open(os.path.join(inp, name), 'rb') as f:
            data = f.read()
        decoded = b''.join(letter * int(count) for letter, count in PAIR(data))
        with open(os.path.join(out, name[:-3] + '.out'), 'wb') as f:
            f.write(decoded)

if __name__ == '__main__':
    main()
