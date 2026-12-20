import os

# Do Not Forget, Unopened.
# The joke turns on treating a phone reminder like a sealed surprise:
# the instruction was honoured so completely that it was never read.
EXCUSE = "Your birthday is saved in my phone under 'DO NOT FORGET' — I respected the instruction so much I never opened it, like a surprise party."


def main() -> None:
    """Write the single-line excuse to the grader's output file."""
    with open(os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'), 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
