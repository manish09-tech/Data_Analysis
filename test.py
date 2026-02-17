def read_large_file(file_path):
    with open(file_path) as f:
        for line in f:
            yield line.strip()

for row in read_large_file("huge.csv"):
    process(row)
