"""I008 v2 The Wind Tunnel in a Bicycle Shop, Malayalam version (owner's request, 2026-12-24).

The same picture as episodes/I008_wind_tunnel_v2.py (which this file imports and does not change), with every
narration beat and on-screen word in Malayalam. Narration: ElevenLabs eleven_v3, voice "Aadhira" (see "the voice"
below; ML_TTS=piper uses the offline Piper ml_IN "meera" voice of the first draft instead). On-screen
Malayalam is set in Noto Serif Malayalam; numbers and formulas stay in LaTeX. Translation by Claude, for the owner's
review: names keep their usual Malayalam spellings, and the terms lift (ലിഫ്റ്റ്), aspect ratio and wind tunnel stay
as loanwords, each with a picture.

Render:  WOF_LANG=ml manim -qh --disable_caching --frame_rate 30 episodes/I008_wind_tunnel_v2_ml.py WindTunnelV2ML
Then:    scripts/finish_video.sh --music default --music-lufs -46 \\
           media/videos/I008_wind_tunnel_v2_ml/1080p30/WindTunnelV2ML.mp4 out/I008_wind_tunnel_v2_ml.mp4
Thumbs:  WOF_LANG=ml manim -qh -s -r 1920,1080 episodes/I008_wind_tunnel_v2_ml.py WindTunnelV2MLThumb
"""
import os
import re
import sys

os.environ["WOF_LANG"] = "ml"
_EP = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_EP, "..", "kit"))
import importlib.util  # noqa: E402

import numpy as np  # noqa: E402
import worlds_of_flow as wof  # noqa: E402
from manim import Text, MathTex as _MathTex, VGroup, Line, Scene, ITALIC, NORMAL, BOLD, DOWN, LEFT  # noqa: E402

_spec = importlib.util.spec_from_file_location("i008v2", os.path.join(_EP, "I008_wind_tunnel_v2.py"))
v2 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(v2)

ML_SERIF = "Noto Serif Malayalam"
assert wof.LANG == "ml"

# ---------------------------------------------------------------- the voice
# Default (owner's request, 2026-12-24): ElevenLabs eleven_v3, voice "Aadhira - Calm, Engaging Storyteller"
# (I49vHoYJqfW4Cd49rhna, Malayalam), generated one chapter per request through the ElevenLabs connector and cut into
# the 55 beats at the gaps between words using ElevenLabs' own word timings. The clips and their word timings live in
# kit/narration_cache (gitignored; el_I008_ml.json is the manifest; the source MP3s are stored on the video branch).
# ML_TTS=piper falls back to the offline Piper ml_IN 'meera' voice of the first Malayalam draft.
import hashlib  # noqa: E402
import json  # noqa: E402

USE_EL = os.environ.get("ML_TTS", "elevenlabs") == "elevenlabs"
_EL = {}
if USE_EL:
    _EL = json.load(open(os.path.join(_EP, "..", "kit", "narration_cache", "el_I008_ml.json")))


def el_key(text):
    return hashlib.sha1(("el|" + text).encode()).hexdigest()[:16]


def speak_el(text, length_scale=None):
    """A Malayalam beat's ElevenLabs clip (path, seconds); fails loudly if the beat was never generated."""
    m = _EL[el_key(text)]
    return os.path.join(_EP, "..", m["path"]), m["dur"]


if USE_EL:
    wof.speak_ml = speak_el

