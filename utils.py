import base64

def encode_to_b64(string):
    return base64.b64encode(string.encode("ascii")).decode("ascii")

def decode_from_b64(string):
    return base64.b64decode(string.encode("ascii")).decode("ascii")
