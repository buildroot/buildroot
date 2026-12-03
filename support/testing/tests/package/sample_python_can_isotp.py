# Example adapted from https://can-isotp.readthedocs.io/en/latest/isotp/examples.html#defining-custom-rxfn-and-txfn

from collections import deque

import isotp


queue_a = deque()
queue_b = deque()


def rx_a(timeout):
    return queue_a.popleft() if queue_a else None


def rx_b(timeout):
    return queue_b.popleft() if queue_b else None


stack_a = isotp.TransportLayer(
    rxfn=rx_a,
    txfn=queue_b.append,
    address=isotp.Address(
        isotp.AddressingMode.Normal_29bits,
        txid=0x123456,
        rxid=0xabcdef,
    ),
)

stack_b = isotp.TransportLayer(
    rxfn=rx_b,
    txfn=queue_a.append,
    address=isotp.Address(
        isotp.AddressingMode.Normal_29bits,
        txid=0xabcdef,
        rxid=0x123456,
    ),
)


payload = bytes([0, 1, 2, 3])
stack_a.send(payload)

stack_a.process()
stack_b.process()

assert stack_b.available()
assert stack_b.recv() == payload
