import sys

if len(sys.argv) != 3:
    raise SystemExit(f'Usage: {sys.argv[0]} ' 'portfile pricefile')
print(sys.argv)
portfile = sys.argv[1]
pricefile = sys.argv[2]
...
print(portfile,pricefile)