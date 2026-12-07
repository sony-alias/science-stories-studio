# I095 The Lock With a Public Key, Part 3: YouTube details

Video: https://github.com/sony-alias/science-stories-studio/blob/video/I095-20261207/I095_public_lock.mp4
Thumbnail: https://github.com/sony-alias/science-stories-studio/blob/video/I095-20261207/I095_thumb.png
Length 9:32 · 1920×1080, 30 fps · loudness −16 LUFS · narration check passed (73 of 73 lines)
Short: https://github.com/sony-alias/science-stories-studio/blob/video/I095-20261207/I095_short.mp4 (0:41 · 1080×1920 · narration check passed, 6 of 6 lines)

## Title (74 characters, the limit is 100)

The Lock With a Public Key: How RSA Works, Explained With a Clock (Part 3)

Shorter options:
- RSA Explained With a Clock: Rivest's Sleepless Night
- How a Public Lock Works: 65 → 2790 → 65

## Description (copy everything between the lines)

---
In 1976 Whitfield Diffie and Martin Hellman described a new kind of lock: one that anyone could snap shut, but only one person could open. They had the idea, but not the mechanism. At M.I.T., Ron Rivest and Adi Shamir proposed scheme after scheme, and Leonard Adleman broke more than forty of them. Then, in April 1977, after a Passover evening at a student's house, Rivest went home and could not sleep. By morning he had the core of the idea.

This video follows that story through clock arithmetic, from a fifteen-hour clock where every number's powers run in a cycle, to the real lock: two primes, 61 and 53, a clock of 3233, a public key of 17 and a private key of 2753. We lock the letter A, stored as 65, watch it land on 2790, and bring it home again with fifteen laps of the clock and one step more. It also covers why nobody else can work out the private key, Martin Gardner's 1977 challenge and the 600 volunteers who opened it in 1994, Clifford Cocks's secret discovery of the same idea at GCHQ in 1973, and how big today's keys are.

Try it yourself: Python's pow command raises a number to a power on a clock. Ask it for pow(65, 17, 3233) and you get 2790; ask for pow(2790, 2753, 3233) and 65 comes back. Then make keys from two primes of your own, and see how big the primes must be before your friends can't split the clock.

This is Part 3 of 5 in The Lock With a Public Key. Story after Simon Singh, The Code Book (1999). Sources: the ACM A. M. Turing Award pages for Whitfield Diffie and Martin Hellman; Martin Gardner, "Mathematical Games", Scientific American (August 1977); "The Internet Chronicles, Part 9: RSA and Prime Numbers", Heidelberg Laureate Forum blog; D. Pengelley, "How did Fermat discover his theorem?" (2025); Leonhard Euler, Theoremata arithmetica nova methodo demonstrata (1763); C. Pomerance, "A Tale of Two Sieves", Notices of the AMS (1996); Bruce Schneier, "The Secret Story of Non-Secret Encryption" (1998); GCHQ, James Ellis; UC San Diego, "New record set for cryptographic challenge" (2020); Wikipedia, "The Magic Words are Squeamish Ossifrage" and "RSA numbers".

The silhouettes are stylised, not likenesses; the 61 × 53 key is a small teaching example, far smaller than any real key; the 617-digit number and the map of volunteers' computers are illustrations.

Ideas, Figured Out: the people behind the ideas. New explainers on mathematics, physics, engineering and art.

#cryptography #rsa #mathematics #computerscience
---

## Chapters (optional: paste at the end of the description if you want chapter markers)

0:00 The Lock With a Public Key, Part 3
0:05 So far
0:25 Diffie's long search
1:01 A new kind of lock
1:32 More than forty broken locks
2:06 Clock arithmetic
3:40 Rivest's lock
5:24 Why it stays locked
6:03 Forty quadrillion years
7:00 The secret twist
7:33 How big is the clock today?
8:18 Try it yourself
8:52 Next: the machine that hears the rhythm

