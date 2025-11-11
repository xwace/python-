import paramiko
import os
from scp import SCPClient
import datetime
import sys

hostname = '10.10.35.'
username = 'root'
password = '123456'
remote_path = '/userdata/LOGS'

now = datetime.datetime.now()
time_string = now.strftime("%m%d_%H%M%S")
local_path = time_string


if not os.path.exists(local_path):
    os.makedirs(local_path)
    
if len(sys.argv) > 1:
    ip_last_octet = sys.argv[1]
    hostname = hostname + ip_last_octet
else:
    ip_last_octet = input("命令行中提供IP地址的最后一部分作为参数,或现在输入<IP末尾数字>:\n")
    hostname = hostname + ip_last_octet
    
    if not ip_last_octet:
        print("无输入")
        sys.exit(1)

try:  
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(hostname, username=username, password=password, timeout=5)
    print(f"SSH 连接成功 {hostname}")

    with SCPClient(client.get_transport()) as scp:
        print(f"Downloading file: {remote_path} to {local_path}")
        scp.get(remote_path, local_path, recursive=True)

    print("文件下载完成！")

except paramiko.AuthenticationException:
    print("Authentication Error")
except paramiko.SSHException as e:
    print(f"SSH Connecting error{e}")
except FileNotFoundError:
    print(f"Remote path doesnot exit! {remote_path}")
except Exception as e:
    print(f"Error {e}")
finally:

    if 'client' in locals() and client:
        client.close()
    if 'scp' in locals() and scp:
        scp.close()