# ---------------------------------------------------------------- narration (English key -> Malayalam beat)
# Each translation keeps the English beat's sentence count, so cue() can time a picture change to the same sentence.
NARRATION = {
    "Here's a glider, twenty-two feet from tip to tip, flying as a kite on a sand dune. It was designed with the best published numbers to lift itself and a pilot.":
        "ഇതാ ഒരു ഗ്ലൈഡർ, ചിറകിന്റെ ഒരറ്റം മുതൽ മറ്റേ അറ്റം വരെ ഇരുപത്തിരണ്ട് അടി, ഒരു മണൽക്കുന്നിൽ പട്ടം പോലെ പറക്കുന്നു. സ്വന്തം ഭാരവും ഒരു പൈലറ്റിനെയും ഉയർത്താൻ, ലഭ്യമായ ഏറ്റവും മികച്ച കണക്കുകൾ വെച്ചാണ് ഇത് രൂപകൽപ്പന ചെയ്തത്.",
    "By those numbers, a fifteen mile an hour wind should hold up two hundred and fifty pounds. In that wind, it could barely lift its own hundred.":
        "ആ കണക്കുകൾ പ്രകാരം, മണിക്കൂറിൽ പതിനഞ്ച് മൈൽ വേഗമുള്ള കാറ്റ് ഇരുനൂറ്റമ്പത് പൗണ്ട് താങ്ങി നിർത്തണം. പക്ഷേ ആ കാറ്റിൽ, സ്വന്തം നൂറ് പൗണ്ട് പോലും അത് കഷ്ടിച്ചേ ഉയർത്തിയുള്ളൂ.",
    "Two careful builders, the best numbers available. So where did the lift go?":
        "ശ്രദ്ധാലുക്കളായ രണ്ട് നിർമ്മാതാക്കൾ, ലഭ്യമായ ഏറ്റവും നല്ല കണക്കുകൾ. പിന്നെ ആ ലിഫ്റ്റ് എവിടെപ്പോയി?",
    "The glider belonged to two bicycle makers from Dayton, Ohio. Wilbur and Orville Wright had built it from the same tables every designer of flying machines used.":
        "ഒഹായോയിലെ ഡേറ്റണിൽ നിന്നുള്ള രണ്ട് സൈക്കിൾ നിർമ്മാതാക്കളുടേതായിരുന്നു ആ ഗ്ലൈഡർ. പറക്കും യന്ത്രങ്ങൾ രൂപകൽപ്പന ചെയ്തിരുന്ന എല്ലാവരും ഉപയോഗിച്ച അതേ പട്ടികകൾ വെച്ചാണ് വിൽബർ റൈറ്റും ഓർവിൽ റൈറ്റും അത് നിർമ്മിച്ചത്.",
    "Finding the mistake took them a single autumn, and a wooden box about six feet long.":
        "ആ തെറ്റ് കണ്ടെത്താൻ അവർക്ക് വേണ്ടിവന്നത് ഒരൊറ്റ ശരത്കാലവും, ഏകദേശം ആറടി നീളമുള്ള ഒരു മരപ്പെട്ടിയും മാത്രം.",
    "This was the summer of 1901, at Kill Devil Hills, on the North Carolina coast. The brothers came for the steady wind and the soft sand.":
        "ആയിരത്തി തൊള്ളായിരത്തി ഒന്നിലെ വേനൽക്കാലം, നോർത്ത് കരോലിന തീരത്തെ കിൽ ഡെവിൾ ഹിൽസിൽ. സ്ഥിരമായ കാറ്റും മൃദുവായ മണലും തേടിയാണ് സഹോദരന്മാർ അവിടെ എത്തിയത്.",
    "It wasn't the first disappointment. Their 1900 glider had also lifted less than their sums promised, and they'd flown it mostly as a kite.":
        "ഇത് ആദ്യത്തെ നിരാശയായിരുന്നില്ല. ആയിരത്തി തൊള്ളായിരത്തിലെ അവരുടെ ഗ്ലൈഡറും കണക്കുകൂട്ടിയതിലും കുറവേ ഉയർന്നിരുന്നുള്ളൂ, അത് മിക്കവാറും ഒരു പട്ടമായാണ് അവർ പറത്തിയത്.",
    "In 1901 they made the wing bigger and gave it a deeper curve, about one in twelve, like Otto Lilienthal's. On the dunes, they flattened it back toward one in eighteen.":
        "ആയിരത്തി തൊള്ളായിരത്തി ഒന്നിൽ അവർ ചിറക് വലുതാക്കി, ഓട്ടോ ലിലിയെന്താളിന്റേതു പോലെ, പന്ത്രണ്ടിൽ ഒന്ന് എന്ന കണക്കിൽ കൂടുതൽ വളവും നൽകി. മണൽക്കുന്നുകളിൽ വെച്ച് അവർ അത് പതിനെട്ടിൽ ഒന്ന് എന്നതിലേക്ക് പരത്തി.",
    "It still lifted only about a third of what they'd calculated.":
        "എന്നിട്ടും, കണക്കുകൂട്ടിയതിന്റെ ഏകദേശം മൂന്നിലൊന്ന് മാത്രമേ അത് ഉയർത്തിയുള്ളൂ.",
    "Years later, Orville remembered his brother saying that men wouldn't fly in a thousand years.":
        "ആയിരം വർഷത്തിനുള്ളിൽ മനുഷ്യൻ പറക്കില്ലെന്ന് തന്റെ സഹോദരൻ പറഞ്ഞത്, വർഷങ്ങൾക്കു ശേഷം ഓർവിൽ ഓർത്തെടുത്തു.",
    "To see what went wrong, let's look at the sums they trusted. Every designer worked from one equation for lift.":
        "എവിടെയാണ് പിഴച്ചതെന്നറിയാൻ, അവർ വിശ്വസിച്ച കണക്കുകൾ നമുക്ക് നോക്കാം. എല്ലാ രൂപകൽപ്പനക്കാരും ലിഫ്റ്റിനായി ഒരൊറ്റ സമവാക്യമാണ് ഉപയോഗിച്ചത്.",
    "Lift is a constant, times the wing's area, times the speed squared, times a lift coefficient. The coefficient depends on the wing's shape and its angle to the wind.":
        "ലിഫ്റ്റ് എന്നാൽ ഒരു സ്ഥിരാങ്കം, ഗുണം ചിറകിന്റെ വിസ്തീർണം, ഗുണം വേഗത്തിന്റെ വർഗം, ഗുണം ഒരു ലിഫ്റ്റ് ഗുണാങ്കം. ഈ ഗുണാങ്കം ചിറകിന്റെ ആകൃതിയെയും കാറ്റിനോടുള്ള അതിന്റെ കോണിനെയും ആശ്രയിച്ചിരിക്കുന്നു.",
    "The lift coefficients came from tables, most famously Lilienthal's. The constant came from a value used since the seventeen hundreds, named after the English engineer John Smeaton.":
        "ലിഫ്റ്റ് ഗുണാങ്കങ്ങൾ പട്ടികകളിൽ നിന്നായിരുന്നു, അവയിൽ ഏറ്റവും പ്രശസ്തം ലിലിയെന്താളിന്റേത്. സ്ഥിരാങ്കമാകട്ടെ, പതിനെട്ടാം നൂറ്റാണ്ട് മുതൽ ഉപയോഗത്തിലുള്ള, ഇംഗ്ലീഷ് എഞ്ചിനീയർ ജോൺ സ്മീറ്റന്റെ പേരിലുള്ള ഒരു മൂല്യം.",
    "To feel what that constant means, take a square of card one foot on each side, and hold it flat against the wind.":
        "ആ സ്ഥിരാങ്കം എന്താണെന്ന് അനുഭവിച്ചറിയാൻ, ഓരോ വശവും ഒരടിയുള്ള ഒരു ചതുരക്കാർഡ് എടുത്ത്, കാറ്റിനു നേരെ പരന്നു പിടിക്കുക.",
    "The constant says how hard the air pushes on that square at one mile an hour. The old value was five thousandths of a pound.":
        "മണിക്കൂറിൽ ഒരു മൈൽ വേഗത്തിൽ ആ ചതുരത്തെ കാറ്റ് എത്ര ശക്തിയായി തള്ളുന്നു എന്നാണ് സ്ഥിരാങ്കം പറയുന്നത്. പഴയ മൂല്യം ഒരു പൗണ്ടിന്റെ ആയിരത്തിൽ അഞ്ച് ആയിരുന്നു.",
    "Speed it up to twenty miles an hour, and the push grows with the square of the speed. Twenty times twenty is four hundred, so the push becomes two pounds.":
        "വേഗം മണിക്കൂറിൽ ഇരുപത് മൈലാക്കിയാൽ, തള്ളൽ വേഗത്തിന്റെ വർഗത്തിനൊപ്പം വളരുന്നു. ഇരുപതു ഗുണം ഇരുപത് നാനൂറ്, അതിനാൽ തള്ളൽ രണ്ട് പൗണ്ടാകും.",
    "That square of card will come back. It's the key to how the Wrights escaped the problem.":
        "ഈ ചതുരക്കാർഡ് വീണ്ടും വരും. റൈറ്റ് സഹോദരന്മാർ ഈ പ്രശ്നത്തിൽ നിന്ന് രക്ഷപ്പെട്ടതിന്റെ താക്കോൽ ഇതാണ്.",
    "Here's the bottleneck. If the glider falls short, the fault could be the constant, the tables, or the glider. From the dunes, there's no way to tell which.":
        "ഇതാണ് കുരുക്ക്. ഗ്ലൈഡർ പിന്നിലായാൽ, തെറ്റ് സ്ഥിരാങ്കത്തിലാകാം, പട്ടികകളിലാകാം, ഗ്ലൈഡറിലുമാകാം. മണൽക്കുന്നുകളിൽ നിന്നുകൊണ്ട് അത് ഏതെന്ന് പറയാൻ ഒരു വഴിയുമില്ല.",
    "Octave Chanute, an engineer and the leading writer on flying machines, urged them to keep going. That August, he invited Wilbur to speak to engineers in Chicago.":
        "എഞ്ചിനീയറും പറക്കും യന്ത്രങ്ങളെക്കുറിച്ചുള്ള മുൻനിര എഴുത്തുകാരനുമായ ഒക്ടേവ് ഷന്യൂട്ട്, മുന്നോട്ടു പോകാൻ അവരെ പ്രോത്സാഹിപ്പിച്ചു. ആ ഓഗസ്റ്റിൽ, ഷിക്കാഗോയിലെ എഞ്ചിനീയർമാരോട് സംസാരിക്കാൻ അദ്ദേഹം വിൽബറിനെ ക്ഷണിച്ചു.",
    "In September, Wilbur told them that the published figures didn't match what their glider did. Back in Dayton, he and Orville set out to find out why.":
        "സെപ്റ്റംബറിൽ, പ്രസിദ്ധീകരിച്ച കണക്കുകൾ തങ്ങളുടെ ഗ്ലൈഡറിന്റെ പ്രകടനവുമായി ഒത്തുപോകുന്നില്ലെന്ന് വിൽബർ അവരോട് പറഞ്ഞു. ഡേറ്റണിൽ തിരിച്ചെത്തി, അതിന്റെ കാരണം കണ്ടെത്താൻ അദ്ദേഹവും ഓർവിലും ഇറങ്ങിത്തിരിച്ചു.",
    "Their first test used a bicycle. They fixed a spare wheel flat on the handlebars, with a small curved wing on one side and a flat plate on the other.":
        "അവരുടെ ആദ്യ പരീക്ഷണത്തിന് ഒരു സൈക്കിളാണ് ഉപയോഗിച്ചത്. ഹാൻഡിൽബാറിനു മുകളിൽ ഒരു അധിക ചക്രം പരന്നു ഘടിപ്പിച്ചു, ഒരു വശത്ത് ചെറിയൊരു വളഞ്ഞ ചിറകും മറുവശത്ത് ഒരു പരന്ന തകിടും.",
    "Ride into still air, and the wind pushes on both. If Lilienthal's table was right, the wheel should hold still.":
        "നിശ്ചലമായ വായുവിലൂടെ സൈക്കിൾ ഓടിച്ചാൽ, കാറ്റ് രണ്ടിനെയും തള്ളും. ലിലിയെന്താളിന്റെ പട്ടിക ശരിയാണെങ്കിൽ, ചക്രം അനങ്ങാതെ നിൽക്കണം.",
    "Instead it swung round toward the plate. The wing was giving far less lift than the table said.":
        "പകരം, അത് തകിടിന്റെ ഭാഗത്തേക്ക് തിരിഞ്ഞു. പട്ടിക പറഞ്ഞതിലും വളരെ കുറവ് ലിഫ്റ്റാണ് ചിറക് നൽകിയത്.",
    "But a bumpy street and gusts made a poor laboratory. They needed wind they could control.":
        "പക്ഷേ കുണ്ടും കുഴിയുമുള്ള തെരുവും ഇടയ്ക്കിടെയുള്ള കാറ്റും ഒരു മോശം പരീക്ഷണശാലയായിരുന്നു. നിയന്ത്രിക്കാൻ കഴിയുന്ന കാറ്റാണ് അവർക്ക് വേണ്ടിയിരുന്നത്.",
    "So in the autumn of 1901 they built a wooden box in the bicycle shop, about six feet long and sixteen inches square inside.":
        "അങ്ങനെ ആയിരത്തി തൊള്ളായിരത്തി ഒന്നിലെ ശരത്കാലത്ത്, സൈക്കിൾ കടയിൽ അവർ ഒരു മരപ്പെട്ടി ഉണ്ടാക്കി, ഏകദേശം ആറടി നീളവും ഉള്ളിൽ പതിനാറിഞ്ച് സമചതുരവുമുള്ളത്.",
    "A fan at one end, driven by the shop's engine, pushed air through it at roughly twenty-five to thirty miles an hour. A honeycomb straightener smoothed the flow.":
        "കടയിലെ എഞ്ചിൻ ഓടിച്ച, ഒരറ്റത്തെ ഒരു ഫാൻ, മണിക്കൂറിൽ ഏകദേശം ഇരുപത്തഞ്ചു മുതൽ മുപ്പതു മൈൽ വരെ വേഗത്തിൽ അതിലൂടെ വായു തള്ളി. തേനീച്ചക്കൂടു പോലൊരു അരിപ്പ ആ ഒഴുക്കിനെ സുഗമമാക്കി.",
    "Inside sat small test wings cut from thin sheet steel, each one mounted on a balance made from bicycle spokes and old hacksaw blades.":
        "ഉള്ളിൽ, നേർത്ത സ്റ്റീൽ തകിടിൽ നിന്ന് മുറിച്ചെടുത്ത ചെറിയ പരീക്ഷണച്ചിറകുകൾ, ഓരോന്നും സൈക്കിൾ സ്പോക്കുകളും പഴയ ഹാക്സോ ബ്ലേഡുകളും കൊണ്ടുണ്ടാക്കിയ ഒരു തുലാസിൽ ഉറപ്പിച്ചിരുന്നു.",
    "Here is the clever part. The balance never measured the lift in pounds.":
        "ഇതാണ് ബുദ്ധിപരമായ ഭാഗം. ആ തുലാസ് ഒരിക്കലും ലിഫ്റ്റിനെ പൗണ്ടിൽ അളന്നില്ല.",
    "Instead, it set the lift of the test wing against the push of the wind on flat plates, like our square of card. The two forces turned a pointer until they matched.":
        "പകരം, പരീക്ഷണച്ചിറകിന്റെ ലിഫ്റ്റിനെ, നമ്മുടെ ചതുരക്കാർഡ് പോലുള്ള പരന്ന തകിടുകളിലെ കാറ്റിന്റെ തള്ളലുമായി അത് തട്ടിച്ചുനോക്കി. രണ്ടു ബലങ്ങളും തുല്യമാകുന്നതുവരെ ഒരു സൂചി തിരിഞ്ഞു.",
    "Write both forces with the same equation. The wing's lift has the constant and the speed squared, and so does the push on the plates.":
        "രണ്ടു ബലങ്ങളും ഒരേ സമവാക്യം കൊണ്ട് എഴുതാം. ചിറകിന്റെ ലിഫ്റ്റിൽ സ്ഥിരാങ്കവും വേഗത്തിന്റെ വർഗവും ഉണ്ട്, തകിടുകളിലെ തള്ളലിലും അതുണ്ട്.",
    "Divide one by the other, and the constant cancels. So does the speed.":
        "ഒന്നിനെ മറ്റേതുകൊണ്ട് ഹരിച്ചാൽ, സ്ഥിരാങ്കം റദ്ദാകും. വേഗവും അങ്ങനെതന്നെ റദ്ദാകും.",
    "What's left is the lift coefficient, read straight from the pointer's angle and the sizes of the wing and the plates.":
        "ബാക്കിയാവുന്നത് ലിഫ്റ്റ് ഗുണാങ്കമാണ്, സൂചിയുടെ കോണിൽ നിന്നും ചിറകിന്റെയും തകിടുകളുടെയും വലിപ്പത്തിൽ നിന്നും നേരിട്ട് വായിച്ചെടുക്കാവുന്നത്.",
    "The doubtful constant had dropped out of the experiment entirely.":
        "സംശയകരമായ ആ സ്ഥിരാങ്കം പരീക്ഷണത്തിൽ നിന്ന് പൂർണ്ണമായും പുറത്തായി.",
    "In about two months, toward the end of 1901, they tested more than two hundred surfaces. Nearly fifty were measured at every angle from zero to forty-five degrees, in steps of two and a half.":
        "ആയിരത്തി തൊള്ളായിരത്തി ഒന്നിന്റെ അവസാനത്തോടെ, ഏകദേശം രണ്ടു മാസം കൊണ്ട്, ഇരുനൂറിലധികം പ്രതലങ്ങൾ അവർ പരീക്ഷിച്ചു. അവയിൽ അമ്പതോളം എണ്ണം, പൂജ്യം മുതൽ നാല്പത്തഞ്ച് ഡിഗ്രി വരെയുള്ള എല്ലാ കോണുകളിലും, രണ്ടര ഡിഗ്രി ഇടവിട്ട് അളന്നു.",
    "Curve by curve, a pattern emerged. A long, narrow wing lifted more than a short, wide one of the same area.":
        "ഓരോ വക്രരേഖയിലൂടെയും ഒരു പാറ്റേൺ തെളിഞ്ഞുവന്നു. ഒരേ വിസ്തീർണമുള്ള, നീളം കുറഞ്ഞ് വീതി കൂടിയ ചിറകിനേക്കാൾ, നീണ്ടു മെലിഞ്ഞ ചിറക് കൂടുതൽ ഉയർത്തി.",
    "Thin wings had less drag than thick ones, and a curve with its high point near the front beat a simple arc.":
        "കട്ടിയുള്ള ചിറകുകളേക്കാൾ നേർത്തവയ്ക്ക് വായുവിന്റെ പ്രതിരോധം കുറവായിരുന്നു, ഏറ്റവും ഉയർന്ന ഭാഗം മുൻവശത്തോടടുത്തുള്ള വളവ് ഒരു സാധാരണ ചാപത്തെ തോൽപ്പിച്ചു.",
    "Now the bicycle shop could answer the dunes. Lilienthal's tables, it turned out, were largely sound for the wing he had measured.":
        "ഇനി മണൽക്കുന്നുകളുടെ ചോദ്യത്തിന് സൈക്കിൾ കടയ്ക്ക് ഉത്തരം നൽകാം. ലിലിയെന്താളിന്റെ പട്ടികകൾ, അദ്ദേഹം അളന്ന ചിറകിന് മിക്കവാറും ശരിയായിരുന്നു.",
    "But his test wing was long and narrow, its span about six and a half times its depth. The Wrights' 1901 wing was a little over three times, and it lifted less.":
        "പക്ഷേ അദ്ദേഹത്തിന്റെ പരീക്ഷണച്ചിറക് നീണ്ടു മെലിഞ്ഞതായിരുന്നു, അതിന്റെ നീളം വീതിയുടെ ഏകദേശം ആറര മടങ്ങ്. റൈറ്റ് സഹോദരന്മാരുടെ ആയിരത്തി തൊള്ളായിരത്തി ഒന്നിലെ ചിറകിന് അത് മൂന്ന് മടങ്ങിൽ അല്പം കൂടുതൽ മാത്രം, അത് കുറച്ചേ ഉയർത്തിയുള്ളൂ.",
    "Engineers call that ratio the aspect ratio. The old tables only held for wings shaped like Lilienthal's.":
        "ഈ അനുപാതത്തെ എഞ്ചിനീയർമാർ ആസ്പെക്റ്റ് റേഷ്യോ എന്നു വിളിക്കുന്നു. പഴയ പട്ടികകൾ ലിലിയെന്താളിന്റേതു പോലുള്ള ചിറകുകൾക്ക് മാത്രമേ ശരിയായിരുന്നുള്ളൂ.",
    "And the old constant was too big. Working back from their own glider measurements, the brothers put the true value at about two-thirds of the old one.":
        "പഴയ സ്ഥിരാങ്കം വളരെ വലുതുമായിരുന്നു. സ്വന്തം ഗ്ലൈഡർ അളവുകളിൽ നിന്ന് പിന്നോട്ടു കണക്കുകൂട്ടി, യഥാർത്ഥ മൂല്യം പഴയതിന്റെ ഏകദേശം മൂന്നിൽ രണ്ടാണെന്ന് സഹോദരന്മാർ കണ്ടെത്തി.",
    "That alone made every prediction about one and a half times too high.":
        "അതുകൊണ്ടു മാത്രം, ഓരോ പ്രവചനവും ഏകദേശം ഒന്നര മടങ്ങ് കൂടുതലായി.",
    "Years later they wrote that they'd set out with absolute faith in the existing scientific data. Then they were driven to doubt one thing after another.":
        "നിലവിലുള്ള ശാസ്ത്രീയ വിവരങ്ങളിൽ പൂർണ്ണ വിശ്വാസത്തോടെയാണ് തങ്ങൾ തുടങ്ങിയതെന്ന് വർഷങ്ങൾക്കു ശേഷം അവർ എഴുതി. പിന്നീട് ഓരോന്നിനെയായി സംശയിക്കേണ്ടി വന്നു.",
    "In 1902 they went back to the dunes with a glider built from their own tables. Its wings spanned thirty-two feet, long and narrow.":
        "ആയിരത്തി തൊള്ളായിരത്തി രണ്ടിൽ, സ്വന്തം പട്ടികകൾ വെച്ചുണ്ടാക്കിയ ഒരു ഗ്ലൈഡറുമായി അവർ മണൽക്കുന്നുകളിലേക്ക് മടങ്ങി. നീണ്ടു മെലിഞ്ഞ അതിന്റെ ചിറകുകൾക്ക് മുപ്പത്തിരണ്ടടി നീളമുണ്ടായിരുന്നു.",
    "Between September and October they made somewhere between seven hundred and a thousand glides. The longest went more than six hundred and twenty feet, in twenty-six seconds.":
        "സെപ്റ്റംബറിനും ഒക്ടോബറിനുമിടയിൽ, എഴുനൂറിനും ആയിരത്തിനുമിടയിൽ പറക്കലുകൾ അവർ നടത്തി. ഏറ്റവും നീണ്ടത് ഇരുപത്താറ് സെക്കൻഡിൽ അറുനൂറ്റിയിരുപത് അടിയിലധികം പോയി.",
    "On the seventeenth of December, 1903, they flew under power.":
        "ആയിരത്തി തൊള്ളായിരത്തി മൂന്ന് ഡിസംബർ പതിനേഴിന്, എഞ്ചിന്റെ ശക്തിയിൽ അവർ പറന്നു.",
    "The box is the part that stuck. NASA's Ames research center has the largest wind tunnels in the world, now run by the U.S. Air Force.":
        "ആ പെട്ടിയാണ് നിലനിന്ന ഭാഗം. നാസയുടെ എയിംസ് ഗവേഷണ കേന്ദ്രത്തിലാണ് ലോകത്തിലെ ഏറ്റവും വലിയ വിൻഡ് ടണലുകൾ, ഇപ്പോൾ അവ നടത്തുന്നത് യുഎസ് എയർ ഫോഴ്സ് ആണ്.",
    "Its biggest test section is eighty by a hundred and twenty feet, wide enough for a full-size Boeing seven three seven. Its opening is more than five thousand times the Wrights'.":
        "അതിലെ ഏറ്റവും വലിയ പരീക്ഷണ ഭാഗം എൺപത് അടി ഗുണം നൂറ്റിയിരുപത് അടി, പൂർണ്ണ വലിപ്പമുള്ള ഒരു ബോയിംഗ് സെവൻ ത്രീ സെവൻ കൊള്ളാൻ മാത്രം വിശാലം. അതിന്റെ പ്രവേശനഭാഗം റൈറ്റ് സഹോദരന്മാരുടേതിന്റെ അയ്യായിരത്തിലധികം മടങ്ങാണ്.",
    "In Formula One, wind tunnel time is rationed. The teams at the top of the championship get less of it, and the teams at the bottom get more.":
        "ഫോർമുല വണ്ണിൽ, വിൻഡ് ടണൽ സമയം റേഷൻ ചെയ്താണ് നൽകുന്നത്. ചാമ്പ്യൻഷിപ്പിൽ മുന്നിലുള്ള ടീമുകൾക്ക് കുറവും, പിന്നിലുള്ളവർക്ക് കൂടുതലും കിട്ടും.",
    "And the Burj Khalifa was reshaped after each round of wind tunnel tests, to break up the wind's push on the tower.":
        "ഗോപുരത്തിന്മേലുള്ള കാറ്റിന്റെ തള്ളൽ ചിതറിക്കാൻ, ഓരോ ഘട്ടം വിൻഡ് ടണൽ പരീക്ഷണത്തിനു ശേഷവും ബുർജ് ഖലീഫയുടെ രൂപം മാറ്റിയെടുത്തു.",
    "Each of them still uses the brothers' trick. Measure the model in wind you control, and trust the measurement over the table.":
        "ഇവയെല്ലാം ഇന്നും ആ സഹോദരന്മാരുടെ തന്ത്രം ഉപയോഗിക്കുന്നു. നിയന്ത്രിക്കാവുന്ന കാറ്റിൽ മാതൃക അളക്കുക, പട്ടികയേക്കാൾ അളവിനെ വിശ്വസിക്കുക.",
    "You can build the same test yourself. Tape a cardboard box open at both ends in front of a box fan, and that's your tunnel.":
        "ഇതേ പരീക്ഷണം നിങ്ങൾക്കും ഉണ്ടാക്കാം. ഇരുവശവും തുറന്ന ഒരു കാർഡ്ബോർഡ് പെട്ടി ഒരു ഫാനിനു മുന്നിൽ ഒട്ടിച്ചുവെച്ചാൽ, അതാണ് നിങ്ങളുടെ ടണൽ.",
    "Balance a ruler on a pencil across the top. Hang a curved card wing from one end, and a flat card facing the wind from the other.":
        "മുകളിൽ കുറുകെ ഒരു പെൻസിലിന്മേൽ ഒരു റൂളർ ബാലൻസ് ചെയ്യുക. ഒരറ്റത്ത് വളഞ്ഞ ഒരു കാർഡ് ചിറകും, മറ്റേ അറ്റത്ത് കാറ്റിനു നേരെ ഒരു പരന്ന കാർഡും തൂക്കിയിടുക.",
    "Tilt the wing, or swap in a longer, narrower wing of the same area, and watch which way the ruler tips.":
        "ചിറക് ചരിക്കുക, അല്ലെങ്കിൽ ഒരേ വിസ്തീർണമുള്ള നീണ്ടു മെലിഞ്ഞ മറ്റൊരു ചിറക് പകരം വെക്കുക, എന്നിട്ട് റൂളർ ഏതു വശത്തേക്ക് ചായുന്നു എന്ന് നോക്കുക.",
    "A box six feet long, a fan, and a few hacksaw blades. That was enough to find the error in the numbers every designer trusted.":
        "ആറടി നീളമുള്ള ഒരു പെട്ടി, ഒരു ഫാൻ, കുറച്ച് ഹാക്സോ ബ്ലേഡുകൾ. എല്ലാ രൂപകൽപ്പനക്കാരും വിശ്വസിച്ച കണക്കുകളിലെ തെറ്റ് കണ്ടെത്താൻ അതു മതിയായിരുന്നു.",
    "If you enjoyed this story, please like the video, and subscribe for more of the lesser-known human stories behind science, engineering and math.":
        "ഈ കഥ ഇഷ്ടപ്പെട്ടെങ്കിൽ, ദയവായി വീഡിയോ ലൈക്ക് ചെയ്യുക, ശാസ്ത്രത്തിനും എഞ്ചിനീയറിംഗിനും ഗണിതത്തിനും പിന്നിലെ അധികം അറിയപ്പെടാത്ത മനുഷ്യകഥകൾക്കായി സബ്സ്ക്രൈബ് ചെയ്യുക.",
}

