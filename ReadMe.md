# Verbiss Statistik

## Vorgehen

1) Daten in QGIS Vorbereiten (siehe [data/data_preparation](data/data_preparation)).
    Process model `Verbiss_Statistik_auf_Verbissflaechen.model3` liefert Datensatz, welcher als Input für nachfolgende Verarbeitung in Python dient. 

2) Verarbeitung und Plotting in Python



## Plot

Der Plot stellt den Problemflächenanteil anhand folgender Verbissstufen dar (Tabelle aus [VEKO-GL-Bericht-2026.pdf](data/python_input/VEKO-GL-Bericht-2026.pdf) ):

![verbiss-stufen](doc/img/verbiss-stufen.png)

Im Datensatz ist ausserdem der Wert `0` vorhanden, welcher als `nicht beurteilt` interpretiert wird.

Es wird ein `verbiss_summary.png` plot erstellt sowie plots mit jeweils einem einzelnen Balken für die Diskussion der Resultate der einzelnen Gebieten:

![summary](doc/img/verbiss_summary.png)

![summary](doc/img/verbiss_Obersee-und-Schwändital.png)