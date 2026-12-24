# I008 v2 The Wind Tunnel in a Bicycle Shop: Malayalam version

Owner's request (2026-12-24). Scene `WindTunnelV2ML` in `episodes/I008_wind_tunnel_v2_ml.py`, which imports the
English v2 episode (`episodes/I008_wind_tunnel_v2.py`, unchanged) and swaps in Malayalam narration and on-screen text.
The facts, sources and fact check are those of the English script (`episodes/I008_script.md`); nothing was added.

- **Voice (v2, owner's request):** ElevenLabs `eleven_v3`, library voice "Aadhira - Calm, Engaging Storyteller"
  (`I49vHoYJqfW4Cd49rhna`, Malayalam), generated through the ElevenLabs connector one chapter per request (12
  requests, about 4,300 credits) and cut into the 55 beats at the gaps between words, using ElevenLabs' own word
  timings (every chapter came back with exactly the words sent). The clips and timings are in `kit/narration_cache`
  (gitignored, manifest `el_I008_ml.json`); the 12 source MP3s and their word timings are stored on the video branch.
  `cue()` uses the word timings to land picture changes on the right sentence. The first draft's offline Piper
  `ml_IN-meera-medium` voice is still available with `ML_TTS=piper`.
- **Type:** Noto Serif Malayalam (Ubuntu package `fonts-noto-core`) for every Malayalam word on screen; numbers,
  units and formulas stay in LaTeX. Labels are set larger than the English ones so the Malayalam stays legible.
- **Pacing:** Malayalam speech runs about 45 % longer than the English, so the silence between
  beats is 1.1 s (1.3 s after a year) instead of the English 1.75 s; the English 135-145 WPM target doesn't carry
  over to Malayalam words.
- **Cues:** each Malayalam beat keeps the English beat's sentence count, so `cue()` times a picture change from the
  same opening sentences of the Malayalam clip.
- **Translation:** by Claude, for the owner's review. Loanwords kept where Malayalam science writing usually keeps
  them: ലിഫ്റ്റ് (lift), ആസ്പെക്റ്റ് റേഷ്യോ (aspect ratio), വിൻഡ് ടണൽ (wind tunnel); സ്ഥിരാങ്കം for the constant and
  ലിഫ്റ്റ് ഗുണാങ്കം for the lift coefficient. The 1908 Century quotation on screen is our translation and labelled as one.

## Result

ElevenLabs version (v2): 11:35 (55 Malayalam beats; narration check 55 of 55 in order, run through the ElevenLabs
clips; motion QA 0 failures; last line ends at 11:22, then a 13.4 s end-screen tail; 145 Malayalam caption cues).
Video branch `video/I008-20261224-ml-v2`. The Piper draft (11:23) stays on `video/I008-20261224-ml`. Thumbnail
`WindTunnelV2MLThumb` (hook മൂന്നിൽ രണ്ടും കാണാനില്ല). Music: default at -46 LUFS. No Malayalam Short.

## Narration (Malayalam, with the English beat it replaces)

1. ഇതാ ഒരു ഗ്ലൈഡർ, ചിറകിന്റെ ഒരറ്റം മുതൽ മറ്റേ അറ്റം വരെ ഇരുപത്തിരണ്ട് അടി, ഒരു മണൽക്കുന്നിൽ പട്ടം പോലെ പറക്കുന്നു. സ്വന്തം ഭാരവും ഒരു പൈലറ്റിനെയും ഉയർത്താൻ, ലഭ്യമായ ഏറ്റവും മികച്ച കണക്കുകൾ വെച്ചാണ് ഇത് രൂപകൽപ്പന ചെയ്തത്.
   *(Here's a glider, twenty-two feet from tip to tip, flying as a kite on a sand dune. It was designed with the best published numbers to lift itself and a pilot.)*
2. ആ കണക്കുകൾ പ്രകാരം, മണിക്കൂറിൽ പതിനഞ്ച് മൈൽ വേഗമുള്ള കാറ്റ് ഇരുനൂറ്റമ്പത് പൗണ്ട് താങ്ങി നിർത്തണം. പക്ഷേ ആ കാറ്റിൽ, സ്വന്തം നൂറ് പൗണ്ട് പോലും അത് കഷ്ടിച്ചേ ഉയർത്തിയുള്ളൂ.
   *(By those numbers, a fifteen mile an hour wind should hold up two hundred and fifty pounds. In that wind, it could barely lift its own hundred.)*
3. ശ്രദ്ധാലുക്കളായ രണ്ട് നിർമ്മാതാക്കൾ, ലഭ്യമായ ഏറ്റവും നല്ല കണക്കുകൾ. പിന്നെ ആ ലിഫ്റ്റ് എവിടെപ്പോയി?
   *(Two careful builders, the best numbers available. So where did the lift go?)*
4. ഒഹായോയിലെ ഡേറ്റണിൽ നിന്നുള്ള രണ്ട് സൈക്കിൾ നിർമ്മാതാക്കളുടേതായിരുന്നു ആ ഗ്ലൈഡർ. പറക്കും യന്ത്രങ്ങൾ രൂപകൽപ്പന ചെയ്തിരുന്ന എല്ലാവരും ഉപയോഗിച്ച അതേ പട്ടികകൾ വെച്ചാണ് വിൽബർ റൈറ്റും ഓർവിൽ റൈറ്റും അത് നിർമ്മിച്ചത്.
   *(The glider belonged to two bicycle makers from Dayton, Ohio. Wilbur and Orville Wright had built it from the same tables every designer of flying machines used.)*
5. ആ തെറ്റ് കണ്ടെത്താൻ അവർക്ക് വേണ്ടിവന്നത് ഒരൊറ്റ ശരത്കാലവും, ഏകദേശം ആറടി നീളമുള്ള ഒരു മരപ്പെട്ടിയും മാത്രം.
   *(Finding the mistake took them a single autumn, and a wooden box about six feet long.)*
6. ആയിരത്തി തൊള്ളായിരത്തി ഒന്നിലെ വേനൽക്കാലം, നോർത്ത് കരോലിന തീരത്തെ കിൽ ഡെവിൾ ഹിൽസിൽ. സ്ഥിരമായ കാറ്റും മൃദുവായ മണലും തേടിയാണ് സഹോദരന്മാർ അവിടെ എത്തിയത്.
   *(This was the summer of 1901, at Kill Devil Hills, on the North Carolina coast. The brothers came for the steady wind and the soft sand.)*
7. ഇത് ആദ്യത്തെ നിരാശയായിരുന്നില്ല. ആയിരത്തി തൊള്ളായിരത്തിലെ അവരുടെ ഗ്ലൈഡറും കണക്കുകൂട്ടിയതിലും കുറവേ ഉയർന്നിരുന്നുള്ളൂ, അത് മിക്കവാറും ഒരു പട്ടമായാണ് അവർ പറത്തിയത്.
   *(It wasn't the first disappointment. Their 1900 glider had also lifted less than their sums promised, and they'd flown it mostly as a kite.)*
8. ആയിരത്തി തൊള്ളായിരത്തി ഒന്നിൽ അവർ ചിറക് വലുതാക്കി, ഓട്ടോ ലിലിയെന്താളിന്റേതു പോലെ, പന്ത്രണ്ടിൽ ഒന്ന് എന്ന കണക്കിൽ കൂടുതൽ വളവും നൽകി. മണൽക്കുന്നുകളിൽ വെച്ച് അവർ അത് പതിനെട്ടിൽ ഒന്ന് എന്നതിലേക്ക് പരത്തി.
   *(In 1901 they made the wing bigger and gave it a deeper curve, about one in twelve, like Otto Lilienthal's. On the dunes, they flattened it back toward one in eighteen.)*
9. എന്നിട്ടും, കണക്കുകൂട്ടിയതിന്റെ ഏകദേശം മൂന്നിലൊന്ന് മാത്രമേ അത് ഉയർത്തിയുള്ളൂ.
   *(It still lifted only about a third of what they'd calculated.)*
10. ആയിരം വർഷത്തിനുള്ളിൽ മനുഷ്യൻ പറക്കില്ലെന്ന് തന്റെ സഹോദരൻ പറഞ്ഞത്, വർഷങ്ങൾക്കു ശേഷം ഓർവിൽ ഓർത്തെടുത്തു.
   *(Years later, Orville remembered his brother saying that men wouldn't fly in a thousand years.)*
11. എവിടെയാണ് പിഴച്ചതെന്നറിയാൻ, അവർ വിശ്വസിച്ച കണക്കുകൾ നമുക്ക് നോക്കാം. എല്ലാ രൂപകൽപ്പനക്കാരും ലിഫ്റ്റിനായി ഒരൊറ്റ സമവാക്യമാണ് ഉപയോഗിച്ചത്.
   *(To see what went wrong, let's look at the sums they trusted. Every designer worked from one equation for lift.)*
12. ലിഫ്റ്റ് എന്നാൽ ഒരു സ്ഥിരാങ്കം, ഗുണം ചിറകിന്റെ വിസ്തീർണം, ഗുണം വേഗത്തിന്റെ വർഗം, ഗുണം ഒരു ലിഫ്റ്റ് ഗുണാങ്കം. ഈ ഗുണാങ്കം ചിറകിന്റെ ആകൃതിയെയും കാറ്റിനോടുള്ള അതിന്റെ കോണിനെയും ആശ്രയിച്ചിരിക്കുന്നു.
   *(Lift is a constant, times the wing's area, times the speed squared, times a lift coefficient. The coefficient depends on the wing's shape and its angle to the wind.)*
13. ലിഫ്റ്റ് ഗുണാങ്കങ്ങൾ പട്ടികകളിൽ നിന്നായിരുന്നു, അവയിൽ ഏറ്റവും പ്രശസ്തം ലിലിയെന്താളിന്റേത്. സ്ഥിരാങ്കമാകട്ടെ, പതിനെട്ടാം നൂറ്റാണ്ട് മുതൽ ഉപയോഗത്തിലുള്ള, ഇംഗ്ലീഷ് എഞ്ചിനീയർ ജോൺ സ്മീറ്റന്റെ പേരിലുള്ള ഒരു മൂല്യം.
   *(The lift coefficients came from tables, most famously Lilienthal's. The constant came from a value used since the seventeen hundreds, named after the English engineer John Smeaton.)*
14. ആ സ്ഥിരാങ്കം എന്താണെന്ന് അനുഭവിച്ചറിയാൻ, ഓരോ വശവും ഒരടിയുള്ള ഒരു ചതുരക്കാർഡ് എടുത്ത്, കാറ്റിനു നേരെ പരന്നു പിടിക്കുക.
   *(To feel what that constant means, take a square of card one foot on each side, and hold it flat against the wind.)*
15. മണിക്കൂറിൽ ഒരു മൈൽ വേഗത്തിൽ ആ ചതുരത്തെ കാറ്റ് എത്ര ശക്തിയായി തള്ളുന്നു എന്നാണ് സ്ഥിരാങ്കം പറയുന്നത്. പഴയ മൂല്യം ഒരു പൗണ്ടിന്റെ ആയിരത്തിൽ അഞ്ച് ആയിരുന്നു.
   *(The constant says how hard the air pushes on that square at one mile an hour. The old value was five thousandths of a pound.)*
16. വേഗം മണിക്കൂറിൽ ഇരുപത് മൈലാക്കിയാൽ, തള്ളൽ വേഗത്തിന്റെ വർഗത്തിനൊപ്പം വളരുന്നു. ഇരുപതു ഗുണം ഇരുപത് നാനൂറ്, അതിനാൽ തള്ളൽ രണ്ട് പൗണ്ടാകും.
   *(Speed it up to twenty miles an hour, and the push grows with the square of the speed. Twenty times twenty is four hundred, so the push becomes two pounds.)*
17. ഈ ചതുരക്കാർഡ് വീണ്ടും വരും. റൈറ്റ് സഹോദരന്മാർ ഈ പ്രശ്നത്തിൽ നിന്ന് രക്ഷപ്പെട്ടതിന്റെ താക്കോൽ ഇതാണ്.
   *(That square of card will come back. It's the key to how the Wrights escaped the problem.)*
18. ഇതാണ് കുരുക്ക്. ഗ്ലൈഡർ പിന്നിലായാൽ, തെറ്റ് സ്ഥിരാങ്കത്തിലാകാം, പട്ടികകളിലാകാം, ഗ്ലൈഡറിലുമാകാം. മണൽക്കുന്നുകളിൽ നിന്നുകൊണ്ട് അത് ഏതെന്ന് പറയാൻ ഒരു വഴിയുമില്ല.
   *(Here's the bottleneck. If the glider falls short, the fault could be the constant, the tables, or the glider. From the dunes, there's no way to tell which.)*
19. എഞ്ചിനീയറും പറക്കും യന്ത്രങ്ങളെക്കുറിച്ചുള്ള മുൻനിര എഴുത്തുകാരനുമായ ഒക്ടേവ് ഷന്യൂട്ട്, മുന്നോട്ടു പോകാൻ അവരെ പ്രോത്സാഹിപ്പിച്ചു. ആ ഓഗസ്റ്റിൽ, ഷിക്കാഗോയിലെ എഞ്ചിനീയർമാരോട് സംസാരിക്കാൻ അദ്ദേഹം വിൽബറിനെ ക്ഷണിച്ചു.
   *(Octave Chanute, an engineer and the leading writer on flying machines, urged them to keep going. That August, he invited Wilbur to speak to engineers in Chicago.)*
20. സെപ്റ്റംബറിൽ, പ്രസിദ്ധീകരിച്ച കണക്കുകൾ തങ്ങളുടെ ഗ്ലൈഡറിന്റെ പ്രകടനവുമായി ഒത്തുപോകുന്നില്ലെന്ന് വിൽബർ അവരോട് പറഞ്ഞു. ഡേറ്റണിൽ തിരിച്ചെത്തി, അതിന്റെ കാരണം കണ്ടെത്താൻ അദ്ദേഹവും ഓർവിലും ഇറങ്ങിത്തിരിച്ചു.
   *(In September, Wilbur told them that the published figures didn't match what their glider did. Back in Dayton, he and Orville set out to find out why.)*
21. അവരുടെ ആദ്യ പരീക്ഷണത്തിന് ഒരു സൈക്കിളാണ് ഉപയോഗിച്ചത്. ഹാൻഡിൽബാറിനു മുകളിൽ ഒരു അധിക ചക്രം പരന്നു ഘടിപ്പിച്ചു, ഒരു വശത്ത് ചെറിയൊരു വളഞ്ഞ ചിറകും മറുവശത്ത് ഒരു പരന്ന തകിടും.
   *(Their first test used a bicycle. They fixed a spare wheel flat on the handlebars, with a small curved wing on one side and a flat plate on the other.)*
22. നിശ്ചലമായ വായുവിലൂടെ സൈക്കിൾ ഓടിച്ചാൽ, കാറ്റ് രണ്ടിനെയും തള്ളും. ലിലിയെന്താളിന്റെ പട്ടിക ശരിയാണെങ്കിൽ, ചക്രം അനങ്ങാതെ നിൽക്കണം.
   *(Ride into still air, and the wind pushes on both. If Lilienthal's table was right, the wheel should hold still.)*
23. പകരം, അത് തകിടിന്റെ ഭാഗത്തേക്ക് തിരിഞ്ഞു. പട്ടിക പറഞ്ഞതിലും വളരെ കുറവ് ലിഫ്റ്റാണ് ചിറക് നൽകിയത്.
   *(Instead it swung round toward the plate. The wing was giving far less lift than the table said.)*
24. പക്ഷേ കുണ്ടും കുഴിയുമുള്ള തെരുവും ഇടയ്ക്കിടെയുള്ള കാറ്റും ഒരു മോശം പരീക്ഷണശാലയായിരുന്നു. നിയന്ത്രിക്കാൻ കഴിയുന്ന കാറ്റാണ് അവർക്ക് വേണ്ടിയിരുന്നത്.
   *(But a bumpy street and gusts made a poor laboratory. They needed wind they could control.)*
25. അങ്ങനെ ആയിരത്തി തൊള്ളായിരത്തി ഒന്നിലെ ശരത്കാലത്ത്, സൈക്കിൾ കടയിൽ അവർ ഒരു മരപ്പെട്ടി ഉണ്ടാക്കി, ഏകദേശം ആറടി നീളവും ഉള്ളിൽ പതിനാറിഞ്ച് സമചതുരവുമുള്ളത്.
   *(So in the autumn of 1901 they built a wooden box in the bicycle shop, about six feet long and sixteen inches square inside.)*
26. കടയിലെ എഞ്ചിൻ ഓടിച്ച, ഒരറ്റത്തെ ഒരു ഫാൻ, മണിക്കൂറിൽ ഏകദേശം ഇരുപത്തഞ്ചു മുതൽ മുപ്പതു മൈൽ വരെ വേഗത്തിൽ അതിലൂടെ വായു തള്ളി. തേനീച്ചക്കൂടു പോലൊരു അരിപ്പ ആ ഒഴുക്കിനെ സുഗമമാക്കി.
   *(A fan at one end, driven by the shop's engine, pushed air through it at roughly twenty-five to thirty miles an hour. A honeycomb straightener smoothed the flow.)*
27. ഉള്ളിൽ, നേർത്ത സ്റ്റീൽ തകിടിൽ നിന്ന് മുറിച്ചെടുത്ത ചെറിയ പരീക്ഷണച്ചിറകുകൾ, ഓരോന്നും സൈക്കിൾ സ്പോക്കുകളും പഴയ ഹാക്സോ ബ്ലേഡുകളും കൊണ്ടുണ്ടാക്കിയ ഒരു തുലാസിൽ ഉറപ്പിച്ചിരുന്നു.
   *(Inside sat small test wings cut from thin sheet steel, each one mounted on a balance made from bicycle spokes and old hacksaw blades.)*
28. ഇതാണ് ബുദ്ധിപരമായ ഭാഗം. ആ തുലാസ് ഒരിക്കലും ലിഫ്റ്റിനെ പൗണ്ടിൽ അളന്നില്ല.
   *(Here is the clever part. The balance never measured the lift in pounds.)*
29. പകരം, പരീക്ഷണച്ചിറകിന്റെ ലിഫ്റ്റിനെ, നമ്മുടെ ചതുരക്കാർഡ് പോലുള്ള പരന്ന തകിടുകളിലെ കാറ്റിന്റെ തള്ളലുമായി അത് തട്ടിച്ചുനോക്കി. രണ്ടു ബലങ്ങളും തുല്യമാകുന്നതുവരെ ഒരു സൂചി തിരിഞ്ഞു.
   *(Instead, it set the lift of the test wing against the push of the wind on flat plates, like our square of card. The two forces turned a pointer until they matched.)*
30. രണ്ടു ബലങ്ങളും ഒരേ സമവാക്യം കൊണ്ട് എഴുതാം. ചിറകിന്റെ ലിഫ്റ്റിൽ സ്ഥിരാങ്കവും വേഗത്തിന്റെ വർഗവും ഉണ്ട്, തകിടുകളിലെ തള്ളലിലും അതുണ്ട്.
   *(Write both forces with the same equation. The wing's lift has the constant and the speed squared, and so does the push on the plates.)*
31. ഒന്നിനെ മറ്റേതുകൊണ്ട് ഹരിച്ചാൽ, സ്ഥിരാങ്കം റദ്ദാകും. വേഗവും അങ്ങനെതന്നെ റദ്ദാകും.
   *(Divide one by the other, and the constant cancels. So does the speed.)*
32. ബാക്കിയാവുന്നത് ലിഫ്റ്റ് ഗുണാങ്കമാണ്, സൂചിയുടെ കോണിൽ നിന്നും ചിറകിന്റെയും തകിടുകളുടെയും വലിപ്പത്തിൽ നിന്നും നേരിട്ട് വായിച്ചെടുക്കാവുന്നത്.
   *(What's left is the lift coefficient, read straight from the pointer's angle and the sizes of the wing and the plates.)*
33. സംശയകരമായ ആ സ്ഥിരാങ്കം പരീക്ഷണത്തിൽ നിന്ന് പൂർണ്ണമായും പുറത്തായി.
   *(The doubtful constant had dropped out of the experiment entirely.)*
34. ആയിരത്തി തൊള്ളായിരത്തി ഒന്നിന്റെ അവസാനത്തോടെ, ഏകദേശം രണ്ടു മാസം കൊണ്ട്, ഇരുനൂറിലധികം പ്രതലങ്ങൾ അവർ പരീക്ഷിച്ചു. അവയിൽ അമ്പതോളം എണ്ണം, പൂജ്യം മുതൽ നാല്പത്തഞ്ച് ഡിഗ്രി വരെയുള്ള എല്ലാ കോണുകളിലും, രണ്ടര ഡിഗ്രി ഇടവിട്ട് അളന്നു.
   *(In about two months, toward the end of 1901, they tested more than two hundred surfaces. Nearly fifty were measured at every angle from zero to forty-five degrees, in steps of two and a half.)*
35. ഓരോ വക്രരേഖയിലൂടെയും ഒരു പാറ്റേൺ തെളിഞ്ഞുവന്നു. ഒരേ വിസ്തീർണമുള്ള, നീളം കുറഞ്ഞ് വീതി കൂടിയ ചിറകിനേക്കാൾ, നീണ്ടു മെലിഞ്ഞ ചിറക് കൂടുതൽ ഉയർത്തി.
   *(Curve by curve, a pattern emerged. A long, narrow wing lifted more than a short, wide one of the same area.)*
36. കട്ടിയുള്ള ചിറകുകളേക്കാൾ നേർത്തവയ്ക്ക് വായുവിന്റെ പ്രതിരോധം കുറവായിരുന്നു, ഏറ്റവും ഉയർന്ന ഭാഗം മുൻവശത്തോടടുത്തുള്ള വളവ് ഒരു സാധാരണ ചാപത്തെ തോൽപ്പിച്ചു.
   *(Thin wings had less drag than thick ones, and a curve with its high point near the front beat a simple arc.)*
37. ഇനി മണൽക്കുന്നുകളുടെ ചോദ്യത്തിന് സൈക്കിൾ കടയ്ക്ക് ഉത്തരം നൽകാം. ലിലിയെന്താളിന്റെ പട്ടികകൾ, അദ്ദേഹം അളന്ന ചിറകിന് മിക്കവാറും ശരിയായിരുന്നു.
   *(Now the bicycle shop could answer the dunes. Lilienthal's tables, it turned out, were largely sound for the wing he had measured.)*
38. പക്ഷേ അദ്ദേഹത്തിന്റെ പരീക്ഷണച്ചിറക് നീണ്ടു മെലിഞ്ഞതായിരുന്നു, അതിന്റെ നീളം വീതിയുടെ ഏകദേശം ആറര മടങ്ങ്. റൈറ്റ് സഹോദരന്മാരുടെ ആയിരത്തി തൊള്ളായിരത്തി ഒന്നിലെ ചിറകിന് അത് മൂന്ന് മടങ്ങിൽ അല്പം കൂടുതൽ മാത്രം, അത് കുറച്ചേ ഉയർത്തിയുള്ളൂ.
   *(But his test wing was long and narrow, its span about six and a half times its depth. The Wrights' 1901 wing was a little over three times, and it lifted less.)*
39. ഈ അനുപാതത്തെ എഞ്ചിനീയർമാർ ആസ്പെക്റ്റ് റേഷ്യോ എന്നു വിളിക്കുന്നു. പഴയ പട്ടികകൾ ലിലിയെന്താളിന്റേതു പോലുള്ള ചിറകുകൾക്ക് മാത്രമേ ശരിയായിരുന്നുള്ളൂ.
   *(Engineers call that ratio the aspect ratio. The old tables only held for wings shaped like Lilienthal's.)*
40. പഴയ സ്ഥിരാങ്കം വളരെ വലുതുമായിരുന്നു. സ്വന്തം ഗ്ലൈഡർ അളവുകളിൽ നിന്ന് പിന്നോട്ടു കണക്കുകൂട്ടി, യഥാർത്ഥ മൂല്യം പഴയതിന്റെ ഏകദേശം മൂന്നിൽ രണ്ടാണെന്ന് സഹോദരന്മാർ കണ്ടെത്തി.
   *(And the old constant was too big. Working back from their own glider measurements, the brothers put the true value at about two-thirds of the old one.)*
41. അതുകൊണ്ടു മാത്രം, ഓരോ പ്രവചനവും ഏകദേശം ഒന്നര മടങ്ങ് കൂടുതലായി.
   *(That alone made every prediction about one and a half times too high.)*
42. നിലവിലുള്ള ശാസ്ത്രീയ വിവരങ്ങളിൽ പൂർണ്ണ വിശ്വാസത്തോടെയാണ് തങ്ങൾ തുടങ്ങിയതെന്ന് വർഷങ്ങൾക്കു ശേഷം അവർ എഴുതി. പിന്നീട് ഓരോന്നിനെയായി സംശയിക്കേണ്ടി വന്നു.
   *(Years later they wrote that they'd set out with absolute faith in the existing scientific data. Then they were driven to doubt one thing after another.)*
43. ആയിരത്തി തൊള്ളായിരത്തി രണ്ടിൽ, സ്വന്തം പട്ടികകൾ വെച്ചുണ്ടാക്കിയ ഒരു ഗ്ലൈഡറുമായി അവർ മണൽക്കുന്നുകളിലേക്ക് മടങ്ങി. നീണ്ടു മെലിഞ്ഞ അതിന്റെ ചിറകുകൾക്ക് മുപ്പത്തിരണ്ടടി നീളമുണ്ടായിരുന്നു.
   *(In 1902 they went back to the dunes with a glider built from their own tables. Its wings spanned thirty-two feet, long and narrow.)*
44. സെപ്റ്റംബറിനും ഒക്ടോബറിനുമിടയിൽ, എഴുനൂറിനും ആയിരത്തിനുമിടയിൽ പറക്കലുകൾ അവർ നടത്തി. ഏറ്റവും നീണ്ടത് ഇരുപത്താറ് സെക്കൻഡിൽ അറുനൂറ്റിയിരുപത് അടിയിലധികം പോയി.
   *(Between September and October they made somewhere between seven hundred and a thousand glides. The longest went more than six hundred and twenty feet, in twenty-six seconds.)*
45. ആയിരത്തി തൊള്ളായിരത്തി മൂന്ന് ഡിസംബർ പതിനേഴിന്, എഞ്ചിന്റെ ശക്തിയിൽ അവർ പറന്നു.
   *(On the seventeenth of December, 1903, they flew under power.)*
46. ആ പെട്ടിയാണ് നിലനിന്ന ഭാഗം. നാസയുടെ എയിംസ് ഗവേഷണ കേന്ദ്രത്തിലാണ് ലോകത്തിലെ ഏറ്റവും വലിയ വിൻഡ് ടണലുകൾ, ഇപ്പോൾ അവ നടത്തുന്നത് യുഎസ് എയർ ഫോഴ്സ് ആണ്.
   *(The box is the part that stuck. NASA's Ames research center has the largest wind tunnels in the world, now run by the U.S. Air Force.)*
47. അതിലെ ഏറ്റവും വലിയ പരീക്ഷണ ഭാഗം എൺപത് അടി ഗുണം നൂറ്റിയിരുപത് അടി, പൂർണ്ണ വലിപ്പമുള്ള ഒരു ബോയിംഗ് സെവൻ ത്രീ സെവൻ കൊള്ളാൻ മാത്രം വിശാലം. അതിന്റെ പ്രവേശനഭാഗം റൈറ്റ് സഹോദരന്മാരുടേതിന്റെ അയ്യായിരത്തിലധികം മടങ്ങാണ്.
   *(Its biggest test section is eighty by a hundred and twenty feet, wide enough for a full-size Boeing seven three seven. Its opening is more than five thousand times the Wrights'.)*
48. ഫോർമുല വണ്ണിൽ, വിൻഡ് ടണൽ സമയം റേഷൻ ചെയ്താണ് നൽകുന്നത്. ചാമ്പ്യൻഷിപ്പിൽ മുന്നിലുള്ള ടീമുകൾക്ക് കുറവും, പിന്നിലുള്ളവർക്ക് കൂടുതലും കിട്ടും.
   *(In Formula One, wind tunnel time is rationed. The teams at the top of the championship get less of it, and the teams at the bottom get more.)*
49. ഗോപുരത്തിന്മേലുള്ള കാറ്റിന്റെ തള്ളൽ ചിതറിക്കാൻ, ഓരോ ഘട്ടം വിൻഡ് ടണൽ പരീക്ഷണത്തിനു ശേഷവും ബുർജ് ഖലീഫയുടെ രൂപം മാറ്റിയെടുത്തു.
   *(And the Burj Khalifa was reshaped after each round of wind tunnel tests, to break up the wind's push on the tower.)*
50. ഇവയെല്ലാം ഇന്നും ആ സഹോദരന്മാരുടെ തന്ത്രം ഉപയോഗിക്കുന്നു. നിയന്ത്രിക്കാവുന്ന കാറ്റിൽ മാതൃക അളക്കുക, പട്ടികയേക്കാൾ അളവിനെ വിശ്വസിക്കുക.
   *(Each of them still uses the brothers' trick. Measure the model in wind you control, and trust the measurement over the table.)*
51. ഇതേ പരീക്ഷണം നിങ്ങൾക്കും ഉണ്ടാക്കാം. ഇരുവശവും തുറന്ന ഒരു കാർഡ്ബോർഡ് പെട്ടി ഒരു ഫാനിനു മുന്നിൽ ഒട്ടിച്ചുവെച്ചാൽ, അതാണ് നിങ്ങളുടെ ടണൽ.
   *(You can build the same test yourself. Tape a cardboard box open at both ends in front of a box fan, and that's your tunnel.)*
52. മുകളിൽ കുറുകെ ഒരു പെൻസിലിന്മേൽ ഒരു റൂളർ ബാലൻസ് ചെയ്യുക. ഒരറ്റത്ത് വളഞ്ഞ ഒരു കാർഡ് ചിറകും, മറ്റേ അറ്റത്ത് കാറ്റിനു നേരെ ഒരു പരന്ന കാർഡും തൂക്കിയിടുക.
   *(Balance a ruler on a pencil across the top. Hang a curved card wing from one end, and a flat card facing the wind from the other.)*
53. ചിറക് ചരിക്കുക, അല്ലെങ്കിൽ ഒരേ വിസ്തീർണമുള്ള നീണ്ടു മെലിഞ്ഞ മറ്റൊരു ചിറക് പകരം വെക്കുക, എന്നിട്ട് റൂളർ ഏതു വശത്തേക്ക് ചായുന്നു എന്ന് നോക്കുക.
   *(Tilt the wing, or swap in a longer, narrower wing of the same area, and watch which way the ruler tips.)*
54. ആറടി നീളമുള്ള ഒരു പെട്ടി, ഒരു ഫാൻ, കുറച്ച് ഹാക്സോ ബ്ലേഡുകൾ. എല്ലാ രൂപകൽപ്പനക്കാരും വിശ്വസിച്ച കണക്കുകളിലെ തെറ്റ് കണ്ടെത്താൻ അതു മതിയായിരുന്നു.
   *(A box six feet long, a fan, and a few hacksaw blades. That was enough to find the error in the numbers every designer trusted.)*
55. ഈ കഥ ഇഷ്ടപ്പെട്ടെങ്കിൽ, ദയവായി വീഡിയോ ലൈക്ക് ചെയ്യുക, ശാസ്ത്രത്തിനും എഞ്ചിനീയറിംഗിനും ഗണിതത്തിനും പിന്നിലെ അധികം അറിയപ്പെടാത്ത മനുഷ്യകഥകൾക്കായി സബ്സ്ക്രൈബ് ചെയ്യുക.
   *(If you enjoyed this story, please like the video, and subscribe for more of the lesser-known human stories behind science, engineering and math.)*
