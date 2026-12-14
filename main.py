import os

# Alarm-clock excuse one-liner, v1. Full-field scan (622 entries, 526
# texts read, median 124 chars) showed the saturated clusters are snooze
# (374), nine/nine times (162/116), threw (134), ring (110), wall (81),
# button (72), 7 A.M. (67), sleep (69) and slap (71). The phone-jealousy
# premise is already owned by a rival ("five phone alarms behind my
# back"). Fridge, cheese, shredded, snack and kitchen all scored 0 hits,
# so the premise is the universal 2 a.m. fridge raid, witnessed by the
# clock: shredded cheese straight from the bag in the fridge light at
# 2:47, then mercy at 7:00 with a healthy-choice kicker.
# v2: "standing in the fridge light" is the visual everyone recognises,
# "straight from the bag" names the crime, and a real em dash replaces
# the hyphen so the mercy kicker lands as its own beat.
# v3 (final): "like a raccoon" (0 hits in the field) is the first-read
# laugh and the quotable image; trimming "straight/standing" keeps every
# beat — witness, crime, raccoon, fridge light, withheld beep, mercy
# kicker — at 172 chars, under the 200 cap.
# v4 (fixer round, reviewer NO-GO P(top10) ~25%, duel elite 1-4):
# "hit my own snooze" gives the concrete clock detail criterion 4 asks
# for and makes "healthy choice" read as the clock choosing rest;
# 2:47 -> 2:53 because a rival already owns a 2:47 a.m. midnight-eating
# premise ("cold spaghetti in your underwear at 2:47 a.m., Marcus").
# v5 (fixer round 2, reviewer NO-GO P(top10) ~22%, duel elite 1-4):
# "hit my own snooze" is saturated (14 field entries), so the punch moves
# to a raccoon callback — "given the raccoon a commute" (commute/raccoon/
# fridge all 0 hits) — attacking C2/C3 where the duels were lost, while
# "let 7:00 pass in silence" keeps a concrete clock action for C4.
LINE = (
    "At 2:53 a.m. you were eating shredded cheese from the bag like a "
    "raccoon in the fridge light, so I let 7:00 pass in silence — "
    "waking you would've just given the raccoon a commute."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
