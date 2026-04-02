# Experiment 5: Tower of Hanoi

def hanoi(n, src, aux, dest):
    if n == 1:
        print(f"Move disk 1 from {src} to {dest}")
        return
    hanoi(n-1, src, dest, aux)
    print(f"Move disk {n} from {src} to {dest}")
    hanoi(n-1, aux, src, dest)


n = 3
hanoi(n, 'A', 'B', 'C')

# Move count formula: 2^n - 1
print("Moves for n=4:", 2**4 - 1)