## Source links (for your records or a pinned comment; not in the description)

- https://amturing.acm.org/award_recipient/diffie_8371646
- https://amturing.acm.org/award_recipient/hellman_4055781
- https://scilogs.spektrum.de/hlf/the-internet-chronicles-part-9-of-12-rsa-and-prime-numbers/
- https://www.livinginternet.com/i/is_crypt_pkc_inv.htm
- https://www2.math.upenn.edu/~kazdan/210S19/Notes/crypto/Gardner-RSA-1977.pdf
- https://arxiv.org/html/2502.11165v1
- https://britannica.com/science/Fermats-theorem
- https://ar5iv.arxiv.org/html/1203.1993
- https://en.wikipedia.org/wiki/The_Magic_Words_are_Squeamish_Ossifrage
- https://en.wikipedia.org/wiki/RSA_numbers
- https://math.dartmouth.edu/~carlp/PDF/paper109.pdf
- https://www.schneier.com/essays/archives/1998/04/the_secret_story_of.html
- https://www.gchq.gov.uk/person/james-ellis
- https://cse.ucsd.edu/about/news/new-record-set-cryptographic-challenge
- https://saweis.net/posts/rsa-896.html (the September 2026 record; named only by size in the video)

## Tags (about 371 characters, the limit is 500)

RSA, RSA encryption, public key cryptography, Ron Rivest, Adi Shamir, Leonard Adleman, Whitfield Diffie, Martin Hellman, Clifford Cocks, GCHQ, clock arithmetic, modular arithmetic, Fermat's little theorem, Euler, prime numbers, factoring, Martin Gardner, squeamish ossifrage, cryptography history, how encryption works, The Code Book, Python project, science story, Manim

## Settings

- Category: Education
- Language: English · Caption language: English
- Audience: No, it's not made for kids
- Altered or synthetic content: No. The narration is a synthetic voice, but it doesn't depict a real person saying something, and the visuals are animations and diagrams, so YouTube's disclosure rule shouldn't apply. Check YouTube's current wording when you upload.
- Subtitles: the narration lines are in episodes/I095_script.md. You can paste them and use YouTube's auto-sync, or keep the burnt-in subtitles alone.
- Playlist: a new playlist for the series, "The Lock With a Public Key" (Part 2 is I094; Parts 1, 4 and 5 are still to come), and Mathematics.
- Licence: Standard YouTube Licence
- End screen: link Part 2, I094 Easy One Way, Hard the Other (the one-way street this lock is built on); once Part 4 is out, link Part 4 instead.

## Pinned comment (optional)

Challenge: make your own RSA keys from two primes between 100 and 200, with e = 17. Lock the number 65 and post your public numbers (n and the locked number). Can anyone else here open it?

## Short

Upload the full video first, then the Short, so the Short can link to it.

- Title (42 characters): A Lock Anyone Can Close, Only One Can Open
- Description:

  ---
  In 1976, two researchers described a lock that anyone can snap shut but only one person can open, and nobody had published a way to build it. In April 1977, after a Passover dinner, Ron Rivest couldn't sleep; by morning he had the idea, and it worked like a clock. How does the owner, and only the owner, get the message back? The full story is in "The Lock With a Public Key, Part 3" on the channel.

  Ideas, Figured Out: the people behind the ideas. New explainers on mathematics, physics, engineering and art.

  #cryptography #rsa #mathematics #shorts
  ---

- Related video: The Lock With a Public Key: How RSA Works, Explained With a Clock (Part 3)
- Pinned comment: Before you watch the full video: if anyone can lock a letter with your lock, what stops them opening it too?
- Instagram Reel caption: In 1976 two researchers imagined a lock anyone can snap shut but only one person can open. Nobody had published a way to build it. In April 1977, after a Passover dinner, Ron Rivest couldn't sleep, and by morning he had it. How does only the owner get the message back? Full story on our YouTube channel, Ideas, Figured Out. #cryptography #rsa #mathematics #science
