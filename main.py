# Banker's Algorithm - simple interactive version
# Enter all values as space-separated numbers when asked.


def read_vector(name, size):
    values = input(f"Enter {name} ({size} numbers, space separated): ").split()
    return [int(x) for x in values]


def read_matrix(name, rows, columns):
    print(f"Enter {name} ({rows} rows, {columns} numbers per row):")
    matrix = []
    for i in range(rows):
        matrix.append(read_vector(f"row for P{i}", columns))
    return matrix


def print_vector(title, values):
    print(f"{title}: {values}")


def print_matrix(title, matrix):
    print(f"\n{title}:")
    for i, row in enumerate(matrix):
        print(f"  P{i}: {row}")


def compute_need(max_matrix, allocation):
    need = []
    for i in range(len(allocation)):
        row = []
        for j in range(len(allocation[0])):
            row.append(max_matrix[i][j] - allocation[i][j])
        need.append(row)
    return need


def compute_available(total, allocation):
    available = []
    for j in range(len(total)):
        used = 0
        for i in range(len(allocation)):
            used += allocation[i][j]
        available.append(total[j] - used)
    return available


def safety_algorithm(total, allocation, max_matrix, show_tables=True):
    need = compute_need(max_matrix, allocation)
    available = compute_available(total, allocation)
    work = available[:]
    finish = [False] * len(allocation)
    sequence = []
    resources = len(total)

    if show_tables:
        print("\n--- Calculated values ---")
        print_vector("Total", total)
        print_matrix("Allocation", allocation)
        print_matrix("Max", max_matrix)
        print_matrix("Need", need)
        print_vector("Available", available)

    print("\n--- Safety check ---")
    print(f"Initial Work = {work}")
    print(f"Initial Finish = {finish}")

    while len(sequence) < len(allocation):
        found = False

        for i in range(len(allocation)):
            if finish[i]:
                continue

            possible = True
            for j in range(resources):
                if need[i][j] > work[j]:
                    possible = False
                    break

            answer = "YES" if possible else "NO"
            print(f"P{i}: Need {need[i]} <= Work {work} ? {answer}")

            if possible:
                new_work = []
                for j in range(resources):
                    new_work.append(work[j] + allocation[i][j])

                print(f"  Work = {work} + Allocation {allocation[i]} = {new_work}")
                work = new_work
                finish[i] = True
                sequence.append(i)
                print(f"  Finish = {finish}")
                found = True
                break

        if not found:
            print("No unfinished process can run with the current Work.")
            break

    print(f"\nFinal Work = {work}")
    print(f"Final Finish = {finish}")

    if len(sequence) == len(allocation):
        print("SAFE STATE")
        path = " -> ".join("P" + str(i) for i in sequence)
        print(f"Safe sequence: {path}")
    else:
        print("UNSAFE STATE")

    return len(sequence) == len(allocation), need, available


def check_request(total, allocation, max_matrix, need, available):
    print("\n--- Request check ---")

    process = int(input("Enter requesting process number: "))
    if process < 0 or process >= len(allocation):
        print("Invalid process number.")
        print("WAIT")
        return

    request = read_vector("Request vector", len(total))
    print_vector("Request", request)

    request_ok = True
    for j in range(len(total)):
        if request[j] > need[process][j]:
            request_ok = False

    available_ok = True
    for j in range(len(total)):
        if request[j] > available[j]:
            available_ok = False

    print(f"Request <= Need[{process}] {need[process]} ? {'YES' if request_ok else 'NO'}")
    print(f"Request <= Available {available} ? {'YES' if available_ok else 'NO'}")

    if not request_ok or not available_ok:
        print("WAIT")
        return

    tentative_allocation = []
    for row in allocation:
        tentative_allocation.append(row[:])

    for j in range(len(total)):
        tentative_allocation[process][j] += request[j]

    tentative_need = compute_need(max_matrix, tentative_allocation)
    tentative_available = compute_available(total, tentative_allocation)

    print("\nTentative state:")
    print_vector("Total", total)
    print_matrix("Tentative Allocation", tentative_allocation)
    print_matrix("Max", max_matrix)
    print_matrix("Tentative Need", tentative_need)
    print_vector("Tentative Available", tentative_available)

    safe, _, _ = safety_algorithm(
        total,
        tentative_allocation,
        max_matrix,
        show_tables=False
    )

    if safe:
        print("GRANT")
    else:
        print("WAIT")


def main():
    print("============================")
    print("BANKER'S ALGORITHM SIMULATOR")
    print("============================")

    process_count = int(input("Enter number of processes: "))
    resource_count = int(input("Enter number of resource types: "))

    total = read_vector("Total vector", resource_count)
    allocation = read_matrix("Allocation matrix", process_count, resource_count)
    max_matrix = read_matrix("Max matrix", process_count, resource_count)

    _, need, available = safety_algorithm(total, allocation, max_matrix)

    answer = input("\nCheck a resource request? (y/n): ").strip().lower()
    if answer == "y":
        check_request(total, allocation, max_matrix, need, available)


if __name__ == "__main__":
    main()
