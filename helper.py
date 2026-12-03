def ottieniDatiTelefonate(nomefile):
    datiChiamate = []
    with open(nomefile, "r") as file:
        prima_riga = True
        for riga in file:
            riga = riga.strip()
            if riga == "":
                continue
            if prima_riga:
                prima_riga = False
                continue
            if len(riga) > 0 and riga[0] == "#":
                continue
            sezione = riga.split(";")
            if len(sezione) < 6:
                continue
            try:
                Cod_Chiamante = int(sezione[0])
                Cod_Destinatario = int(sezione[1])
                Cod_Cella_Chiamante = int(sezione[2])
                Cod_Cella_Destinatario = int(sezione[3])
                inizio = sezione[4].split(":")
                fine = sezione[5].split(":")
                GGI = int(inizio[0])
                HHI = int(inizio[1])
                MMI = int(inizio[2])
                GGF = int(fine[0])
                HHF = int(fine[1])
                MMF = int(fine[2])
            except ValueError:
                continue

            if Cod_Chiamante == Cod_Destinatario:
                continue

            if 1 <= GGI <= 31 and 0 <= HHI <= 23 and 0 <= MMI <= 59:
                if 1 <= GGF <= 31 and 0 <= HHF <= 23 and 0 <= MMF <= 59:
                    inizio_min = (GGI - 1) * 1440 + HHI * 60 + MMI
                    fine_min = (GGF - 1) * 1440 + HHF * 60 + MMF
                    if fine_min < inizio_min:
                        continue
                    Numero_Minuti_Di_Conversazione = fine_min - inizio_min + 1
                    if Numero_Minuti_Di_Conversazione > 600:
                        continue
                    datiChiamate.append((
                        Cod_Chiamante,
                        Cod_Destinatario,
                        Cod_Cella_Chiamante,
                        Cod_Cella_Destinatario,
                        Numero_Minuti_Di_Conversazione
                    ))

    return datiChiamate
