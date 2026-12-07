# pcost.py

import csv
import stock
import fileparse
def portfolio_cost(filename):
    '''
    Computes the total cost (shares*price) of a portfolio file
    '''

    with open(filename) as f:
        portdicts = fileparse.parse_csv(f,select=['name','shares','price'], types=[str,int,float])
        stocks = [stock.Stock(d['name'], d['shares'], d['price']) for d in portdicts]

    return sum([s.cost() for s in stocks])


def main(args):
    cost = portfolio_cost(args[1])
    print('Total cost:', cost)

if __name__ == '__main__':
    import sys
    args=sys.argv
    main(args)
# 
# if len(sys.argv) == 2:
#     filename = sys.argv[1]
# else:
#     filename = input('Enter a filename:')

# cost = portfolio_cost(filename)
# print('Total cost:', cost)
