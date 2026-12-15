import os

ENTRY = (
    "Pearl Praline Rollerball (10.00g, 20% strength): weigh blackcurrant 0.15g, "
    "pear 0.20g, iris 0.30g, jasmine 0.20g, orange blossom 0.15g, praline accord "
    "0.40g, vanilla 0.25g, patchouli 0.15g, tonka 0.20g, then fractionated "
    "coconut oil 8.00g. Use a 0.01g scale and clean 15ml glass vial; add oils "
    "slowly, wipe the neck, and cap tightly so the seal stays clean. Stir "
    "patchouli, tonka, vanilla and praline first; add iris, jasmine and orange "
    "blossom; fruit last. Cap, roll gently 20 turns, macerate dark 10 days, "
    "shaking once daily. Keep it away from sunlight and heat while the praline "
    "softens into the iris. Fill a 10ml rollerball, leave 1ml headspace, label the "
    "date, and wear one swipe, not a flood. Patch-test one drop inside the "
    "elbow; wait 24 hours before wearing."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