# ---------------------------------------------------------------- on-screen words
UI = {
    "Otto Lilienthal, German glider pioneer": "ഓട്ടോ ലിലിയെന്താൾ, ജർമ്മൻ ഗ്ലൈഡർ പ്രതിഭ",
    "aspect ratio": "ആസ്പെക്റ്റ് റേഷ്യോ",
    "the Smeaton coefficient": "സ്മീറ്റൺ ഗുണാങ്കം",
    "1 ft": "1 അടി", "16 in square": "16 ഇഞ്ച് സമചതുരം", "1900": "1900", "1901": "1901", "22 ft": "22 അടി",
    "6 ft · a fan · hacksaw blades": "6 അടി · ഒരു ഫാൻ · ഹാക്സോ ബ്ലേഡുകൾ",
    "Burj Khalifa · reshaped after each round of tests": "ബുർജ് ഖലീഫ · ഓരോ പരീക്ഷണത്തിനു ശേഷവും രൂപം മാറ്റി",
    "Kill Devil Hills, North Carolina": "കിൽ ഡെവിൾ ഹിൽസ്, നോർത്ത് കരോലിന",
    "Lilienthal's test wing": "ലിലിയെന്താളിന്റെ പരീക്ഷണച്ചിറക്",
    "NASA Ames · 80 by 120 ft test section": "നാസ എയിംസ് · 80 × 120 അടി പരീക്ഷണ ഭാഗം",
    "Octave Chanute": "ഒക്ടേവ് ഷന്യൂട്ട്", "Orville": "ഓർവിൽ", "Wilbur": "വിൽബർ",
    "Western Society of Engineers · Chicago": "വെസ്റ്റേൺ സൊസൈറ്റി ഓഫ് എഞ്ചിനീയേഴ്സ് · ഷിക്കാഗോ",
    "about 6 ft": "ഏകദേശം 6 അടി", "angle to the wind": "കാറ്റിനോടുള്ള കോൺ", "area": "വിസ്തീർണം",
    "balance": "തുലാസ്",
    "between 700 and 1,000 · Sept to Oct 1902": "700–1,000 · 1902 സെപ്റ്റം.–ഒക്ടോ.",
    "constant": "സ്ഥിരാങ്കം", "curved wing": "വളഞ്ഞ ചിറക്", "flat plate": "പരന്ന തകിട്",
    "flat plates: push": "പരന്ന തകിടുകൾ: തള്ളൽ",
    "if the table is right: the wheel holds still": "പട്ടിക ശരിയെങ്കിൽ: ചക്രം അനങ്ങില്ല",
    "lift coefficient": "ലിഫ്റ്റ് ഗുണാങ്കം", "lift tables · Lilienthal": "ലിഫ്റ്റ് പട്ടികകൾ · ലിലിയെന്താൾ",
    "lift": "ലിഫ്റ്റ്", "lifted less than their sums": "കണക്കിലും കുറവ് ഉയർന്നു",
    "long and narrow": "നീണ്ടു മെലിഞ്ഞത്", "measured": "അളന്നത്",
    "measured: the wheel swings round": "അളന്നത്: ചക്രം തിരിഞ്ഞു",
    "nearly 50 measured from 0 to 45 degrees, every 2.5 degrees":
        "അമ്പതോളം എണ്ണം 0 മുതൽ 45 ഡിഗ്രി വരെ, ഓരോ 2.5 ഡിഗ്രിയിലും അളന്നു",
    "predicted": "പ്രവചിച്ചത്", "riding this way": "ഈ ദിശയിൽ ഓടിക്കുന്നു", "short and wide": "നീളം കുറഞ്ഞ് വീതിയേറിയത്",
    "speed squared": "വേഗത്തിന്റെ വർഗം", "test wing: lift": "പരീക്ഷണച്ചിറക്: ലിഫ്റ്റ്",
    "the Wrights' 1901 wing": "റൈറ്റ് സഹോദരന്മാരുടെ 1901 ചിറക്",
    "the Wrights' box, to scale": "റൈറ്റ് പെട്ടി, അതേ അനുപാതത്തിൽ",
    "the constant": "സ്ഥിരാങ്കം", "the glider": "ഗ്ലൈഡർ", "the tables": "പട്ടികകൾ",
    "times the opening of the Wrights' box": "മടങ്ങ് (റൈറ്റ് പെട്ടിയുടെ)",
    "try it yourself": "സ്വയം പരീക്ഷിക്കൂ",
    "used since the 1700s · named for John Smeaton": "1700-കൾ മുതൽ ഉപയോഗത്തിൽ · ജോൺ സ്മീറ്റന്റെ പേരിൽ",
    "wind tunnel time, by championship place": "വിൻഡ് ടണൽ സമയം, ചാമ്പ്യൻഷിപ്പ് സ്ഥാനമനുസരിച്ച്",
    "Measure the model in wind you control,": "നിയന്ത്രിക്കാവുന്ന കാറ്റിൽ മാതൃക അളക്കുക,",
    "Men would not fly in a thousand years.": "ആയിരം വർഷത്തിനുള്ളിൽ മനുഷ്യൻ പറക്കില്ല.",
    "and trust the measurement over the table.": "പട്ടികയേക്കാൾ അളവിനെ വിശ്വസിക്കുക.",
    "“Having set out with absolute faith in the existing scientific data,":
        "“നിലവിലുള്ള ശാസ്ത്രീയ വിവരങ്ങളിൽ പൂർണ്ണ വിശ്വാസത്തോടെ",
    "we were driven to doubt one thing after another …”": "തുടങ്ങിയ ഞങ്ങൾക്ക് ഓരോന്നിനെയായി സംശയിക്കേണ്ടി വന്നു …”",
    "“the published figures don't match the glider”": "“പ്രസിദ്ധീകരിച്ച കണക്കുകൾ ഗ്ലൈഡറുമായി ഒത്തുപോകുന്നില്ല”",
    "1901 glider, flown as a kite · schematic, proportions approximate":
        "1901 ഗ്ലൈഡർ, പട്ടമായി പറത്തിയത് · രേഖാചിത്രം, അനുപാതങ്ങൾ ഏകദേശം",
    "Orville and Wilbur Wright, The Century Magazine, September 1908":
        "ഓർവിൽ, വിൽബർ റൈറ്റ്, ദ സെഞ്ചുറി മാഗസിൻ, 1908 സെപ്റ്റംബർ (മലയാള പരിഭാഷ)",
    "Wilbur, as Orville remembered it years later (other tellings: not within our lifetime)":
        "വിൽബർ, വർഷങ്ങൾക്കു ശേഷം ഓർവിൽ ഓർത്തത് (മറ്റൊരു രൂപം: നമ്മുടെ ജീവിതകാലത്ത് ഇല്ല)",
    "civil engineer · Progress in Flying Machines, 1894": "സിവിൽ എഞ്ചിനീയർ · Progress in Flying Machines, 1894",
    "exact flow around a curved wing (illustration)": "വളഞ്ഞ ചിറകിനു ചുറ്റുമുള്ള കൃത്യമായ ഒഴുക്ക് (ചിത്രീകരണം)",
    "our summary, not a quotation": "ഞങ്ങളുടെ സംഗ്രഹം, ഉദ്ധരണിയല്ല",
    "same area": "ഒരേ വിസ്തീർണം",
    "schematic curves from modern thin-wing theory, not the Wrights' own numbers":
        "ആധുനിക സിദ്ധാന്തത്തിൽ നിന്നുള്ള രേഖാചിത്രം, റൈറ്റ് സഹോദരന്മാരുടെ സ്വന്തം അളവുകളല്ല",
    "schematic of the lift balance (after NASA Glenn)": "ലിഫ്റ്റ് തുലാസിന്റെ രേഖാചിത്രം (നാസ ഗ്ലെൻ ആധാരം)",
    "schematic, proportions approximate · fan belt-driven from the shop's engine":
        "രേഖാചിത്രം, അനുപാതങ്ങൾ ഏകദേശം · കടയിലെ എഞ്ചിൻ ബെൽറ്റ് വഴി ഫാൻ ഓടിച്ചു",
    "schematic, proportions approximate": "രേഖാചിത്രം, അനുപാതങ്ങൾ ഏകദേശം",
    "schematic, seen from above · Dayton, autumn 1901": "രേഖാചിത്രം, മുകളിൽ നിന്ന് · ഡേറ്റൺ, 1901 ശരത്കാലം",
    "schematic: the leaders get less, the last teams more": "രേഖാചിത്രം: മുന്നിലുള്ളവർക്ക് കുറവ്, പിന്നിലുള്ളവർക്ക് കൂടുതൽ",
    "silhouette stylised, not a likeness": "ശൈലീകൃത രൂപരേഖ, ഛായാചിത്രമല്ല",
    "silhouettes stylised, not likenesses": "ശൈലീകൃത രൂപരേഖകൾ, ഛായാചിത്രങ്ങളല്ല",
    "box fan": "ഫാൻ", "cardboard box, open at both ends": "ഇരുവശവും തുറന്ന കാർഡ്ബോർഡ് പെട്ടി",
    "ruler on a pencil": "പെൻസിലിന്മേൽ റൂളർ", "card wing": "കാർഡ് ചിറക്", "flat card": "പരന്ന കാർഡ്",
}
wof.ML.update(NARRATION)
wof.ML.update(UI)
for k, v in UI.items():
    assert k == v or wof.is_ml(v) or k in ("1900", "1901"), k

