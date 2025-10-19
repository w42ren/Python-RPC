import xmlrpc.client

class LoggingTransport(xmlrpc.client.Transport):
    def send_content(self, connection, request_body):
        print("----- XML-RPC Request -----")
        print(request_body.decode("utf-8") if isinstance(request_body, bytes) else request_body)
        print("----------------------------")
        super().send_content(connection, request_body)

    def parse_response(self, response):
        data = response.read()
        print("----- XML-RPC Response -----")
        print(data.decode("utf-8"))
        print("-----------------------------")
        response = xmlrpc.client.BytesIO(data)
        return super().parse_response(response)

# Use the custom transport
transport = LoggingTransport()
proxy = xmlrpc.client.ServerProxy("http://localhost:8000/", transport=transport)

result = proxy.add(5, 7)
print("Result:", result)
