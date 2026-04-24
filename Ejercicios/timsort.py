MIN_MERGE = 32

def calc_min_run(n):
    r = 0
    while n >= MIN_MERGE:
        r |= n & 1
        n >>= 1
    return n + r


def insertion_sort(arr, left, right):
    for i in range(left + 1, right + 1):
        temp = arr[i]
        j = i - 1
        while j >= left and arr[j] > temp:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = temp


def reverse(arr, start, end):
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1


def count_run(arr, start, n):
    """Detecta runs ascendentes o descendentes"""
    run_end = start + 1

    if run_end == n:
        return 1

    # Detectar si es descendente
    if arr[run_end] < arr[start]:
        while run_end < n and arr[run_end] < arr[run_end - 1]:
            run_end += 1
        reverse(arr, start, run_end - 1)
    else:
        while run_end < n and arr[run_end] >= arr[run_end - 1]:
            run_end += 1

    return run_end - start


def merge(arr, start1, len1, start2, len2):
    left = arr[start1:start1 + len1]
    right = arr[start2:start2 + len2]

    i = j = 0
    k = start1

    while i < len1 and j < len2:
        if left[i] <= right[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = right[j]
            j += 1
        k += 1

    while i < len1:
        arr[k] = left[i]
        i += 1
        k += 1

    while j < len2:
        arr[k] = right[j]
        j += 1
        k += 1


def timsort(arr):
    n = len(arr)
    min_run = calc_min_run(n)

    runs = []  # pila de runs (inicio, longitud)
    i = 0

    while i < n:
        run_len = count_run(arr, i, n)

        # Si el run es muy pequeño, lo expandimos con insertion sort
        if run_len < min_run:
            force = min(min_run, n - i)
            insertion_sort(arr, i, i + force - 1)
            run_len = force

        runs.append((i, run_len))

        # Mantener reglas de combinación (simplificadas)
        while len(runs) > 1:
            if len(runs) >= 3:
                A = runs[-3][1]
                B = runs[-2][1]
                C = runs[-1][1]

                if A <= B + C or B <= C:
                    if A < C:
                        idx = -3
                    else:
                        idx = -2
                else:
                    break
            else:
                B = runs[-2][1]
                C = runs[-1][1]
                if B <= C:
                    idx = -2
                else:
                    break

            start1, len1 = runs[idx]
            start2, len2 = runs[idx + 1]

            merge(arr, start1, len1, start2, len2)

            runs[idx] = (start1, len1 + len2)
            del runs[idx + 1]

        i += run_len

    # Mezclar todo lo que quede
    while len(runs) > 1:
        start1, len1 = runs[-2]
        start2, len2 = runs[-1]

        merge(arr, start1, len1, start2, len2)
        runs[-2] = (start1, len1 + len2)
        runs.pop()


# PRUEBA
arr = [5, 21, 7, 23, 19, 10, 3, 8, 12, 4, 6, 2, 30, 25]

print("Original:", arr)
timsort(arr)
print("Ordenado:", arr)