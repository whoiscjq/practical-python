# fileparse.py
#
# Exercise 3.3
# fileparse.py
import csv

def parse_csv(rows, select = None, types = None, has_headers = True,  silence_errors=False):
    '''
    Parse a CSV file into a list of records
    '''
    if has_headers is False and  select:
        raise RuntimeError("select argument requires column headers")

    rows = csv.reader(rows)
    # Read the file headers
    if has_headers is True:
        headers = next(rows)

        if select:
            indices = [headers.index(colname) for colname in select]
            headers = select
        else:
            indices = []
    else:
        indices = []



    records = []
    for rownum, row in enumerate(rows):
        if not row:    # Skip rows with no data
            continue
        if indices:
            row = [ row[index] for index in indices ]
        if types:
            try:
                row = [ func(val) for func, val in zip(types,row)]
            except ValueError as e:
                if not silence_errors:
                    print(f"Row {rownum}: Could not convert {row}")
                    print(f"Row {rownum}: {e}")
                continue
        if has_headers is True:
            record = dict(zip(headers, row))
        else:
            record = row
        records.append(record)

    return records

