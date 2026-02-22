# algoritmos.py

def forca_bruta(texto, padrao):
    n = len(texto)
    m = len(padrao)
    ocorrencias = []

    for i in range(n - m + 1):
        j = 0
        while j < m and texto[i + j] == padrao[j]:
            j += 1
        if j == m:
            ocorrencias.append(i)

    return ocorrencias


def rabin_karp(texto, padrao, base=256, mod=101):
    n = len(texto)
    m = len(padrao)
    ocorrencias = []

    if m > n:
        return ocorrencias

    h = pow(base, m - 1, mod)
    hash_p = 0
    hash_t = 0

    for i in range(m):
        hash_p = (base * hash_p + ord(padrao[i])) % mod
        hash_t = (base * hash_t + ord(texto[i])) % mod

    for i in range(n - m + 1):
        if hash_p == hash_t:
            if texto[i:i+m] == padrao:
                ocorrencias.append(i)

        if i < n - m:
            hash_t = (base * (hash_t - ord(texto[i]) * h) + ord(texto[i + m])) % mod
            hash_t = (hash_t + mod) % mod

    return ocorrencias


def calcular_lps(padrao):
    m = len(padrao)
    lps = [0] * m
    j = 0

    for i in range(1, m):
        while j > 0 and padrao[i] != padrao[j]:
            j = lps[j - 1]
        if padrao[i] == padrao[j]:
            j += 1
        lps[i] = j

    return lps


def kmp(texto, padrao):
    n = len(texto)
    m = len(padrao)
    ocorrencias = []

    lps = calcular_lps(padrao)
    i = j = 0

    while i < n:
        if texto[i] == padrao[j]:
            i += 1
            j += 1

        if j == m:
            ocorrencias.append(i - j)
            j = lps[j - 1]
        elif i < n and texto[i] != padrao[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return ocorrencias


def boyer_moore(texto, padrao):
    n = len(texto)
    m = len(padrao)
    ocorrencias = []

    bad_char = {padrao[i]: i for i in range(m)}
    s = 0

    while s <= n - m:
        j = m - 1
        while j >= 0 and padrao[j] == texto[s + j]:
            j -= 1

        if j < 0:
            ocorrencias.append(s)
            s += m - bad_char.get(texto[s + m], -1) if s + m < n else 1
        else:
            s += max(1, j - bad_char.get(texto[s + j], -1))

    return ocorrencias


def boyer_moore_horspool(texto, padrao):
    n = len(texto)
    m = len(padrao)
    ocorrencias = []

    shift = {padrao[i]: m - i - 1 for i in range(m - 1)}
    default = m
    i = 0

    while i <= n - m:
        j = m - 1
        while j >= 0 and texto[i + j] == padrao[j]:
            j -= 1

        if j < 0:
            ocorrencias.append(i)
            i += default
        else:
            i += shift.get(texto[i + m - 1], default)

    return ocorrencias


def boyer_moore_horspool_sunday(texto, padrao):
    n = len(texto)
    m = len(padrao)
    ocorrencias = []

    shift = {padrao[i]: m - i for i in range(m)}
    i = 0

    while i <= n - m:
        if texto[i:i + m] == padrao:
            ocorrencias.append(i)

        if i + m < n:
            i += shift.get(texto[i + m], m + 1)
        else:
            break

    return ocorrencias