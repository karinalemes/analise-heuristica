#!/usr/bin/env python3
"""Mede a razao de contraste entre duas cores segundo a WCAG 2.2.

Uso:
    python3 contraste.py <cor_frente> <cor_fundo> [tamanho_px] [--negrito]

Exemplos:
    python3 contraste.py 9A9A9A FFFFFF 14
    python3 contraste.py "#1a1a1a" "#f5f5f5" 24
    python3 contraste.py 767676 FFFFFF 18.66 --negrito

Sem tamanho, avalia so o limite de 4.5:1 para texto normal e 3:1 para
elementos nao textuais (criterio 1.4.11).
"""
import sys


def to_rgb(valor):
    s = valor.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6:
        raise ValueError(f"cor invalida: {valor}")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def luminancia(rgb):
    canais = []
    for v in rgb:
        c = v / 255
        canais.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    r, g, b = canais
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def razao(frente, fundo):
    a, b = luminancia(frente), luminancia(fundo)
    claro, escuro = max(a, b), min(a, b)
    return (claro + 0.05) / (escuro + 0.05)


def texto_grande(tamanho_px, negrito):
    if tamanho_px is None:
        return False
    return tamanho_px >= 24 or (negrito and tamanho_px >= 18.66)


def main():
    args = [a for a in sys.argv[1:] if a != "--negrito"]
    negrito = "--negrito" in sys.argv[1:]
    if len(args) < 2:
        print(__doc__)
        return 1

    frente, fundo = to_rgb(args[0]), to_rgb(args[1])
    tamanho = float(args[2].replace(",", ".")) if len(args) > 2 else None
    r = razao(frente, fundo)

    grande = texto_grande(tamanho, negrito)
    minimo = 3.0 if grande else 4.5
    classe = "texto grande" if grande else "texto normal"

    print(f"Razao de contraste: {r:.2f}:1")
    if tamanho is not None:
        print(f"Classificacao: {classe} ({tamanho:g}px{', negrito' if negrito else ''})")
    print()
    print(f"1.4.3 Contraste minimo (AA), {classe}: minimo {minimo}:1 -> "
          f"{'PASSA' if r >= minimo else 'FALHA'}")
    print(f"1.4.11 Contraste nao textual (AA): minimo 3:1 -> "
          f"{'PASSA' if r >= 3.0 else 'FALHA'}")

    if r < minimo:
        print()
        print("Registrar como violacao. Gravidade minima 2 se for texto de "
              "conteudo principal (ver references/gravidade.md).")
    return 0


if __name__ == "__main__":
    sys.exit(main())