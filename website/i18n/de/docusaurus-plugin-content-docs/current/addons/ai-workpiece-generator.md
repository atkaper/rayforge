# KI-Werkstückgenerator

Erstelle Laser-Cut-Designs aus Textbeschreibungen mit künstlicher Intelligenz.

## Übersicht

Das KI-Werkstückgenerator-Addon ermöglicht es dir, Designs zu erstellen, indem du einfach
beschreibst, was du möchtest. Gib eine Beschreibung wie "eine einfache Sternform" oder "ein Zahnrad
mit 8 Zähnen" ein, und die KI generiert ein Werkstück, das für deinen Lasercutter bereit ist.

Der KI-Werkstückgenerator ist ein integriertes Addon: Es ist bereits mit Rayforge installiert und
muss nicht heruntergeladen werden. Es ist normalerweise standardmäßig aktiviert. Wenn es deaktiviert
ist oder im Menü **Werkzeuge** fehlt, aktiviere es in den Anwendungseinstellungen.

![KI-Werkstückgenerator Dialog](/screenshots/addon-ai-workpiece-generator.webp)

## Addon aktivieren

1. Öffne die Anwendungseinstellungen und wähle **Addons**
2. Finde **KI-Werkstückgenerator** in der Liste der installierten Addons
3. Schalte den Schalter in seiner Zeile ein
4. Wenn der Dialog **Abhängigkeiten aktivieren?** erscheint, weil **Skizzierer** deaktiviert ist,
   klicke auf **Alle aktivieren**

Der Befehl **Werkstück mit KI erstellen...** erscheint dann im Menü **Werkzeuge**.

## Voraussetzungen

Bevor du dieses Addon verwendest, musst du einen KI-Anbieter unter **KI-Anbieter** in den
Anwendungseinstellungen konfigurieren. Siehe [KI-Anbieter](../application-settings/ai-provider.md)
für Einrichtungsanweisungen.

## Den Generator verwenden

1. Öffne **Werkzeuge → Werkstück mit KI erstellen...**
2. Gib eine Beschreibung der Form ein, die du erstellen möchtest
3. Gib die Abmessungen in Millimetern an
4. Klicke auf **Generieren**, um dein Design zu erstellen
5. Das generierte Werkstück erscheint auf deinem Canvas

## Tipps für beste Ergebnisse

- **Sei spezifisch**: "ein 5-zackiger Stern mit spitzen Zacken" funktioniert besser als "ein Stern"
- **Halte es einfach**: Die KI funktioniert am besten mit unkomplizierten geometrischen Designs
- **Gib Details an**: Füge wichtige Details wie Anzahl der Zähne, Ecken oder Symmetrie hinzu
- **Verwende physische Beschreibungen**: Beschreibe die Form, nicht die Schnittparameter

## Beispielprompts

- "eine einfache Herzform"
- "ein Zahnrad mit 12 Zähnen"
- "ein Sechseck mit einem kreisförmigen Loch in der Mitte"
- "ein nach rechts zeigender Pfeil"
- "eine Schneeflocke mit 6 Armen"

## Verwandte Themen

- [KI-Anbieter](../application-settings/ai-provider.md) - KI-Anbieter konfigurieren
- [Skizzierer](../features/sketcher/index.md) - Formen manuell zeichnen
