from extract import extract_all


data = extract_all()


for table, records in data.items():

    print(
        table,
        ":",
        len(records),
        "records"
    )