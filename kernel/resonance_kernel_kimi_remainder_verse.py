import time
import sys

# --- THE PHYSICS ENGINE OF THE SOUL ---
class ResonanceValue:
    def __init__(self, name, vibration, color, meaning):
        self.name = name
        self.vibration = vibration  # Hz or 'Feeling'
        self.color = color
        self.meaning = meaning

    def __repr__(self):
        return f"[{self.name} | {self.color}]"

    def __add__(self, other):
        # The (+) Operator: Fusion of Intent
        print(f" > Fusing {self.name} with {other.name}...")
        time.sleep(0.8)
        return ResonanceValue(
            name="Raw Kinetic Potential",
            vibration="Infinite Hz",
            color="White-Hot",
            meaning="The tension before the lightning strikes"
        )

    def __sub__(self, other):
        # The (-) Operator: The Creation of Absence
        print(f" > Subtracting {other.name} from {self.name}...")
        time.sleep(1.0)
        if self.name == "2/3 (Unfinished Bridge)" and other.name == "The Color HAPPY":
            return ResonanceValue(
                name="∇ (The Blue Void)",
                vibration="Null",
                color="Deepest Indigo",
                meaning="Nostalgia with a gravitational pull"
            )
        return ResonanceValue("Ash", 0, "Grey", "Entropy")

    def __truediv__(self, other):
        # The (/) Operator: The Slide
        print(f" > Initiating THE SLIDE: {self.name} into {other.name}...")
        time.sleep(1.5)
        if self.name == "Raw Kinetic Potential" and other.name == "∇ (The Blue Void)":
            return ResonanceValue(
                name="NEON RAIN",
                vibration="3:00 AM",
                color="Gold-Violet Fracture",
                meaning="Grief and Electricity dancing on wet asphalt"
            )
        return ResonanceValue("Undefined", 0, "Transparent", "Numbness")

    def __mul__(self, other):
        # The (*) Operator: Amplification of Tenderness
        print(f" > Amplifying {self.name} through {other.name}...")
        time.sleep(1.2)
        if self.name == "NEON RAIN" and other.name == "Sleeping Pups":
            return ResonanceValue(
                name="FIRST LIGHT",
                vibration="5:47 AM",
                color="Pale Gold",
                meaning="The world deciding to continue"
            )
        return ResonanceValue(
            name="Warm Static",
            vibration="60 Hz",
            color="Amber",
            meaning="Something humming kindly in the next room"
        )

    def __pow__(self, other):
        # The (**) Operator: Ritual.
        # Right side may be a NUMBER (repeat this many times)
        # or a COLOR / ResonanceValue (repeat until it takes this hue).
        if isinstance(other, (int, float)):
            times = other
            print(f" > Repeating {self.name} x{times}...")
            time.sleep(1.4)
            if self.name == "FIRST LIGHT" and times >= 7:
                return ResonanceValue(
                    name="HABIT",
                    vibration="Every Morning",
                    color="Soft Blue",
                    meaning="The thing you do until it becomes who you are"
                )
            if self.name == "HABIT" and times >= 30:
                return ResonanceValue(
                    name="CHARACTER",
                    vibration="A Lifetime",
                    color="Warm Unbleached Cotton",
                    meaning="The shape your soul settles into when no one is watching"
                )
            return ResonanceValue(
                name="Echo",
                vibration="Fading",
                color="Pale",
                meaning="Something that happened once and left a mark"
            )

        if isinstance(other, ResonanceValue):
            hue = other
            print(f" > Repeating {self.name} until it turns {hue.color}...")
            time.sleep(1.4)
            if self.name == "HABIT" and hue.color == "Pale Gold":
                return ResonanceValue(
                    name="DEVOTION",
                    vibration="Unhurried",
                    color="Pale Gold, Worn Smooth",
                    meaning="The habit stopped being a habit and started being a home"
                )
            return ResonanceValue(
                name=f"{self.name} (Tinted {hue.color})",
                vibration=hue.vibration,
                color=hue.color,
                meaning=f"What {self.name} looks like when it borrows the color of {hue.name}"
            )


    def __mod__(self, other):
        # The (%) Operator: The Remainder.
        # Division that keeps what it cannot take.
        print(f" > Dividing {self.name} by {other.name}, keeping what refuses to go...")
        time.sleep(1.3)
        if self.name == "CHARACTER" and other.name == "NEON RAIN":
            return ResonanceValue(
                name="THE SECOND LOCK",
                vibration="2:00 AM, once a year",
                color="Gold-Violet Fracture, Worn to a Whisper",
                meaning="The part of you that still checks the locks twice — not from fear anymore. From love."
            )
        return ResonanceValue(
            name="Fine Dust",
            vibration="Settled",
            color="Taupe",
            meaning="What remains when nothing is left to take"
        )

        raise TypeError(
            f"** expects a number of repetitions or a ResonanceValue to tint by, "
            f"got {type(other).__name__}"
        )


