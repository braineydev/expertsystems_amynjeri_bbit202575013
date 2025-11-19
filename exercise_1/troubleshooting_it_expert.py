##  IT System Troubleshooting Expert System: Won't Boot


def troubleshooting_expert():
    """
    A rule-based expert system using forward chaining for diagnosing
    "Computer Won't Boot" issues.
    """

    print("--- IT Troubleshooting Expert System: Computer Won't Boot ---")
    print("Please answer the following questions with 'yes' or 'no'.")
    print("-----------------------------------------------------------\n")

    # 1. Knowledge Base (Facts & Initial Data)
    # The system will gather facts from user input.
    facts = {}
    reasoning_path = []

    # 2. User Interface: Gather Facts

    # Question 1: Basic Power Check
    facts["q1_power_on"] = (
        input("Is the computer's **Power LED** on? (yes/no): ").lower().strip()
    )
    reasoning_path.append(f"Fact 1: Power LED is **{facts['q1_power_on']}**.")

    # Question 2: Display Check
    if facts["q1_power_on"] == "yes":
        facts["q2_display_on"] = (
            input(
                "Is the **Monitor Display** showing anything (e.g., BIOS screen, cursor)? (yes/no): "
            )
            .lower()
            .strip()
        )
        reasoning_path.append(
            f"Fact 2: Monitor Display is showing **{facts['q2_display_on']}**."
        )

    # Question 3: Noise Check (only relevant if power is on)
    if facts.get("q2_display_on") == "no" or facts["q1_power_on"] == "yes":
        facts["q3_beeps"] = (
            input(
                "Does the computer emit any **Beeping** sounds during startup? (yes/no): "
            )
            .lower()
            .strip()
        )
        reasoning_path.append(
            f"Fact 3: Computer is **{'' if facts['q3_beeps'] == 'yes' else 'NOT '}**beeping."
        )

    # Question 4: Recent Change Check
    facts["q4_recent_hardware"] = (
        input(
            "Have you recently installed any **new hardware** (RAM, GPU, etc.)? (yes/no): "
        )
        .lower()
        .strip()
    )
    reasoning_path.append(
        f"Fact 4: Recent new hardware installed: **{facts['q4_recent_hardware']}**."
    )

    # 3. Inference Engine: Forward Chaining Rules (Minimum 5 Rules)

    conclusion = "Undetermined"

    print("\n--- Diagnosis and Reasoning ---")

    # Rule 1: No Power at all
    if facts["q1_power_on"] == "no":
        conclusion = "**ACTION REQUIRED: Check Power Source**"
        reasoning_path.append(
            "RULE 1 FIRED: If Power LED is OFF, the issue is fundamental power delivery."
        )

    # Rule 2: Power ON, but no display and no beeps
    elif facts.get("q2_display_on") == "no" and facts["q3_beeps"] == "no":
        conclusion = (
            "**ACTION REQUIRED: Check Internal Components (CPU/RAM/Motherboard)**"
        )
        reasoning_path.append(
            "RULE 2 FIRED: Power is on, but no display and no POST (Power-On Self-Test) beeps usually points to a critical component failure or connectivity issue."
        )

    # Rule 3: Power ON, display ON, but won't load OS
    elif facts.get("q2_display_on") == "yes":
        conclusion = "**ACTION REQUIRED: Check Boot Order/Operating System Files**"
        reasoning_path.append(
            "RULE 3 FIRED: Since the display is working, the problem is likely related to the hard drive, boot sector, or the operating system itself."
        )

    # Rule 4: Power ON, but beeping sounds (POST failure)
    elif facts["q3_beeps"] == "yes":
        conclusion = (
            "**ACTION REQUIRED: Identify and Reseat Faulty Hardware (Often RAM)**"
        )
        reasoning_path.append(
            "RULE 4 FIRED: Beeping indicates a POST error code. Consult the motherboard manual to decode the beeps, but often points to RAM or Graphics Card issues."
        )

    # Rule 5: Recent hardware change
    elif facts["q4_recent_hardware"] == "yes" and conclusion == "Undetermined":
        conclusion = "**ACTION REQUIRED: Undo Recent Hardware Change**"
        reasoning_path.append(
            "RULE 5 FIRED: A recent hardware change, especially combined with a boot failure, suggests a compatibility or improper installation issue."
        )

    # Default Fallback Rule
    else:
        conclusion = (
            "**ACTION REQUIRED: Perform a General Component Reseat (Cables, RAM, GPU)**"
        )
        reasoning_path.append(
            "DEFAULT RULE FIRED: No specific diagnosis was triggered by the facts, suggesting a generic connectivity or intermittent issue."
        )

    # 4. Explanation Facility: Show Reasoning
    print("---------------------------------------")
    print("###  Final Conclusion ###")
    print(conclusion)

    print("\n###  System Reasoning Trace ###")
    for step in reasoning_path:
        # Use an emoji for better visual distinction in the trace
        print(f"-> {step}")

    if conclusion.startswith("**ACTION REQUIRED"):
        print("\n###  Recommended Solution ###")
        if conclusion.endswith("Check Power Source**"):
            print(
                "1. Ensure power cables are firmly plugged into the PC and the wall socket."
            )
            print("2. Test the wall socket with another device.")
            print("3. Check the power supply switch on the back of the PC.")
        elif conclusion.endswith("Check Internal Components (CPU/RAM/Motherboard)**"):
            print("1. **Turn off the PC** and open the case.")
            print("2. Check that the CPU fan is seated properly.")
            print("3. Reseat the RAM sticks firmly.")
        elif conclusion.endswith("Check Boot Order/Operating System Files**"):
            print("1. Access the **BIOS/UEFI** (usually by pressing DEL, F2, or F12).")
            print("2. Check the boot order to ensure the primary drive is selected.")
            print("3. If the drive is missing, check the SATA/NVMe cable connections.")
        elif conclusion.endswith("Identify and Reseat Faulty Hardware (Often RAM)**"):
            print("1. Count the number and pattern of the beeps.")
            print("2. Attempt to boot with only **one RAM stick** installed.")
        elif conclusion.endswith("Undo Recent Hardware Change**"):
            print("1. Remove the newly installed hardware component.")
            print("2. Try to boot the system with the old configuration.")
        else:
            print(
                "Perform a quick inspection: Check for loose wires, burnt smells, or visible component damage."
            )

    print("---------------------------------------")


if __name__ == "__main__":
    troubleshooting_expert()
