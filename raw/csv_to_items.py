import csv
import sys


def main(filepath: str):
    items = set()
    with open(filepath, 'r') as f:
        for row in csv.reader(f, delimiter=',', quotechar='"'):
            updateid = row[10]
            if updateid == 'NULL':
                continue
            items.add(updateid.lower())
    with open(filepath+'_items.txt', 'w') as f:
        for item in items:
            f.write('id:{}\n'.format(item))
    

if __name__ == '__main__':
    for filepath in sys.argv[1:]:
        main(filepath)

