import boto3
import json

session = boto3.Session(profile_name="own-v1", region_name="ap-south-1")
ec2 = session.client("ec2")
response = ec2.describe_instances()

instance_list = []

for reservation in response["Reservations"]:
    for instance in reservation["Instances"]:

        instance_id = instance.get("InstanceId")
        private_ip = instance.get("PrivateIpAddress")
        public_ip = instance.get("PublicIpAddress")
        state = instance.get("State").get("Name")

        environment = "unknown"
        if "Tags" in instance:
            for tag in instance["Tags"]:
                if tag["Key"] == "Environment":
                    environment = tag["Value"]

        instance_info = {
            "instance_id" : instance_id,
            "private_ip" : private_ip,
            "public_ip" : public_ip,
            "state" : state,
            "environment" : environment
        }

        instance_list.append(instance_info)
    
with open("ec2_details.json", "w") as f:
    json.dump(instance_list, f, indent=4)