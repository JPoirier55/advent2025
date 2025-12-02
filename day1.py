import argparse
import sys
import math

def main():
    parser = argparse.ArgumentParser(description="Advent of Code 2025 Day 1 Solution")
    parser.add_argument("--input", help="Path to input file", required=True)
    parser.add_argument("--part", help="Which part to solve (1 or 2)", type=int, choices=[1,2], default=1)
    args = parser.parse_args()

    if args.part == 1:
        print("Solving Part 1...")
        zeros = 0
        with open(args.input, "r") as f:
            lines = f.readlines()
            x = 50
            for line in lines:
                direction = line[0]
                steps = int(line[1:])
                if direction == "L":
                  if x - steps < 0:
                    x = (x - steps + 100) % 100
                  else:
                    x = x - steps
                elif direction == "R":
                    if x + steps > 99:
                      x = (x + steps - 100) % 100
                    else:
                      x = x + steps
                print('current location: ', x)
                if x == 0:
                    zeros += 1
        print(zeros)
    else:
        print("Solving Part 2...")
        zeros = 0
        with open(args.input, "r") as f:
            current_position = 50
            lines = f.readlines()
            for line in lines:
              cleanValue = line.strip()
              direction = cleanValue[0]
              distance = int(cleanValue[1:])
              if(direction == 'L'):
                  new_position = (current_position-distance) % 100
                  if(new_position > current_position and current_position != 0):
                      zeros += 1
              elif(direction == 'R'):
                  new_position = (current_position+distance) % 100
                  if(new_position < current_position and new_position != 0):
                      zeros += 1
              else:
                  raise ValueError("Invalid direction character. Must be 'L' or 'R'.")
              
              
              current_position = new_position
              #land directly on zero
              #if(current_position == 0):
              #
              #cross over a zero
              if current_position == 0:
                  zeros += 1
              number_of_rotations = distance // 100
              zeros += number_of_rotations
    print(zeros)

if __name__ == "__main__":
    sys.exit(main())
