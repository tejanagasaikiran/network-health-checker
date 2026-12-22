import socket, sys, time

def resolve(host):
    try: return socket.gethostbyname(host)
    except OSError: return None

def check_port(host, port, timeout=3):
    started=time.time()
    try:
        with socket.create_connection((host,port),timeout=timeout): pass
        return {"host":host,"port":port,"reachable":True,"latency_ms":round((time.time()-started)*1000,1)}
    except OSError as exc:
        return {"host":host,"port":port,"reachable":False,"error":str(exc)}

def report(host, port):
    ip=resolve(host)
    return {"host":host,"resolved_ip":ip,"dns_ok":ip is not None,"tcp":check_port(host,port) if ip else None}

if __name__=="__main__":
    if len(sys.argv)!=3: raise SystemExit("Usage: python3 checker.py <host> <port>")
    print(report(sys.argv[1], int(sys.argv[2])))
