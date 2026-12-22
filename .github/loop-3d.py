"""El calendario 3D crece una sola vez (3 s). Lo repite: crece 3 s, se queda 6 s y vuelve a empezar."""
import re
import sys


def loop(match):
    values = match[1].split(';')
    hold = [values[-1]] * (2 * (len(values) - 1))
    return 'values="%s" dur="9s" repeatCount="indefinite"' % ';'.join(values + hold)


path = sys.argv[1]
with open(path) as f:
    svg = f.read()
svg, count = re.subn(r'values="([^"]*)" dur="3s" repeatCount="1"', loop, svg)
with open(path, 'w') as f:
    f.write(svg)
print(count, 'animaciones en bucle')
