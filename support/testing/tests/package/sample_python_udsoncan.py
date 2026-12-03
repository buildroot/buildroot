# Based on the upstream Request and Response examples:
# https://udsoncan.readthedocs.io/en/latest/udsoncan/request_response.html

from udsoncan import Request, Response
from udsoncan.services import ECUReset

req = Request(service=ECUReset, subfunction=1, data=b'\x99\x88')
payload = req.get_payload()

assert payload == b'\x11\x01\x99\x88'
req2 = Request.from_payload(payload)
assert req2.service == req.service
assert req2.subfunction == req.subfunction
assert req2.data == req.data

response = Response(service=ECUReset, code=Response.Code.PositiveResponse, data=b'\x11\x22')
payload = response.get_payload()
assert payload == b'\x51\x11\x22'
response2 = Response.from_payload(payload)
assert response2.valid
assert response2.positive
assert response2.service == response.service
assert response2.code == response.code
assert response2.data == response.data
