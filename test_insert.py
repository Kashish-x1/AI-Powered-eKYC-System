from mysqldb_operations import insert_records

sample = {
    "ID": "TEST123",
    "Name": "Kashish",
    "Father's Name": "ABC",
    "DOB": "2000-01-01",
    "ID Type": "PAN",
    "Embedding": [1,2,3]
}

insert_records(sample)

print("Inserted Successfully")