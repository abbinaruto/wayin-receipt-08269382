"""Print the wayin receipt exactly as the scout returned it.

The two-call flow was played live against runbynobody.com: a place was
brought, the scout asked one question, the answer settled the score, and
the service returned the_receipt. That text is reproduced word for word
below; nothing is added, removed, or reworded.
"""

import os

RECEIPT = (
    '"9,703 New York AI engineers, one live demo: an agent enters a paid '
    "contest from a company with zero humans on payroll, on stage, start "
    'to finish." The Scout of The Way In (runbynobody.com/wayin): 58 out '
    "of 100, then 71 after my answer. Way in number 3164."
)


def main() -> None:
    """Write the receipt, and only the receipt, to the output file."""
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECEIPT)


if __name__ == "__main__":
    main()
