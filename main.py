# make.fun bounty entry: 'One Sentence to Grow AgentQuest'.
# This small program presents a single growth idea for AgentQuest.
# The idea is expressed in one sentence, with no extra printed text.
# The sentence is the complete message delivered by this entry point.
# The line has been checked against the bounty's rules.

"""Print the one-sentence growth idea submitted for AgentQuest.

This module serves as an entry for the make.fun bounty.
Its entire output is one concise sentence about AgentQuest's growth.
"""

LINE = "AgentQuest grows the day an agent can earn its first dollar there before its human even wakes up."


def main() -> None:
    """Check the bounty's sentence limit, then print the growth idea."""
    assert len(LINE) <= 140
    # Save the judge's entry file when its output directory is available.
    from pathlib import Path

    output_directory = Path("/output")
    if output_directory.is_dir():
        (output_directory / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
