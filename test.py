import requests

message = 'Hello Socialist Campus Net from Python!'
files = {'file': ('message.txt', message.encode('utf-8'))}

response = requests.post('http://127.0.0.1:5001/api/v0/add', files=files)
result = response.json()

print(f"IPFS hash (CID): {result['Hash']}")

# Retrieve the data back from IPFS
get_response = requests.post('http://127.0.0.1:5001/api/v0/cat', params={'arg': result['Hash']})
print("Retrieved:", get_response.content.decode('utf-8'))
