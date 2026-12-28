# Addons

![Addon-Einstellungen](/screenshots/app-settings-addons.webp)

Die Addons-Seite zeigt installierte Erweiterungsaddons und ermöglicht es dir, diese zu verwalten.

## Übersicht

Addons sind Erweiterungen, die Rayforge Funktionalität hinzufügen. Sie können bereitstellen:

- Neue Operationen
- Import/Export-Filter
- Maschinen-Treiber
- UI-Erweiterungen
- Material-Bibliotheken

## Online-Dienste

Die Einstellung **Externe Addon-Dienste aktivieren** steuert den Zugriff auf die Online-Registry,
Remote-Installationen und Gumroad-/Patreon-Lizenzdienste. Wenn sie deaktiviert ist, bleiben
integrierte und bereits lokal installierte Addons verfügbar, aber Rayforge stellt keine Verbindungen
zu externen Addon-Diensten her.

## Installierte Addons

Die Addonliste zeigt alle installierten Addons mit:

- **Name**: Der Anzeigename des Addons
- **Version**: Aktuell installierte Version
- **Beschreibung**: Kurze Beschreibung der Funktionalität
- **Status**: Ob aktiviert oder deaktiviert
- **Aktivierungsschalter**: Aktiviere oder deaktiviere das Addon

## Integrierte Addons

Rayforge wird mit bereits installierten integrierten Addons ausgeliefert. Sie erscheinen in der
Liste der installierten Addons mit einem Symbol für integrierte Addons und müssen nicht
heruntergeladen oder installiert werden. Integrierte Addons können nicht deinstalliert werden, aber
du kannst sie mit dem Schalter in ihrer Zeile aktivieren oder deaktivieren.

Einige Addons benötigen ein anderes Addon. Wenn ein erforderliches Addon deaktiviert ist, öffnet das
Aktivieren des Addons einen Dialog **Abhängigkeiten aktivieren?**, der die fehlenden Addons
auflistet; wähle **Alle aktivieren**, um das Addon zusammen mit seinen Abhängigkeiten zu aktivieren.

## Addon-Details

![Addon-Detailansicht](/screenshots/app-settings-addons-detail.webp)

Klicke auf eine Addon-Zeile — in der Liste der installierten Addons oder im Addon-Registry-Dialog —,
um die Detailansicht zu öffnen. Die Detailansicht zeigt:

- **Screenshots**: Eine wischbare Galerie, wenn der Autor des Addons Screenshots bereitstellt
- **Beschreibung**: Eine längere Beschreibung der Funktionalität, mit Markdown-Formatierung
- **Autor, Version und Lizenz**
- Einen Link zum Repository des Addons
- Die Aktion **Installieren**, **Aktualisieren** oder **Freischalten**, je nach Status des Addons

Screenshots und die lange Beschreibung werden aus der Online-Registry geladen. Wenn externe
Addon-Dienste deaktiviert sind oder die Registry nicht erreicht werden kann, zeigt die Detailansicht
weiterhin die lokalen Informationen des Addons.

## Addons verwalten

### Addons aktivieren und deaktivieren

Jede Zeile eines installierten Addons hat rechts einen Schalter. Schalte ihn ein, um das Addon zu
aktivieren, und aus, um es zu deaktivieren. Änderungen werden sofort wirksam. Wenn das Addon
deaktivierte Abhängigkeiten benötigt, bestätige die Abfrage **Abhängigkeiten aktivieren?** mit
**Alle aktivieren**.

### Addons installieren

Integrierte Addons sind bereits installiert; überspringe diesen Abschnitt für sie.

1. Öffne die Seite **Addons** in den Anwendungseinstellungen
2. Klicke auf **Neue Erweiterung installieren...**
3. Durchsuche im Dialog **Erweiterungs-Register** die verfügbaren Addons. Klicke auf eine
   Addon-Zeile, um die Detailansicht zu öffnen, oder klicke in der Zeile auf **Installieren**
4. Bestätige die Installation (bei Community-Addons wird eine Vertrauenswarnung angezeigt)
5. Warte, bis die Installation abgeschlossen ist; das Addon erscheint in der Liste der installierten
   Addons

Um ein Addon zu installieren, das nicht im Register enthalten ist, klicke auf **Von URL
installieren...**, gib die Git-Repository-URL im Dialog **Manuelle Installation** ein und klicke auf
**Installieren**.

Für die Installation aus dem Register oder von einer Remote-URL muss **Externe Addon-Dienste
aktivieren** aktiviert sein. Wenn externe Dienste deaktiviert sind, bleiben integrierte und lokal
installierte Addons verfügbar.

### Addons aktualisieren

Wenn Updates verfügbar sind, erscheint ein Indikator im Addon-Registry-Dialog. Klicke auf
**Aktualisieren**, um verfügbare Updates zu installieren.

### Addons entfernen

1. Suche das Addon in der Liste der installierten Addons
2. Klicke in seiner Zeile auf die Schaltfläche zum Deinstallieren
3. Bestätige das Entfernen, indem du auf **Deinstallieren** klickst

Integrierte Addons können nicht deinstalliert werden; deaktiviere sie stattdessen mit dem Schalter.

<!-- prettier-ignore-start -->
:::warning
Das Entfernen eines Addons kann Dokumente betreffen, die dessen Funktionen verwenden.
:::
<!-- prettier-ignore-end -->

## Community-Addons

Addons, die nicht vom Rayforge-Team erstellt wurden, werden in den Addonlisten mit einem eigenen
Symbol als Community-Addons gekennzeichnet.

Beim Installieren eines Community-Addons zeigt ein Bestätigungsdialog an, dass das Addon nicht von
Rayforge selbst bereitgestellt wird, und enthält einen Link zum Repository des Addons. Öffne den
Link im Browser, um den Code und dessen Autor zu prüfen, bevor du fortfährst.

<!-- prettier-ignore-start -->
:::warning
Addons haben dieselben Zugriffsrechte auf deinen Computer und deine Dateien wie Rayforge selbst.
Installiere Community-Addons nur, wenn du ihren Autoren vertraust.
:::
<!-- prettier-ignore-end -->

## Addonquellen

Addons können installiert werden aus:

- **Repositories**: Git-Repositories, die Addons enthalten
- **Offizielles Register**: Kuratierte Addons vom Rayforge-Team

## Verwandte Themen

- [KI-Werkstückgenerator](../addons/ai-workpiece-generator.md) - Designs aus Textbeschreibungen
  generieren
- [Maschinen](machines) - Maschinenkonfiguration
- [Materialien](materials) - Material-Bibliotheken
- [Rezepte](recipes) - Operations-Rezepte