CHAPTERS_ML = ["കാണാതായ ലിഫ്റ്റ്", "മണൽക്കുന്നുകൾ", "സമവാക്യം", "ഒരു സൈക്കിൾ", "പെട്ടി", "തുലാസ്", "200 ചിറകുകൾ",
               "ഉത്തരം", "1902", "ഇന്ന്", "സ്വയം പരീക്ഷിക്കൂ", "വീണ്ടും പെട്ടി"]

# MathTex strings that carry English words (everything else stays LaTeX)
MLTEX = {
    r"\text{18 September } 1901": "1901 സെപ്റ്റംബർ 18",
    r"200+\ \text{surfaces}": "200+ പ്രതലങ്ങൾ",
    r"622\tfrac{1}{2}\ \text{ft in } 26\ \text{s}": "26 സെക്കൻഡിൽ 622½ അടി",
    r"\text{17 December } 1903": "1903 ഡിസംബർ 17",
}


# ---------------------------------------------------------------- helpers in Malayalam (patched into the v2 module)
def _ml_text(text, size, color, slant=NORMAL, weight=NORMAL, scale=0.95):
    t = wof.tr(text)
    if wof.is_ml(t):
        return Text(t, font=ML_SERIF, font_size=size * scale, color=color, weight=weight)   # no Malayalam italic
    return Text(t, font=v2.DARK_SERIF, font_size=size, color=color, slant=slant, weight=weight)


