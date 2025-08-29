import optparse
from socket import *
import threading

#declare the 10 ports and 5 hosts other than the targets, as well as create an empty thread
ports = [20, 21, 22, 23, 25, 53, 80, 110, 443, 1024]
hosts = ["blank.com", "blank.com", "blank.com", "blank.org", "blank.com"]

def connScan(tgtHost, tgtPort):
    try:
        # Scan all the ports plus the target port only for the target host
        # creating a socket
        scan = socket(AF_INET, SOCK_STREAM)
        #connecting to target host and port with an indicator of success or failure
        status = scan.connect_ex((tgtHost, tgtPort))
        #printing if port is open if connection indicator is success
        if status ==0:
            print('[+]%d/tcp open'% tgtPort) 
            #creating a sending garbage string over socket
            scan.send('Garbage Garbage Garbage\r\n'.encode('utf-8'))
        else:
            #printing the port is closed if the connection comes back as a failure 
            print('[-]%d/tcp closed'% tgtPort)
        
        for tgtPort in ports:
            # Creating socket
            scan = socket(AF_INET, SOCK_STREAM)

            # Connecting to target host and port with an error indicator to know if it succeeded or failed
            status = scan.connect_ex((tgtHost, tgtPort))
        
            # If it succeeded, print which port is open and send a garbage string through it
            if status ==0:
                print('[+]%d/tcp open'% tgtPort) 
                scan.send('Garbage Garbage Garbage\r\n'.encode('utf-8'))
            else:
                print('[-]%d/tcp closed'% tgtPort)
        
        # Scan all ports for 5 other hostnames
        for tgtHost in hosts:
            print("[+] Scan results for: " + tgtHost)
            for tgtPort in ports:
                # Creating socket
                scan = socket(AF_INET, SOCK_STREAM)

                # Connecting to target host and port with an error indicator to know if it succeeded or failed
                status = scan.connect_ex((tgtHost, tgtPort))
        
                # If it succeeded, print which port is open and send a garbage string through it
                if status ==0:
                    print('[+]%d/tcp open'% tgtPort) 
                    scan.send('Garbage Garbage Garbage\r\n'.encode('utf-8'))
                else:
                    print('[-]%d/tcp closed'% tgtPort)
        
        # Print Garbage string
        results = scan.recv(1024)
        print('[+] ' + str(results))
        
        # close the socket
        scan.close()

    except:
        print('Failed to Connect')

def portScan(tgtHost, tgtPorts):
    try:
        tgtIP = gethostbyname(tgtHost)
    except:
        print("[-] Cannot resolve '%s': Unknown host" %tgtHost)
        return
    try:
        tgtName = gethostbyaddr(tgtIP)
        print('\n[+] Scan Results for: ' + tgtName[0])
    except:
        print('\n[+] Scan Results for: ' + tgtIP)
    setdefaulttimeout(1)
    for tgtPort in tgtPorts:
        print('Scanning port ' + tgtPort)
        # thread the scan so that you run connScan for each host on a separate thread
        t = threading.Thread(target=connScan, args=(tgtHost, int(tgtPort)))
        t.start()
        t.join()

def main():
    parser = optparse.OptionParser("usage%prog "+ "-H <target host> -p <target port>")
    parser.add_option('-H', dest='tgtHost', type='string', help='specify target host')
    parser.add_option('-p', dest='tgtPort', type='string', help='specify target port[s] separated by comma')
    (options, args) = parser.parse_args()
    tgtHost = options.tgtHost
    tgtPorts = str(options.tgtPort).split(', ')
    if (tgtHost == None) | (tgtPorts[0] == None):
        print('[-] You must specify a target host and port[s].')
        exit(0)
    portScan(tgtHost, tgtPorts)

if __name__ == '__main__':
    main()
