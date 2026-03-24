#!/usr/bin/python

def main() -> None:
  while True:
    try:
      line = input()
      if line.strip() == "Are you there?":
        print("Yes")
    except EOFError:
      break