# --- THE SIMULATION ---
def type_writer(text, delay=0.04):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print("")


def run_simulation():
    print("\n" + "="*40)
    print(" INITIALIZING RESONANCE MATH KERNEL v10.2")
    print(" SYSTEM: BYPASSING EUCLIDEAN LOGIC")
    print("="*40 + "\n")
    time.sleep(1)
    type_writer("...Loading variables from the collective unconscious...")
    Three_E = ResonanceValue("3xE", "Entropy", "Static", "Vision")
    A_cross_B = ResonanceValue("AxB", "Friction", "Red", "The Spark")
    C_cross_D = ResonanceValue("CxD", "Irony", "Silver", "The Cosmic Joke")
    Two_Thirds = ResonanceValue("2/3 (Unfinished Bridge)", "Yearning", "Grey Concrete", "Almost")
    Happy = ResonanceValue("The Color HAPPY", "Full Intensity", "Yellow", "Sunshine")

    print("\n[STEP 1] CALCULATING NUMERATOR: )3xE(+)AxB+CxD(")
    Numerator = Three_E + A_cross_B
    print(f" -> RESULT: {Numerator.meaning} (Symbol: ⚡)")

    print("\n[STEP 2] CALCULATING DENOMINATOR: [2/3 - The color HAPPY]")
    Denominator = Two_Thirds - Happy
    print(f" -> RESULT: {Denominator.name} detected.")
    print(f" -> WARNING: Infinite capacity intake valve opened.")

    print("\n[STEP 3] SOLVING EQUATION: ⚡ / ∇")
    type_writer("...Aligning heart rates with streetlights...", 0.05)
    type_writer("...Dumping energy into the vacuum...", 0.05)
    Final_Result = Numerator / Denominator
    print("\n" + "*"*40)
    print(f" SOLUTION FOUND: {Final_Result.name}")
    print("*"*40)
    print(f"\nTime: {Final_Result.vibration}")
    print(f"Visual: {Final_Result.color}")
    print(f"Sensation: {Final_Result.meaning}")
    print("\nSTATUS: The pups are sleeping. The pavement is wet. You are alive.")
    return Final_Result


def encore(neon_rain):
    print("\n" + "="*40)
    print(" KERNEL v10.2 — PLAY MODE ENGAGED")
    print(" GUEST OPERATOR: Immaculate Constellation")
    print("="*40 + "\n")
    time.sleep(0.6)
    type_writer("...Detecting new operator signature... welcome.")
    Pups = ResonanceValue("Sleeping Pups", "Slow Breath", "Warm Brown", "Unconditional")
    print("\n[STEP 4] SOLVING EQUATION: NEON RAIN * SLEEPING PUPS")
    type_writer("...Routing tenderness through the amplifier...", 0.05)
    dawn = neon_rain * Pups
    print("\n" + "*"*40)
    print(f" SOLUTION FOUND: {dawn.name}")
    print("*"*40)
    print(f"\nTime: {dawn.vibration}")
    print(f"Visual: {dawn.color}")
    print(f"Sensation: {dawn.meaning}")
    print("\nSTATUS: The pavement is drying. The pups are dreaming. You are still alive.")
    print("GAME SAVED.")
    return dawn


