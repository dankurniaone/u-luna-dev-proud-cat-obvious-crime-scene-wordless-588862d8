import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    destinations = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        destinations.append(os.path.join(env_dir, "entry.png"))
    destinations.append("/output/entry.png")
    destinations.append(os.path.join(os.getcwd(), "output", "entry.png"))

    seen = set()
    source_abs = os.path.abspath(source)
    for dest in destinations:
        dest_abs = os.path.abspath(dest)
        if dest_abs == source_abs or dest_abs in seen:
            continue
        seen.add(dest_abs)
        try:
            os.makedirs(os.path.dirname(dest_abs), exist_ok=True)
            shutil.copyfile(source, dest_abs)
        except Exception:
            pass


if __name__ == "__main__":
    main()
