ENTRY = (
    "Tonkotsu tonight: 50min pressure-cook 1kg bone+400g backfat/2L "
    "blend milky; 350ml/bowl+25ml shoyu tare+10ml black-garlic mayu, "
    "thin straight noodle 75s, chashu+ajitama+negi, "
    "snow-grate frozen backfat."
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
