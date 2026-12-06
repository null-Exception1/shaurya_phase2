# emojify

can we get a good one gang


# the site

![alt text](image.png)

interesting first impression

![alt text](image-1.png)

this is the fetch request it's sending

![alt text](image-2.png)

average npm module with 12000 vulnerabilities be like

there's also a secret one

![alt text](image-3.png)

![alt text](image-4.png)

doesn't want to open though

i'm assuming i enter something in the api that gets me to the /flag

![alt text](image-5.png)

![alt text](image-6.png)

getting past the filter, version 3, yet again. sigh.

except - maybe this is just how links work


when you generally do 

domain.com/something/ortheother

you expect all the subpages in that domain to be in the same host right??

but not when you do //

domain.com/something//attacker.com/flag

# the vulnerability

so its as simple as that, we know what to contact (`secret:1337/flag`), and we know the server has to make that call not us

so it's just being covered up with the credentials of it's own family, which is a neat way to think about it

`http://localhost:3000/api?path=//secret:1337/flag?emoji=1`

i mean yeah it's pretty straightforward

# confusion

how is this an SSRF?

well let's look at the definition

![alt text](image-7.png)

meanwhile an XSS is like this

![alt text](image-8.png)

so in this case we contact endpoints we would otherwise be unauthorized to contact ourselves


we're doing the reverse, so instead of when in XSS challenges where the authorized person would come to us, now we're taking control of the authorized person to send a request under their mask.

