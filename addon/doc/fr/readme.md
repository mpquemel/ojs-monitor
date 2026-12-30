# OJS Monitor Reader — Manuel de l'utilisateur

**Version 1.0.0** · Auteur : **Melhym Quemel** — [mpquemel@gmail.com](mailto:mpquemel@gmail.com) · [Page du projet](https://github.com/mpquemel/ojs-monitor)

## 1. Description

**OJS Monitor Reader** (`ojs_monitor`) est une extension NVDA permettant une lecture accessible, pensée pour le clavier, la surveillance et la recherche dans les revues scientifiques reposant sur la plateforme **Open Journal Systems (OJS)**.

À l'aide d'un seul raccourci, vous pouvez :

- Ouvrir un **Tableau de bord OJS** structuré et adapté aux lecteurs d'écran pour toute revue configurée.
- Suivre vos **soumissions privées de manuscrits** (via une clé API OJS 3.x), regroupées par étape du processus éditorial, avec le statut éditorial, les dates, le DOI, les pages, les mots-clés, les sujets, la licence, les liens d'épreuve/PDF et des résumés dépliables.
- Parcourir les **numéros publiés des revues** et lire les derniers articles via les API REST d'OJS ou les flux RSS/Atom.
- Lancer une **recherche globale en parallèle** dans les revues surveillées ou dans toutes les revues enregistrées, avec des filtres facultatifs par année et par champ.
- Valider les URL de revues et les clés API directement depuis les Paramètres de NVDA, et importer ou exporter votre liste de revues au format JSON sans divulguer les clés API par défaut.

## 2. Prérequis

- **NVDA 2026.1 ou version ultérieure** (Python 3.13, 64 bits).
- **Windows 10 ou version ultérieure**.
- **Connexion Internet active** pour accéder aux revues OJS configurées.
- Une **clé API OJS 3.x** (facultative — requise uniquement pour consulter les soumissions privées).

## 3. Installation

1. Téléchargez le fichier `ojs_monitor-1.0.0.nvda-addon`.
2. Ouvrez le fichier directement, ou accédez à **Menu NVDA → Outils → Boutique d'extensions → Installer depuis une source externe** et sélectionnez le fichier téléchargé.
3. Confirmez la demande d'installation et redémarrez NVDA lorsque cela vous est demandé.

## 4. Commandes et raccourcis clavier

| Raccourci | Catégorie | Action |
|---|---|---|
| **NVDA+Shift+O** | OJS Monitor | Ouvre la boîte de dialogue de sélection de revues et d'accès à la recherche globale d'OJS Monitor. |

Vous pouvez personnaliser ce geste à tout moment dans **Menu NVDA → Préférences → Gestes de commande → OJS Monitor**.

## 5. Configuration étape par étape

1. Ouvrez les Paramètres de NVDA en appuyant sur **NVDA+N**, puis accédez à **Préférences → Paramètres** (ou appuyez sur **NVDA+Control+G**).
2. Dans la liste des catégories, sélectionnez **OJS Monitor - Gestionnaire**.
3. Dans **Paramètres globaux**, configurez les préférences de surveillance automatique ainsi que l'intervalle de vérification (en minutes, de 1 à 1440).
4. Dans **Revues enregistrées**, cliquez sur **Ajouter** (ou appuyez sur **Alt+A**) pour enregistrer votre première revue.
5. Remplissez les champs de la boîte de dialogue :
   - **Nom de la revue** : Un nom convivial pour la revue, par exemple : `Brazilian Journal of Information Science`.
   - **URL** : L'adresse de base de la revue OJS, commençant par `http://` ou `https://`, par exemple : `https://revistas.example.edu/index.php/bjis`.
   - **Clé API (facultative)** : Collez votre clé API OJS personnelle si vous souhaitez suivre vos propres soumissions. Laissez ce champ vide pour une lecture publique uniquement.
   - **Surveiller les mises à jour** : Laissez cette case cochée pour inclure la revue lors d'une recherche dans « Seulement les revues surveillées ».
6. Cliquez sur **Tester la connexion / Valider la clé API** pour vérifier immédiatement que la revue est accessible et que la clé API est acceptée.
7. Appuyez sur **OK** pour ajouter la revue, puis sur **OK** dans les Paramètres de NVDA pour enregistrer.

Vous pouvez sélectionner n'importe quelle revue enregistrée dans la liste et utiliser **Modifier**, **Supprimer** (demande une confirmation avec le nom de la revue) ou **Tester la sélection** à tout moment.

## 6. Comment obtenir une clé API OJS

Une clé API est **facultative** pour lire les numéros publics et les derniers articles, et **obligatoire** pour afficher la section **Mes soumissions** dans le Tableau de bord privé.

Pour générer une clé API dans une revue OJS 3.x :

1. Connectez-vous au site web de la revue dans votre navigateur avec votre compte d'auteur, d'évaluateur ou de rédacteur.
2. Ouvrez votre profil utilisateur (généralement dans le menu en haut à droite → **Modifier le profil**).
3. Rendez-vous dans l'onglet **Clé API** (*API Key*).
4. Cochez l'option permettant d'activer l'accès à l'API et cliquez sur **Générer une nouvelle clé API** (ou copiez le secret existant).
5. Enregistrez votre profil sur le site web de la revue.
6. Collez la clé dans le champ **Clé API (facultative)** dans **Paramètres de NVDA → OJS Monitor - Gestionnaire**.
7. Cliquez sur **Tester la connexion / Valider la clé API** pour confirmer que le serveur renvoie une réponse valide (sans erreur HTTP 401 ni 403).

## 7. Utilisation du Tableau de bord OJS

Appuyez sur **NVDA+Shift+O** pour ouvrir la boîte de dialogue **OJS Monitor - Lecteur**, choisissez une revue et appuyez sur **Entrée** (ou cliquez sur **Lire / Parcourir**).

### 7.1 Lecture d'une revue avec clé API (Tableau de bord privé)

Lorsque la revue sélectionnée dispose d'une clé API configurée, OJS Monitor ouvre directement le **Tableau de bord privé** dans une fenêtre HTML navigable accessible de NVDA intitulée `<Nom de la revue> — Tableau de bord OJS`.

Le tableau de bord suit une hiérarchie stricte de titres (`h1` pour la revue, `h2` pour chaque section, `h3` pour chaque élément), sans emojis décoratifs :

- **En-tête** : Nom de la revue, URL cliquable, indicateur de mode (`Tableau de bord privé`), date et heure de consultation formatées dans la langue de votre NVDA, ainsi que la description de la revue lorsqu'elle est disponible.
- **Section 1 — Mes soumissions** (affichée en premier) :
  - Affiche un récapitulatif numérique par étape (par exemple : `3 soumissions : 1 en Évaluation externe, 2 en Production`).
  - Liste les soumissions regroupées par étape du processus éditorial. Chaque entrée inclut le `#id` de la soumission et le lien vers le flux de travail, les auteurs, l'étape et le statut éditorial, la date de soumission, la date de dernière activité, le résumé dépliable (`Lire le résumé complet`) et — lorsque OJS 3.x les fournit — la date de publication, le DOI, les pages, la langue, les mots-clés, les sujets, l'URL de publication, le lien de licence et les liens directs vers les épreuves/PDF.
- **Section 2 — Derniers articles de la revue** (affichée après les soumissions) :
  - Affiche le nombre d'articles et chaque publication récente avec titre cliquable, auteurs, date de publication, synthèse et résumé complet dépliable.

### 7.2 Lecture d'une revue sans clé API (Navigateur de numéros et repli sur flux)

1. L'extension interroge les numéros publiés de la revue via l'API REST d'OJS.
2. Si des numéros sont répertoriés, la boîte de dialogue **Sélectionner un numéro à lire** s'ouvre. Choisissez un numéro et appuyez sur **Entrée** pour charger ses articles dans le tableau de bord.
3. Si la revue restreint son API d'archives de numéros (en renvoyant une liste vide sans erreur réseau), NVDA annonce *« Archives restreintes. Chargement des derniers articles... »* et charge automatiquement les derniers articles à partir du flux RSS/Atom de la revue.
4. Si une véritable erreur réseau ou serveur survient (délai expiré, échec DNS, HTTP 500), NVDA annonce l'erreur exacte au lieu d'indiquer que les archives sont restreintes.

### 7.3 Naviguer dans le tableau de bord en mode navigation de NVDA

Dans la fenêtre du tableau de bord, utilisez les touches habituelles du mode navigation de NVDA :

- **H** / **Shift+H** : Se déplacer entre les titres.
- **2** : Sauter entre les sections principales (*Mes soumissions*, *Derniers articles de la revue*).
- **3** : Passer d'une soumission ou d'un article au suivant.
- **K** : Sauter entre les liens (pages d'articles, pages du flux éditorial, épreuves PDF, licences).
- **Entrée** ou **Espace** sur **Lire le résumé complet** : Déplier ou replier le résumé.
- **Échap** : Fermer la fenêtre du tableau de bord.

## 8. Recherche globale et filtres

La recherche globale vous permet d'interroger plusieurs revues en parallèle à l'aide d'une seule requête réseau légère par revue.

### Exemple étape par étape

1. Appuyez sur **NVDA+Shift+O**.
2. Cliquez sur **Recherche globale...** (ou appuyez sur **Alt+G**).
3. Dans **Moteur de recherche OJS** :
   - **Terme à rechercher** : Saisissez un mot-clé ou une expression, par exemple `accessibilité`.
   - **Filtre d'année (facultatif, ex. 2026)** : Laissez vide pour toutes les années, ou saisissez une année à quatre chiffres telle que `2026`.
   - **Portée de la recherche** : Choisissez **Seulement les revues surveillées** ou **Toutes les revues enregistrées**.
   - **Rechercher dans les champs** : Cochez ou décochez **Titre**, **Auteurs**, **Synthèse** et **Résumé** (les quatre sont cochés par défaut).
4. Appuyez sur **Entrée**. NVDA annonce le démarrage de la recherche et reste silencieux jusqu'à la fin, puis annonce le nombre total de correspondances et les éventuelles erreurs de revues.
5. Les résultats s'ouvrent dans une fenêtre HTML accessible :
   - L'en-tête indique le terme recherché, les filtres actifs, le nombre total de correspondances et l'heure de consultation.
   - Chaque revue dispose d'une section `h2` indiquant son statut exact : `N trouvés`, `0 trouvé` ou `erreur réseau : <raison>` — les revues en erreur ne sont jamais masquées silencieusement.
   - Les articles correspondants sont classés par ordre chronologique (du plus récent au plus ancien) avec des liens `h3`, les auteurs, les dates, les synthèses et des résumés dépliables.

## 9. Importation et exportation de listes de revues

Dans **Paramètres de NVDA → OJS Monitor - Gestionnaire** :

- **Exporter la liste...** : Enregistre vos revues enregistrées dans un fichier `.json` et indique le nombre de revues exportées.
  - **Sécurité par défaut** : Les clés API sont **exclues** des fichiers exportés par défaut afin que vous puissiez partager votre liste de revues en toute sécurité. Ne cochez **Inclure les clés API lors de l'exportation** que pour créer une sauvegarde personnelle privée ou chiffrée.
- **Importer une liste...** : Charge des revues depuis un fichier `.json`, valide les URL, ignore les doublons et indique combien de nouvelles revues ont été importées.

Exemple de structure JSON :

```json
[
    {
        "name": "Brazilian Journal of Information Science",
        "url": "https://revistas.example.edu/index.php/bjis",
        "enabled": true
    }
]
```

## 10. Confidentialité et utilisation du réseau

- L'extension se connecte uniquement aux URL des revues OJS que vous avez explicitement configurées.
- Lorsqu'une clé API est configurée pour une revue, elle est envoyée exclusivement au serveur de cette revue via l'en-tête HTTP `Authorization: Bearer <clé>`.
- Aucune télémétrie, analyse statistique ni suivi tiers n'est effectué.
- Les paramètres locaux sont stockés dans votre répertoire de configuration utilisateur NVDA (`ojs_monitor_storage.json`). En mode sécurisé de NVDA ou lorsque l'écriture sur disque est interdite (`shouldWriteToDisk()` renvoie `False`), l'extension s'abstient d'écrire sur le disque.

## 11. Limitations

- Le **Tableau de bord privé** et le **Navigateur de numéros** s'appuient sur l'API REST d'OJS 3.x (`/api/v1/submissions` et `/api/v1/issues`). Les installations OJS 2.x plus anciennes ou les revues dont l'API REST est désactivée se replient sur les flux RSS/Atom pour les articles publics.
- La **Recherche globale** effectue une requête légère par revue (flux RSS2 pour les revues publiques, ou `/api/v1/submissions` lorsqu'une clé API est définie) ; la couverture dépend donc des éléments exposés par le flux ou l'API de chaque revue.
- Les **notifications automatiques de mise à jour en arrière-plan** sont réservées dans les paramètres globaux pour une future version et n'envoient pas encore d'alertes contextuelles en arrière-plan.

## 12. Dépannage

- **Échec de l'authentification (HTTP 401)** : Votre clé API est invalide ou a expiré. Générez une nouvelle clé API dans votre profil OJS et mettez-la à jour dans les Paramètres de NVDA.
- **Accès refusé (HTTP 403)** : Votre compte OJS ou votre clé API ne dispose pas des autorisations nécessaires pour accéder au point de terminaison demandé.
- **URL non valide. Utilisez http:// ou https://** : Vérifiez que l'adresse de la revue commence par `https://` (ou `http://`) et comporte un nom de domaine valide.
- **Flux RSS introuvable** : Certaines revues désactivent *WebFeedGatewayPlugin*. Essayez de pointer directement l'URL de la revue vers son flux RSS ou Atom si vous n'avez besoin que d'une lecture publique, ou configurez une clé API si vous disposez d'un compte.
- **Erreur de connexion / Délai expiré** : Vérifiez votre connexion Internet ou contrôlez dans un navigateur que le serveur de la revue est bien en ligne.

## 13. Licence et auteur

- **Version** : 1.0.0
- **Auteur** : Melhym Quemel ([mpquemel@gmail.com](mailto:mpquemel@gmail.com))
- **Dépôt** : [https://github.com/mpquemel/ojs-monitor](https://github.com/mpquemel/ojs-monitor)
- **Licence** : GNU General Public License v2.0 (GPL-2.0)
