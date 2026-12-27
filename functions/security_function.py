print("-------------SECURITY ASSESSMENT----------------")
def display_target(ip_addr,port):
    print("Ip address: ",ip_addr)
    print("port: ",port)

def check_failed_attempt(attempts,threshold):
    if(attempts > threshold):
        print("WARNING: failed attempts exceeded the threshold")
    else:
        print("STATUS: failed attempts are within the threshold")

threshold = 10
ip = input("Enter Ip: ")
port = int(input("Enter port: "))

attempts = int(input("Enter attack attempts: "))

display_target(ip,port)
check_failed_attempt(attempts,threshold)
