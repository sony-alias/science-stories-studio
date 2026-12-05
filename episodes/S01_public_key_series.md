# Series S01: The Lock With a Public Key

Five connected episodes, from Mary, Queen of Scots to quantum computers. Real people carry every idea: no
Alice, Bob or Eve. Requested by the owner on 2026-12-05; replaces the single episode I092.

| Part | Idea | Title | Question it opens with | Question it ends on |
|---|---|---|---|---|
| 1 | I093 | The Secret Someone Had to Carry | How did people keep secrets? | How can two strangers agree a secret in public? |
| 2 | I094 | Easy One Way, Hard the Other | Is there anything easy to do but hard to undo? | A one-way street is useless unless the owner has a way back. |
| 3 | I095 | The Lock With a Public Key | How can the owner get back? | What if a machine could find the clock's rhythm fast? |
| 4 | I096 | The Machine That Hears the Rhythm | What would a quantum computer do? | What do we lock things with now? |
| 5 | I097 | Two Ways Forward | New maths, or new physics? | (closes the circle back to Mary and Phelippes) |

## Threads that run through all five

- **Mary and Phelippes.** Part 1 opens with them. Part 3 asks what Mary could have done with a public lock. Part 5
  ends with them: a lock Phelippes could not open, and a line where his listening would leave marks.
- **The courier.** Gifford (Part 1) and the Enigma key sheets carried by courier (Part 1) are the problem
  public-key cryptography removes (Part 3).
- **Easy one way, hard the other.** Introduced with Jevons's number and Cole's 2^67 − 1 (Part 2), it is the lock
  in Part 3, it is what Shor attacks in Part 4, and Part 5 swaps it for a different hard problem.
- **3233 = 61 × 53.** A hand puzzle in Part 2, the key in Part 3, the clock Shor would listen to in Part 4.
- **The clock.** Remainder arithmetic is introduced in Part 3 as RSA's way back. In Part 4 Shor's whole trick is
  finding how often that same clock repeats. In Part 5 the new locks are built so that no clean repetition exists.
- **The letter A = 65.** Computers store the letter A as 65. In Part 3 the message locked is the letter A.

## Narration conventions for these scripts

- `[pause]` marks a deliberate short silence (about 0.4 s). The kit will get a `self.pause()` helper or a pause
  token so that setups like "Here's the trick. [pause] Multiplying..." land with the right timing (owner's feedback
  on I092).
- Code is spoken in words: `pow(65, 17, 3233)` is said "sixty-five to the power seventeen, modulo 3233", never
  "pow of" (owner's feedback on I092).
- Heteronyms (read, lead, live, wind, close, tear, present, record, row, use as a noun) are avoided or added to
  PRONOUNCE as whole phrases.
- Each part opens with a short "so far" (from Part 2 on) and ends on the next part's question.
- Length: about 6 to 10 minutes each (5,700 words of narration), roughly 40 to 45 minutes in all. The parts can also be joined into one film with
  `scripts/make_episode.py`. This is longer than Settings → Format (2 to 4 minutes); the owner asked for it.

## New pronunciations needed (IPA to be checked by ear)

Suetonius, Babington, Gifford, Balme, Jevons, Lehmer, Golomb, Pomerance, Pollard, Eratosthenes, Frénicle (avoid
saying), Shor, Vandersypen, Chuang, Wiesner, Brassard, Regev, Kyber, Lemp (avoid), Endicott.

## Things the owner should decide

1. **Late-2026 news.** RSA-896 (270 digits) was reported factored in September 2026 by Stephen Weis of Anthropic,
   using GPUs and code ported with Claude, and RSA-270 in November 2026 by Eric Lu of Cognition. Part 3 mentions
   the RSA-896 result, hedged, with Weis's own statement that it does not affect RSA-2048. Note for the owner:
   this video is being made with Claude, the same model, so you may prefer to mention only the size of the record.
2. **The November 2026 RSA-2048 rumour.** An unverified claim that an AI lab had broken RSA-2048 circulated in
   late November 2026. The only page read about it (a secondary blog) says no one has factored RSA-2048 and that
   the published papers were about lattice attacks, with cryptographers calling the cost impractical. It is too
   fresh and unverified for the narration, so the scripts leave it out. Part 5 may need revisiting if the lattice
   papers are confirmed, because they concern the very kind of lock Part 5 recommends.
