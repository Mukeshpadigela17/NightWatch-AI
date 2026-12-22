import argparse
from .orchestrator import Orchestrator

def main():
    parser = argparse.ArgumentParser(description="NightWatch AI agent runner")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--cycles", type=int)
    group.add_argument("--hours", type=float)
    args = parser.parse_args()
    Orchestrator().run(cycles=args.cycles, hours=args.hours)

if __name__ == "__main__":
    main()