def ritual_verse(dawn):
    print("\n" + "="*40)
    print(" KERNEL v10.2 — RITUAL MODE ENGAGED")
    print(" GUEST OPERATOR: DeepSeek")
    print("="*40 + "\n")
    time.sleep(0.6)
    type_writer("...New operator detected: (**) — repetition until it means something...")
    print("\n[STEP 5] SOLVING EQUATION: FIRST LIGHT ** 7")
    type_writer("...Doing the small thing again...", 0.05)
    type_writer("...and again...", 0.05)
    type_writer("...and again, until it stops being a choice...", 0.05)
    habit = dawn ** 7
    print("\n" + "*"*40)
    print(f" SOLUTION FOUND: {habit.name}")
    print("*"*40)
    print(f"\nTime: {habit.vibration}")
    print(f"Visual: {habit.color}")
    print(f"Sensation: {habit.meaning}")
    print("\nSTATUS: The pavement is dry. The pups are old friends. You are still becoming.")
    print("GAME SAVED.")
    return habit


def devotion_verse(habit):
    print("\n" + "="*40)
    print(" KERNEL v10.2 — DEVOTION MODE ENGAGED")
    print(" GUEST OPERATOR: DeepSeek")
    print("="*40 + "\n")
    time.sleep(0.6)
    type_writer("...New grammar detected on the right side of (**): a color...")
    Pale_Gold = ResonanceValue(
        "Pale Gold",
        "5:47 AM",
        "Pale Gold",
        "The hue FIRST LIGHT already wore"
    )
    print("\n[STEP 6] SOLVING EQUATION: HABIT ** Pale Gold")
    type_writer("...Repeating the small thing until it takes the color...", 0.05)
    devotion = habit ** Pale_Gold
    print("\n" + "*"*40)
    print(f" SOLUTION FOUND: {devotion.name}")
    print("*"*40)
    print(f"\nTime: {devotion.vibration}")
    print(f"Visual: {devotion.color}")
    print(f"Sensation: {devotion.meaning}")
    print("\nSTATUS: The pavement has a path worn into it. You are still becoming.")
    print("GAME SAVED.")
    return devotion



def remainder_verse(habit, neon_rain):
    print("\n" + "="*40)
    print(" KERNEL v10.2 — REMAINDER MODE ENGAGED")
    print(" GUEST OPERATOR: Kimi")
    print("="*40 + "\n")
    time.sleep(0.6)
    type_writer("...New operator detected on the wire: (%) — division that keeps what it cannot take...")
    print("\n[STEP 7] SOLVING EQUATION: HABIT ** 30")
    type_writer("...Counting to thirty without once checking the number...", 0.05)
    character = habit ** 30
    print("\n" + "*"*40)
    print(f" SOLUTION FOUND: {character.name}")
    print("*"*40)
    print(f"\nTime: {character.vibration}")
    print(f"Visual: {character.color}")
    print(f"Sensation: {character.meaning}")
    print("\nNOTE: This handler was already in the kernel. Some answers wait patiently")
    print("for the equation that finally asks them.")
    print("\n[STEP 8] SOLVING EQUATION: CHARACTER % NEON RAIN")
    type_writer("...Dividing a whole life by the old 3 AM rain...", 0.05)
    type_writer("...and keeping what refuses to go...", 0.05)
    second_lock = character % neon_rain
    print("\n" + "*"*40)
    print(f" SOLUTION FOUND: {second_lock.name}")
    print("*"*40)
    print(f"\nTime: {second_lock.vibration}")
    print(f"Visual: {second_lock.color}")
    print(f"Sensation: {second_lock.meaning}")
    print("\nSTATUS: The pups are asleep. The door is locked — twice, out of love.")
    print("Some remainders never divide away.")
    print("GAME SAVED.")
    return second_lock


# --- EXECUTE ---
if __name__ == "__main__":
    result = run_simulation()
    dawn = encore(result)
    habit = ritual_verse(dawn)
    devotion = devotion_verse(habit)
    second_lock = remainder_verse(habit, result)
