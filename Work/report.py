# report.py
import csv
import fileparse
import stock
import tableformat

def read_portfolio(filename):
    '''
    Read a stock portfolio file into a list of dictionaries with keys
    name, shares, and price.
    '''
    # portfolio = []
    # with open(filename) as f:
    #     rows = csv.reader(f)
    #     headers = next(rows)

    #     for row in rows:
    #         record = dict(zip(headers, row))
    #         stock = {
    #              'name'   : record['name'],
    #              'shares' : int(record['shares']),
    #              'price'   : float(record['price'])
    #         }
    #         portfolio.append(stock)
    with open(filename) as file:
        portdicts = fileparse.parse_csv(file,select=['name','shares','price'], types=[str,int,float])
    return [stock.Stock(d['name'], d['shares'], d['price']) for d in portdicts]
def read_prices(filename):
    '''
    Read a CSV file of price data into a dict mapping names to prices.
    '''
    # prices = {}
    # with open(filename) as f:
    #     rows = csv.reader(f)
    #     for row in rows:
    #         try:
    #             prices[row[0]] = float(row[1])
    #         except IndexError:
    #             pass
    with open(filename) as file:
        return dict(fileparse.parse_csv(file, has_headers = False, types=[str,float]))

def make_report_data(portfolio, prices):
    '''
    Make a list of (name, shares, price, change) tuples given a portfolio list
    and prices dictionary.
    '''
    rows = []
    for stock in portfolio:
        current_price = prices[stock.name]
        change        = current_price - stock.price
        summary       = (stock.name, stock.shares, current_price, change)
        rows.append(summary)
    return rows

def print_report(reportdata, formatter):
    '''
    Print a nicely formatted table from a list of (name, shares, price, change) tuples.
    '''
    formatter.headings(['Name','Shares','Price','Change'])
    for name, shares, price, change in reportdata:
        rowdata = [ name, str(shares), f'{price:0.2f}', f'{change:0.2f}' ]
        formatter.row(rowdata)

# Read data files and create the report data        


def portfolio_report(portfoliofile, pricefile, fmt='txt'):
    '''
    Make a stock report given portfolio and price data files.
    '''
    # Read data files
    portfolio = read_portfolio(portfoliofile)
    prices = read_prices(pricefile)

    # Create the report data
    report = make_report_data(portfolio, prices)

    # Print it out
    formatter = tableformat.create_formatter(fmt)
    print_report(report, formatter)


def main(args):
    portfolio_report(args[1],args[2],args[3])

if __name__ == '__main__':
    import sys
    args=sys.argv
    main(args)
