import textwrap


def slow_print(message: str) -> None:
    print(textwrap.fill(message, width=88))


def choose(prompt: str, options: list[str]) -> int:
    while True:
        print("\n" + prompt)
        for i, option in enumerate(options, 1):
            print(f"  {i}. {option}")
        answer = input("Pick a number: ").strip()
        if answer.isdigit() and 1 <= int(answer) <= len(options):
            return int(answer)
        print("Please enter a valid option number.")


def finale(score: int, rider_name: str, unicorn_name: str) -> None:
    print("\n" + "=" * 70)
    slow_print("Grand Finale: The Sky Ribbon Ceremony")

    if score >= 8:
        slow_print(
            f"{rider_name}, your leadership is legendary. With {unicorn_name} beside you, "
            "you guide every rider through a flawless moonlight formation and earn the "
            "Crystal Crown of Unicorn Academy."
        )
    elif score >= 5:
        slow_print(
            f"{rider_name}, you and {unicorn_name} pull off a brave, creative showcase. "
            "You are celebrated as the academy's rising MC and receive a Star Sash of "
            "Harmony."
        )
    else:
        slow_print(
            f"Even when things got chaotic, {rider_name}, you stayed kind and determined. "
            f"You and {unicorn_name} are invited to train with the senior riders and return "
            "stronger than ever."
        )

    slow_print("Thanks for playing your custom Unicorn Academy MC adventure!")
    print("=" * 70)


def play_game() -> None:
    print("\n🦄  Welcome to Unicorn Academy: MC Quest  🦄\n")
    player_name = input("What's your name, future MC? ").strip() or "Rider"
    unicorn_name = input("Name your unicorn partner: ").strip() or "Starlight"

    slow_print(
        f"Welcome, {player_name}! You are the Master of Ceremonies at Unicorn Academy, "
        "inspired by Sophia's brave role—but this story is all yours. Today you will host "
        "the magical Moon Festival with your unicorn, "
        f"{unicorn_name}."
    )

    score = 0

    # Scene 1
    scene_1 = choose(
        "\nScene 1: The opening ceremony begins. How do you start?",
        [
            "Give a heartfelt welcome and thank every rider by house.",
            "Launch straight into fireworks and hope for the best.",
            "Ask your unicorn to do a spinning entrance first.",
        ],
    )
    if scene_1 == 1:
        score += 3
        slow_print("The crowd cheers your thoughtful opening. Everyone feels included.")
    elif scene_1 == 3:
        score += 2
        slow_print(f"{unicorn_name}'s entrance is dazzling. Great showmanship!")
    else:
        score += 1
        slow_print("The fireworks are flashy, but some riders feel left out.")

    # Scene 2
    scene_2 = choose(
        "\nScene 2: A nervous first-year forgets her routine on stage. What do you do?",
        [
            "Pause the music and lead the audience in a supportive chant.",
            "Replace her with another rider immediately.",
            "Join her on stage and improvise a simple routine together.",
        ],
    )
    if scene_2 == 1:
        score += 3
        slow_print("Confidence returns! The first-year finishes strong.")
    elif scene_2 == 3:
        score += 2
        slow_print("Your teamwork saves the moment and inspires everyone.")
    else:
        score += 0
        slow_print("The show moves on, but morale drops among the younger riders.")

    # Scene 3
    scene_3 = choose(
        "\nScene 3: A magical storm swirls over the academy towers. Your call?",
        [
            "Move the event indoors and assign riders to safety teams.",
            "Ignore it. The audience came for action!",
            "Ask unicorns to form a wind barrier while you coordinate evacuation.",
        ],
    )
    if scene_3 == 1:
        score += 2
        slow_print("Smart and safe. The festival continues without panic.")
    elif scene_3 == 3:
        score += 3
        slow_print("Brilliant crisis leadership! The storm is contained quickly.")
    else:
        score += 0
        slow_print("Risky choice! You lose precious time before regrouping.")

    finale(score, player_name, unicorn_name)


if __name__ == "__main__":
    play_game()
