#!/usr/bin/env python3

import csv
from pathlib import Path
from datetime import datetime
import subprocess


# --------------------------------------------------
# IT-Support und Systemadmin Diagnose-Tool
# --------------------------------------------------

def neues_ticket():
    print("\n--- Neues Ticket erstellen ---")

    try:
        name = input("Name: ").strip()
        abteilung = input("Abteilung: ").strip()
        problem = input("Problem: ").strip()
        prioritaet = input("Priorität: ").strip()
        status = input("Status: ").strip()

        Path("tickets").mkdir(exist_ok=True)

        with open("tickets/neue_tickets.txt", "a", encoding="utf-8") as file:
            file.write(f"Name: {name}\n")
            file.write(f"Abteilung: {abteilung}\n")
            file.write(f"Problem: {problem}\n")
            file.write(f"Priorität: {prioritaet}\n")
            file.write(f"Status: {status}\n")
            file.write("-" * 40 + "\n")

        print("Ticket wurde erfolgreich gespeichert.")

    except OSError as fehler:
        print("Fehler beim Speichern des Tickets:", fehler)


def bestehende_tickets():
    print("\n--- Bestehende Tickets ---")

    try:
        with open("data/tickets.csv", "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for ticket in reader:
                print(
                    f"ID: {ticket.get('Ticket ID', ticket.get('ticket_id', ''))} | "
                    f"Name: {ticket.get('Name', '')} | "
                    f"Abteilung: {ticket.get('Abteilung', '')} | "
                    f"Problem: {ticket.get('Problem', ticket.get('problem', ''))} | "
                    f"Priorität: {ticket.get('Priorität', ticket.get('prioritaet', ''))} | "
                    f"Status: {ticket.get('Status', ticket.get('status', ''))}"
                )

    except FileNotFoundError:
        print("Die Datei data/tickets.csv wurde nicht gefunden.")
    except OSError as fehler:
        print("Fehler beim Lesen der Tickets:", fehler)


def benutzerliste():
    print("\n--- Benutzerliste ---")

    try:
        with open("data/benutzer.csv", "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for benutzer in reader:
                print(
                    f"Username: {benutzer.get('username', '')} | "
                    f"Name: {benutzer.get('name', '')} | "
                    f"Abteilung: {benutzer.get('abteilung', '')} | "
                    f"Rolle: {benutzer.get('rolle', '')} | "
                    f"Status: {benutzer.get('status', '')}"
                )

                status = benutzer.get("status", "").lower()

                if status != "aktiv":
                    print("  ACHTUNG: Dieser Benutzer ist nicht aktiv!")


    except FileNotFoundError:
        print("Die Datei data/benutzer.csv wurde nicht gefunden.")
    except OSError as fehler:
        print("Fehler beim Lesen der Benutzer:", fehler)


def inventarliste():
    print("\n--- Inventarliste ---")

    try:
        with open("data/inventar.csv", "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for geraet in reader:
                print(" | ".join(
                    f"{schluessel}: {wert}"
                    for schluessel, wert in geraet.items()
                ))

                status = geraet.get("status", "").lower()

                if status in ["defekt", "wartung", "verloren"]:
                    print("  ACHTUNG: Gerät hat den Status:", status)

    except FileNotFoundError:
        print("Die Datei data/inventar.csv wurde nicht gefunden.")
    except OSError as fehler:
        print("Fehler beim Lesen des Inventars:", fehler)


def logdatei_durchsuchen():
    print("\n--- Logdatei durchsuchen ---")

    suchwort = input("Suchwort eingeben: ").strip()

    if not suchwort:
        print("Bitte ein Suchwort eingeben.")
        return

    try:
        gefunden = False

        with open("logs/server.log", "r", encoding="utf-8") as file:
            for zeile in file:
                if suchwort.lower() in zeile.lower():
                    print(zeile.strip())
                    gefunden = True

        if not gefunden:
            print("Keine passenden Einträge gefunden.")

    except FileNotFoundError:
        print("Die Datei logs/server.log wurde nicht gefunden.")
    except OSError as fehler:
        print("Fehler beim Lesen der Logdatei:", fehler)


def ordner_analysieren():
    print("\n--- Ordner analysieren ---")

    pfad = Path(input("Ordnerpfad eingeben: ").strip())

    if pfad.exists() and pfad.is_dir():
        dateien = 0
        ordner = 0

        for eintrag in pfad.iterdir():
            if eintrag.is_file():
                dateien += 1
            elif eintrag.is_dir():
                ordner += 1

        print("Dateien:", dateien)
        print("Ordner:", ordner)

    else:
        print("Der Ordner wurde nicht gefunden.")


def systemreport():
    print("\n--- Systemreport erstellen ---")

    try:
        projektpfad = Path(".")

        dateien = 0

        for eintrag in projektpfad.rglob("*"):
            if eintrag.is_file():
                dateien += 1

        result = subprocess.run(
            ["pwd"],
            capture_output=True,
            text=True
        )

        arbeitsverzeichnis = result.stdout.strip()

        warnungen = 0
        fehler = 0

        try:
            with open("logs/server.log", "r", encoding="utf-8") as file:
                for zeile in file:
                    if "WARN" in zeile.upper():
                        warnungen += 1
                    if "ERROR" in zeile.upper():
                        fehler += 1
        except FileNotFoundError:
            print("Logdatei für den Report nicht gefunden.")

        Path("reports").mkdir(exist_ok=True)

        with open(
            "reports/system_report.txt",
            "w",
            encoding="utf-8"
        ) as file:

            file.write("IT-Support und Systemadmin Diagnose-Tool\n")
            file.write("=" * 50 + "\n\n")

            file.write(
                "Datum und Uhrzeit: "
                + datetime.now().strftime("%d.%m.%Y %H:%M:%S")
                + "\n"
            )

            file.write(
                f"Aktuelles Arbeitsverzeichnis: {arbeitsverzeichnis}\n"
            )

            file.write(f"Anzahl Dateien im Projektordner: {dateien}\n")

            file.write("\nErgebnis des Systembefehls pwd:\n")
            file.write(arbeitsverzeichnis + "\n")

            file.write("\nLogdatei-Auswertung:\n")
            file.write(f"Warnungen: {warnungen}\n")
            file.write(f"Fehler: {fehler}\n")

            if warnungen == 0 and fehler == 0:
                file.write("Es wurden keine Warnungen oder Fehler gefunden.\n")
            else:
                file.write("In der Logdatei wurden Warnungen oder Fehler gefunden.\n")

        print("Systemreport wurde erstellt:")
        print("reports/system_report.txt")

    except OSError as fehler:
        print("Fehler beim Erstellen des Systemreports:", fehler)


def menue():
    while True:
        print("\n")
        print("=" * 50)
        print("IT-Support und Systemadmin Diagnose-Tool")
        print("=" * 50)
        print("1 Neues Ticket erstellen")
        print("2 Bestehende Tickets anzeigen")
        print("3 Benutzerliste anzeigen")
        print("4 Inventarliste anzeigen")
        print("5 Logdatei durchsuchen")
        print("6 Ordner analysieren")
        print("7 Systemreport erstellen")
        print("8 Programm beenden")
        print("=" * 50)

        auswahl = input("Auswahl eingeben: ").strip()

        if auswahl == "1":
            neues_ticket()

        elif auswahl == "2":
            bestehende_tickets()

        elif auswahl == "3":
            benutzerliste()

        elif auswahl == "4":
            inventarliste()

        elif auswahl == "5":
            logdatei_durchsuchen()

        elif auswahl == "6":
            ordner_analysieren()

        elif auswahl == "7":
            systemreport()

        elif auswahl == "8":
            print("Programm wird beendet.")
            break

        else:
            print("Ungültige Auswahl. Bitte 1 bis 8 eingeben.")


# --------------------------------------------------
# Programmstart
# --------------------------------------------------

if __name__ == "__main__":
    menue()