def _fit(m, w):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def caps_ml(text, size=22, color=v2.FG, spacing=0.06, weight=NORMAL):
    t = wof.tr(text)
    if wof.is_ml(t):   # Malayalam needs more size to read; never wider than the English layout allows
        return _fit(Text(t, font=ML_SERIF, font_size=size * 1.2, color=color, weight=weight), 4.4)
    return v2.__dict__["_caps_en"](text, size, color, spacing, weight)


def tag_ml(text, size=13, color=v2.FAINT):
    return _ml_text(text, size, color, slant=ITALIC, scale=1.2)


def callout_ml(text, color=v2.GOLD, size=30):
    t = _ml_text(text, size, color, slant=ITALIC)
    rule = Line(t.get_corner(DOWN + LEFT), t.get_corner(DOWN + np.array([1, 0, 0])), color=color,
                stroke_width=1.5).shift(DOWN * 0.1)
    return VGroup(t, rule)


def serif_ml(text, size=24, color=v2.FG, italic=False, bold=False):
    return _fit(_ml_text(text, size, color, slant=ITALIC if italic else NORMAL, weight=BOLD if bold else NORMAL), 11.0)


def mathtex_ml(*tex, **kw):
    s = "".join(tex)
    size, color = kw.get("font_size", 48), kw.get("color", v2.FG)
    if s in MLTEX:
        return Text(MLTEX[s], font=ML_SERIF, font_size=size * 0.62, color=color)
    m = re.fullmatch(r"(\d+)\\ \\text\{glides\}", s)
    if m:
        return Text(f"{m.group(1)} പറക്കലുകൾ", font=ML_SERIF, font_size=size * 0.62, color=color)
    m = re.fullmatch(r"(\d+)\\ \\text\{ft\}", s)
    if m:
        return Text(f"{m.group(1)} അടി", font=ML_SERIF, font_size=size * 0.62, color=color)
    return _MathTex(*tex, **kw)


