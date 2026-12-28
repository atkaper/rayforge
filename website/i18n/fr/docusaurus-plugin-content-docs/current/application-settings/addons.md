# Addons

![Paramètres des Addons](/screenshots/app-settings-addons.webp)

La page Addons affiche les addons d'extension installés et vous permet de les gérer.

## Aperçu

Les addons sont des extensions qui ajoutent des fonctionnalités à Rayforge. Ils peuvent fournir :

- De nouvelles opérations
- Des filtres d'import/export
- Des pilotes de machine
- Des améliorations de l'interface utilisateur
- Des bibliothèques de matériaux

## Services en ligne

Le réglage **Activer les services externes d'addons** contrôle l'accès au registre en ligne,
l'installation à distance et les services de licence Gumroad et Patreon. Lorsqu'il est désactivé,
les addons intégrés et ceux déjà installés localement restent disponibles, mais Rayforge n'effectue
aucune requête vers des services externes d'addons.

## Addons Installés

La liste des addons affiche tous les addons installés avec :

- **Nom** : Le nom d'affichage de l'addon
- **Version** : Version actuellement installée
- **Description** : Brève description de la fonctionnalité
- **Statut** : Activé ou désactivé
- **Interrupteur d'activation** : Activer ou désactiver l'addon

## Addons intégrés

Rayforge est livré avec des addons intégrés déjà installés. Ils apparaissent dans la liste des
addons installés avec une icône d'extension intégrée et n'ont pas besoin d'être téléchargés ou
installés. Les addons intégrés ne peuvent pas être désinstallés, mais vous pouvez les activer ou les
désactiver avec l'interrupteur de leur ligne.

Certains addons nécessitent un autre addon. Si un addon requis est désactivé, l'activation de
l'addon ouvre une boîte de dialogue **Activer les dépendances ?** qui liste les addons manquants ;
choisissez **Tout activer** pour activer l'addon avec ses dépendances.

## Détails de l'extension

![Vue détaillée de l'extension](/screenshots/app-settings-addons-detail.webp)

Cliquez sur la ligne d'une extension — dans la liste des extensions installées ou dans la boîte de
dialogue du registre des extensions — pour ouvrir sa vue détaillée. La vue détaillée affiche :

- **Captures d'écran** : une galerie balayable, lorsque l'auteur de l'extension fournit des captures
- **Description** : une description plus longue de ce que fait l'extension, avec formatage Markdown
- **Auteur, version et licence**
- Un lien vers le dépôt de l'extension
- L'action **Installer**, **Mettre à jour** ou **Déverrouiller**, selon l'état de l'extension

Les captures d'écran et la description longue sont chargées depuis le registre en ligne. Lorsque les
services d'extensions externes sont désactivés ou que le registre est injoignable, la vue détaillée
affiche toujours les informations locales de l'extension.

## Gérer les Addons

### Activer et désactiver les addons

Chaque ligne d'addon installé dispose d'un interrupteur à droite. Activez-le pour activer l'addon et
désactivez-le pour le désactiver. Les changements prennent effet immédiatement. Si l'addon nécessite
des dépendances désactivées, confirmez l'invite **Activer les dépendances ?** avec **Tout activer**.

### Installer des Addons

Les addons intégrés sont déjà installés ; ignorez cette section pour eux.

1. Ouvrez la page **Addons** dans les paramètres de l'application
2. Cliquez sur **Installer une nouvelle extension...**
3. Dans la boîte de dialogue **Registre des extensions**, parcourez les addons disponibles. Cliquez
   sur la ligne d'un addon pour ouvrir sa vue détaillée ou cliquez sur **Installer** sur sa ligne
4. Confirmez l'installation (les addons communautaires affichent un avertissement de confiance)
5. Attendez que l'installation se termine ; l'addon apparaît dans la liste des addons installés

Pour installer un addon absent du registre, cliquez sur **Installer depuis une URL...**, saisissez
l'URL du dépôt Git dans la boîte de dialogue **Installation manuelle** et cliquez sur **Installer**.

L'installation depuis le registre ou une URL distante nécessite **Activer les services externes
d'addons**. Lorsque les services externes sont désactivés, les addons intégrés et installés
localement restent disponibles.

### Mettre à Jour les Addons

Quand des mises à jour sont disponibles, un indicateur apparaît dans le dialogue du Registre des
Addons. Cliquez sur **Mettre à Jour** pour installer les mises à jour disponibles.

### Supprimer des Addons

1. Trouvez l'addon dans la liste des addons installés
2. Cliquez sur le bouton de désinstallation de sa ligne
3. Confirmez la suppression en cliquant sur **Désinstaller**

Les addons intégrés ne peuvent pas être désinstallés ; désactivez-les plutôt avec l'interrupteur.

<!-- prettier-ignore-start -->
:::warning
Supprimer un addon peut affecter les documents qui utilisent ses fonctionnalités.
:::
<!-- prettier-ignore-end -->

## Addons Communautaires

Les addons qui n'ont pas été créés par l'équipe Rayforge sont marqués comme addons communautaires
avec une icône dédiée dans les listes d'addons.

Lorsque vous installez un addon communautaire, un dialogue de confirmation explique que l'addon
n'est pas fourni par Rayforge lui-même et affiche un lien vers le dépôt de l'addon. Ouvrez le lien
dans votre navigateur pour examiner le code et son auteur avant de continuer.

<!-- prettier-ignore-start -->
:::warning
Les addons ont le même accès à votre ordinateur et à vos fichiers que Rayforge lui-même.
N'installez des addons communautaires que si vous faites confiance à leurs auteurs.
:::
<!-- prettier-ignore-end -->

## Sources d'Addons

Les addons peuvent être installés depuis :

- **Dépôts** : Dépôts Git contenant des addons
- **Registre officiel** : Addons organisés par l'équipe Rayforge

## Sujets Connexes

- [Générateur de Pièces IA](../addons/ai-workpiece-generator.md) - Générer des designs à partir de
  descriptions textuelles
- [Machines](machines) - Configuration de la machine
- [Matériaux](materials) - Bibliothèques de matériaux
- [Recettes](recipes) - Recettes d'opérations
