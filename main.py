"""1997 Theme Park Admission.

One funny sentence for the Wi-Fi Dies backup-plan bounty: the living
room becomes a retro theme park, admission is self-charged, and the
fridge gets the full dial-up soundtrack.
"""

import os

# The single judged sentence, kept exactly as written.
ENTRY_TEXT = "If Wi-Fi dies, I declare the living room a 1997 theme park, charge myself admission, and make dial-up noises at the fridge."


def main():
    # Write the sentence to entry.txt in the grader output directory.
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'), 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(ENTRY_TEXT + '\n')


if __name__ == "__main__":
    main()
