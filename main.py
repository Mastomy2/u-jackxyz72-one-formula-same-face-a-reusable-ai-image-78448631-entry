import os

TEXT = """SAME FACE FORMULA:paste FACE+STYLE+LIGHT verbatim;change only [SLOTS].
FACE Mara Voss,32:long oval,high cheekbones,wide-set almond hazel eyes(1 eye apart),low straight brows,narrow nose,small mouth/full lower lip,cleft chin,olive skin+pores,3-mole triangle left cheek,black centre-part,widow's peak.
STYLE+LIGHT:photo editorial 85mm f/2.8,teal/rust/cream only,matte grain;3200K key left 45deg,teal rim right,low contrast,catchlight 10h.
TEMPLATE:[FACE]+[STYLE+LIGHT]+[POSE=3/4,chin level]+[WARDROBE=cream knit]+[SCENE=studio]+[CAMERA=waist-up 4:5],seed 78448631,--cref Mara --cw100.Swap FACE for new character.
NEGATIVE:lookalike,plastic skin,moved moles,changed eyes,warped fingers,neon,flash.
SCENES(same locks):1 cream knit,rainy Lisbon cafe,cup,gaze camera.2 rust coat,dawn ferry,windblown,laughing.3 teal scrubs,hospital corridor,tired half-smile.
CHECK pass/fail:moles+peak?eyes/brows/nose/lips same?key left,rim teal?palette held?5 fingers,grain real?Fail:reject,seed+-1,never edit FACE.
"""

def main():
    for d in ("/output", "output"):
        try:
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(TEXT)
            return
        except OSError:
            continue
    raise SystemExit("cannot write output")

if __name__ == "__main__":
    main()
