import boto3

#connect to AWS S3
s3 = boto3.client("s3")

# get a list of buckets 
response = s3.list_buckets()

# print each bucket name 
for bucket in response["Buckets"]:
    print(bucket["Name"])