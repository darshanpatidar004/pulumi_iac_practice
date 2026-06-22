# """An AWS Python Pulumi program"""

# import pulumi
# from pulumi_aws import s3

# # Create an AWS resource (S3 Bucket)
# bucket = s3.Bucket('my-bucket')

# # Export the name of the bucket
# pulumi.export('bucket_name', bucket.id)



import pulumi
import pulumi_aws as aws

# Create an AWS S3 bucket
# Pulumi automatically appends a random suffix to ensure global uniqueness
my_bucket = aws.s3.Bucket("my-hands-on-bucket",
    acl="private",
    tags={
        "Environment": "Dev",
        "Name": "MyPythonPulumiBucket",
    })

# Export the name and domain of the bucket
pulumi.export('bucket_name', my_bucket.id)
pulumi.export('bucket_endpoint', my_bucket.bucket_domain_name)
