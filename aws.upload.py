import boto3

# create a connection to AWS S3
s3 = boto3.client("s3")

# uploading the microsoft stock dataset to the trade though time bucket 
s3.upload_file(
    "data/Microsoft_stock.csv",
    "trade-through-time",
    "stocks/Microsoft_stock.csv"
)


print("Uploaded")