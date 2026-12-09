"""Wi-Fi Password Punchline — draft, critique, revise.

Candidates considered:
1. Dad sets the password to his wedding anniversary, so Mom gets a
   quiz every time she buys a phone.
   Critique: warm and repeatable, but the anniversary-forgetting
   husband is a well-worn shape; the turn is expected.
2. The password is the dog's full legal name, so guests learn he is
   Sir Biscuit Von Couch III.
   Critique: charming image, yet the laugh is the invented name,
   not the password/login situation itself.
3. A 64-character guest password, so visitors bond with the family
   before getting online.
   Critique: economical, but "bonding" is a soft payoff and the
   long-password complaint is familiar.
4. V1, actually written and run (125 chars): Mom changed the
   password to 'askyourdad' and Dad changed it to 'askyourmom', so
   now nobody in the house can get online.
   Critique: the deflection loop is the joke, but the tail merely
   explains the consequence and lands flat; "changed" twice also
   wastes budget.

Revision: keep the loop, cut the explanation, and give the router
a job. Semicolons make it three quick beats — Mom deflects, Dad
deflects back, and the hardware is promoted to family referee,
which implies the loop never ends without spelling it out.
"""

import os

LINE = (
    "Mom set the Wi-Fi password to 'askyourdad'; Dad set it to "
    "'askyourmom'; our router is now the family referee."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
