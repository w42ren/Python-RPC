import xmlrpc.client

proxy = xmlrpc.client.ServerProxy("http://localhost:8000/")
print(f"response to rpc call to server =  {proxy.add(5, 7)}")  # Output: 12
