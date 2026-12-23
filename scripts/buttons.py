"""Draws the three contact buttons. Run: python scripts/buttons.py"""
from sketch import *
for name, label, main in (("contact", "Contact me", 1), ("resume", "See my resume", 0), ("linkedin", "LinkedIn", 0)):
    D = Drawing(); w = int(width(label, 36)) + 56; box = rrect(5, 5, w-5, 59, 12)
    if main: D.shape(box, CORAL)
    D.line(box, 0, .6, "c" if main else "i", 4, 1.2, twice=True); D.write(label, w/2, 44, 36, 0, "fk" if main else "fi")
    D.save("btn-"+name, w, 64, label)
