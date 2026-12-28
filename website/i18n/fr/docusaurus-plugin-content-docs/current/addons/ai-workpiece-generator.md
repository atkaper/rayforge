# Générateur de Pièces IA

Créez des designs pour découpe laser à partir de descriptions textuelles grâce à l'intelligence
artificielle.

## Aperçu

Le module Générateur de Pièces IA vous permet de créer des designs en décrivant simplement ce que
vous voulez. Tapez une description comme "une forme d'étoile simple" ou "un engrenage à 8 dents" et
l'IA générera une pièce prête pour votre découpeuse laser.

Le Générateur de Pièces IA est un addon intégré : il est déjà installé avec Rayforge et n'a pas
besoin d'être téléchargé. Il est normalement activé par défaut. S'il est désactivé ou absent du menu
**Outils**, activez-le dans les paramètres de l'application.

![Dialogue du Générateur de Pièces IA](/screenshots/addon-ai-workpiece-generator.webp)

## Activer l'addon

1. Ouvrez les paramètres de l'application et sélectionnez **Addons**
2. Trouvez **Générateur de Pièces IA** dans la liste des addons installés
3. Activez l'interrupteur de sa ligne
4. Si la boîte de dialogue **Activer les dépendances ?** apparaît parce que **Ébaucheur** est
   désactivé, cliquez sur **Tout activer**

La commande **Générer une pièce avec l'IA...** apparaît alors dans le menu **Outils**.

## Prérequis

Avant d'utiliser ce module, vous devez configurer un fournisseur IA dans **Fournisseurs d'IA** dans
les paramètres de l'application. Consultez [Fournisseur IA](../application-settings/ai-provider.md)
pour les instructions de configuration.

## Utiliser le Générateur

1. Ouvrez **Outils → Générer une pièce avec l'IA...**
2. Entrez une description de la forme que vous souhaitez créer
3. Spécifiez les dimensions en millimètres
4. Cliquez sur **Générer** pour créer votre design
5. La pièce générée apparaîtra sur votre canevas

## Conseils pour de Meilleurs Résultats

- **Soyez précis**: "une étoile à 5 branches avec des pointes acérées" fonctionne mieux que "une
  étoile"
- **Restez simple**: L'IA fonctionne mieux avec des designs géométriques simples
- **Précisez les détails**: Incluez des détails importants comme le nombre de dents, les coins ou la
  symétrie
- **Utilisez des descriptions physiques**: Décrivez la forme, pas les paramètres de découpe

## Exemples de Prompts

- "une forme de cœur simple"
- "un engrenage à 12 dents"
- "un hexagone avec un trou circulaire au centre"
- "une flèche pointant vers la droite"
- "un flocon de neige à 6 branches"

## Sujets Connexes

- [Fournisseur IA](../application-settings/ai-provider.md) - Configurer les fournisseurs IA
- [Ébaucheur](../features/sketcher/index.md) - Dessiner des formes manuellement
