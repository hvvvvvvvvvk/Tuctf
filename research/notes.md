# TUCTF research notes

Sources were read in December 2026. Nothing here was tested against third-party servers.

## Who runs it
TUCTF is run by the University of Tulsa CTF club (Tulsa, Oklahoma), not the University of Alabama.
- https://tuctf.com/ ("run by the University of Tulsa CTF club")
- https://utulsa.edu/student-life/student-organizations/ (Capture the Flag club page)
- https://ctftime.org/event/2173/ (TUCTF 2023, organizer listed as "ascii overflow")

## Format
- Jeopardy style, online, 48 hours, teams up to 5, platform CTFd, flag format `TUCTF{...}`.
- 2023 edition: 1-3 Dec 2023, 763 teams on CTFtime, described as an introductory CTF.
- Categories (2026 page): Cryptography, Forensics, Miscellaneous, Programming, Pwn, Reverse Engineering, Web.
- 2023 page: Web, Forensics, Crypto, RE, Exploit, plus a few unannounced categories.
- 2026 edition runs 4-6 Dec 2026. Its FAQ says writeups, solutions and hints stay private until the CTF ends. This repo covers only finished editions.
- https://tuctf.com/faq/

## 2023 challenge list (ctf42 archive)
Web: Aspiring_Calculator. Pwn: Hidden_Value. Reverse: Electric_Byte, Java_Juggling, Jmpfuscator, Try_Debug_Me.
Crypto: Custom_ECB_Cipher, Keyboard_Cipher, Simple_Cipher, Table_Encryption.
Forensics: Free_Proxy, State_of_the_Git, What_Are_You_Doing_In_My_Swampq.
Misc: A.R.K. 1-4, Bludgeon_the_Booty, CaRLsLabrinth, Cube_2023, Plenty_O_Fish_in_the_Sea, Titular_Treasure_Triangulation.
- https://ctf42.online/ctfs/tu/2023/

## Representative challenges and how they were solved (public writeups)
| Challenge | Category | Idea | Source |
| --- | --- | --- | --- |
| Hidden Value | Pwn | Overflow a buffer (44 bytes) to overwrite a neighbouring variable with 0xdeadbeef | https://kraken-s-hacker-blog.gitbook.io/kraken-s-hacker-blog/ctfs/tuctf-2023 |
| Secret Agent | Misc | Directed weighted graph, shortest path (Dijkstra, networkx); later stage decodes braille | https://meashiri.github.io/ctf-writeups/posts/202312-tuctf/ |
| Silly Registry | Web/Misc | Container registry API with a trivial auth header; list catalog, tags, manifest, download blob, untar | same |
| Toes Out | Misc | JK flip-flop model; pin J high, pulse CLK at each bit position, invert Q to read K (the flag) | same |
| Titular Treasure Triangulation | Programming | Grid lookup puzzle scripted in Python | same |
| State of the Git | Forensics | Flag lives on a branch other than main; inspect all branches/history | https://kashiwaba-yuki.com/ctf-tuctf-2023-en/ |
| What Are You Doing In My Swamp | Forensics | Restore stripped magic number, steghide with a password hinted by the title, then Atbash | same |
| Table Encryption | Crypto | XOR; known XML prologue recovers the key | same |
| Bludgeon the Booty | Misc | 4-wheel combination lock service, brute-forced with concurrent connections | https://kendlbat.dev/blog/2023-12-tuctf/ |
| Hacker Typer | Scripting | Script the web endpoint's word-by-word check | https://kraken-s-hacker-blog.gitbook.io/kraken-s-hacker-blog/ctfs/tuctf-2023 |

## Organizer GitHub org
https://github.com/TUCTF holds only: write-ups-2015, write-ups-2016, Tools, CTFd. Recent challenge files are not published there, so the local challenges in this repo are original re-creations of the categories, not copies.

## Local challenges (this repo)
Each is original code, Python stdlib only, 127.0.0.1 only. `python3 selftest.py` runs every reference solution (all PASS when the repo was built).
