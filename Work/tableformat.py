# tableformat.py

class TableFormatter:
    def headings(self, headers):
        '''
        Emit the table headings.
        '''
        raise NotImplementedError()

    def row(self, rowdata):
        '''
        Emit a single row of table data.
        '''
        raise NotImplementedError()

# tableformat.py
...
class TextTableFormatter(TableFormatter):
    '''
    Emit a table in plain-text format
    '''
    def headings(self, headers):
        for h in headers:
            print(f'{h:>10s}', end=' ')
        print()
        print(('-'*10 + ' ')*len(headers))

    def row(self, rowdata):
        for d in rowdata:
            print(f'{d:>10s}', end=' ')
        print()

# tableformat.py
...
class CSVTableFormatter(TableFormatter):
    '''
    Output portfolio data in CSV format.
    '''
    def headings(self, headers):
        print(','.join(headers))

    def row(self, rowdata):
        print(','.join(rowdata))

class HTMLTableFormatter(TableFormatter):
    '''
    Output portfolio data in  format.
    '''
    def headings(self, headers):
        print("<tr>",end="")
        for h in headers:
            print(f'<th>{h}</th>', end='')
        print("</tr>")    

    def row(self, rowdata):
        print("<tr>",end="")
        for h in rowdata:
            print(f'<td>{h}</td>', end='')
        print("</tr>")    

class FormatError(Exception):
    pass

def create_formatter(fmt):
    if fmt == 'txt':
        formatter = TextTableFormatter()
    elif fmt == 'csv':
        formatter = CSVTableFormatter()
    elif fmt == 'html':
        formatter = HTMLTableFormatter()
    else:
        raise FormatError('Unknown table format %s' % fmt)
    return formatter                          

def print_table(portfolio, select=None, formatter=None):
    if select is not None:
        headers = select
    else:
        headers = ['Name','Shares','Price','Change']
    formatter.headings(headers)
    for stock in portfolio:
        row_data= [str(getattr(stock, colname)) for colname in headers]
        formatter.row(row_data)