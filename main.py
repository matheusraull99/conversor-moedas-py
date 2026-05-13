#!/usr/bin/env python3
import requests, sys

MOEDAS = ["USD","EUR","GBP","ARS","BTC","ETH"]

def cotacao(de, para):
    r = requests.get(f"https://economia.awesomeapi.com.br/json/last/{de}-{para}", timeout=8)
    r.raise_for_status()
    key = f"{de}{para}"
    return float(r.json()[key]["bid"])

def main():
    print("=== Conversor de Moedas ===")
    print("Moedas:", ", ".join(MOEDAS))
    while True:
        de   = input("\nDe (ex: USD): ").upper().strip()
        para = input("Para (ex: BRL): ").upper().strip()
        try:
            valor = float(input("Valor: "))
            taxa = cotacao(de, para)
            print(f"  {valor} {de} = {valor*taxa:.4f} {para}  (1 {de} = {taxa:.4f} {para})")
        except Exception as e:
            print(f"Erro: {e}")
        if input("\nConverter mais? (s/n): ").lower() != "s":
            break

if __name__ == "__main__":
    main()
