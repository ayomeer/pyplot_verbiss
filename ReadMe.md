# Verbiss Statistik

## Vorgehen

1) Daten in QGIS Vorbereiten (siehe `data/data_preparation`).
    Process model `Verbiss_Statistik_auf_Verbissflaechen.model3` liefert Datensatz, welcher als Input für nachfolgende Verarbeitung in Python dient. 

1) Verarbeitung und Plotting in Python



## Plot

Der Plot stellt den Problemflächenanteil anhand folgender Verbissstufen dar (Tabelle aus [VEKO-GL-Bericht-2026.pdf](data/python_input/VEKO-GL-Bericht-2026.pdf) ):

![verbiss-stufen](doc/img/verbiss-stufen.png)

Im Datensatz ist ausserdem der Wert `0` vorhanden, welcher als `nicht beurteilt` interpretiert wird.