import os

ENTRY = '1) Kill the heat; lift the pale top in shallow sections to a bowl, sacrificing 2 cm above the crust, never stirring. 2) Spread thin, rest uncovered 3 minutes: steam and burnt smell leave. 3) Discard dark flecks, fluff gently, cover warm.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
