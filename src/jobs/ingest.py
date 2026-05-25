import subprocess
import sys

HDFS_RAW = "/data/raw"

FILES = [
    ("data/sample/customers.csv", f"{HDFS_RAW}/customers/customers.csv"),
    ("data/sample/products.csv",  f"{HDFS_RAW}/products/products.csv"),
    ("data/sample/orders.csv",    f"{HDFS_RAW}/orders/orders.csv"),
]

def run(cmd):
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"ERROR: {result.stderr.strip()}")
        sys.exit(1)
    return result.stdout.strip()

def hdfs(args):
    return run(["docker", "exec", "namenode", "hdfs", "dfs"] + args)

def main():
    print("Creating HDFS directories...")
    hdfs(["-mkdir", "-p", f"{HDFS_RAW}/customers"])
    hdfs(["-mkdir", "-p", f"{HDFS_RAW}/products"])
    hdfs(["-mkdir", "-p", f"{HDFS_RAW}/orders"])
    print("Directories created.")

    for local_path, hdfs_path in FILES:
        print(f"Uploading {local_path} -> {hdfs_path}")
        run([
            "docker", "cp", local_path, f"namenode:/tmp/{local_path.split('/')[-1]}"
        ])
        hdfs(["-put", "-f", f"/tmp/{local_path.split('/')[-1]}", hdfs_path])
        print(f"  Uploaded successfully.")

    print("\nVerifying HDFS contents...")
    print(hdfs(["-ls", "-R", HDFS_RAW]))
    print("\nIngestion complete!")

if __name__ == "__main__":
    main()