def main():
    myFile = open("datafile.csv", 'r')

    headers = myFile.readline() # List of column headers
    print(headers.strip())

    for line in myFile:
        print(line.strip())

    myFile.close()

if __name__ == '__main__':
    main()