v2._caps_en = v2.caps
v2.caps, v2.tag, v2.callout, v2.serif, v2.MathTex = caps_ml, tag_ml, callout_ml, serif_ml, mathtex_ml


# ---------------------------------------------------------------- the scene
class WindTunnelV2ML(v2.WindTunnelV2):
    CHAPTERS = CHAPTERS_ML
    # Malayalam speech runs about 40 % longer than the English at the voice's pace, so the silences between beats
    # are shorter than the English episode's 1.75 s (the 0.7 s DarkScene breath is still the floor).
    LONG_GAP = 1.1
    DATE_GAP = 1.3

    def say(self, text, gap=None):
        assert text in NARRATION, text[:60]
        self._beat_en = text
        super().say(text, gap=gap)

    def cue(self, upto):
        """As DarkScene.cue, timed from the same number of opening sentences of the Malayalam beat."""
        import soundfile as sf
        n = len(re.findall(r"[.?!](?=\s|$)", upto.strip()))
        if USE_EL:      # ElevenLabs' word timings give the end of the n-th sentence directly
            words = _EL[el_key(NARRATION[self._beat_en])]["words"]
            ends = [w["end"] for w in words if w["text"][-1] in ".?!"]
            t = getattr(self, "_line_start", self.renderer.time) + ends[max(1, n) - 1] + 0.05
            if t - self.renderer.time > 0.03:
                self.wait(t - self.renderer.time)
            return
        sents = re.split(r"(?<=[.?!])\s+", NARRATION[self._beat_en].strip())
        prefix = " ".join(sents[:max(1, n)])
        path, _ = wof.speak_ml(prefix)
        a, sr = sf.read(path)
        a = a.mean(axis=1) if a.ndim > 1 else a
        nz = np.nonzero(np.abs(a) > 1e-3)[0]
        t = getattr(self, "_line_start", self.renderer.time) + ((nz[-1] / sr) if len(nz) else len(a) / sr) + 0.05
        if t - self.renderer.time > 0.03:
            self.wait(t - self.renderer.time)


class WindTunnelV2MLThumb(Scene):
    """Malayalam thumbnail: the v2 template-B composition with the hook in Malayalam ('മൂന്നിൽ രണ്ടും / കാണാനില്ല',
    two-thirds missing)."""

    def construct(self):
        self.camera.background_color = v2.DARK_BG
        g = v2._thumb(["Two-Thirds", "Missing"])
        words, ul = g[4], g[5]
        ml = VGroup(Text("മൂന്നിൽ രണ്ടും", font=ML_SERIF, font_size=80, color=v2.FG, weight=BOLD),
                    Text("കാണാനില്ല", font=ML_SERIF, font_size=80, color=v2.FG, weight=BOLD)) \
            .arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        if ml.width > 5.8:
            ml.scale_to_fit_width(5.8)
        ml.move_to(words)
        new_ul = Line(ml[1].get_corner(DOWN + LEFT), ml[1].get_corner(DOWN + np.array([1, 0, 0])),
                      color=v2.STRUCT_ACTIVE, stroke_width=5).shift(DOWN * 0.18)
        g.remove(words, ul)
        self.add(v2.dot_grid(), g, ml, new_ul)
