# DevOps - Application de gestion de projets

Projet **Spring Boot** (backend) + **Angular** (frontend) réalisé dans le cadre du module **DevOps**.
Il sert de support à la mise en place d'une chaîne d'intégration et de livraison continues
(Jenkins), d'une analyse de qualité statique (SonarQube) et d'un déploiement conteneurisé
(Docker / Kubernetes).

**Auteure : Nadine Jmeaa**
**Dépôt :** https://github.com/NadineNJ/JemaaNadine.git

---

## Structure du projet

```
JemaaNadine/
├── backend/                  # API REST Spring Boot (Java 21, Maven)
│   ├── src/main/java/tn/esprit/backend/
│   │   ├── config/           # Configuration CORS
│   │   ├── controller/       # Contrôleurs REST
│   │   ├── dto/              # DTO de requête (protection contre le mass assignment)
│   │   ├── entity/           # Entités JPA
│   │   ├── repository/       # Repositories Spring Data
│   │   └── service/          # Interfaces + implémentations métier
│   ├── src/test/java/        # 9 classes de tests (67 tests)
│   ├── Dockerfile
│   ├── pom.xml
│   └── sonar-project.properties
├── frontend/                 # Application Angular 22 (TypeScript, Vitest)
│   ├── src/app/
│   │   ├── components/       # Navbar
│   │   ├── models/           # Modèles TypeScript
│   │   ├── pages/            # Pages CRUD
│   │   ├── services/         # Services HTTP
│   │   └── shared/           # Classe de base CrudPage<T>
│   ├── Dockerfile
│   ├── nginx.conf
│   ├── angular.json
│   ├── package.json
│   └── sonar-project.properties
├── k8s/                      # Manifestes Kubernetes (backend, frontend, MySQL)
├── sonar/                    # SonarQube + PostgreSQL (docker-compose)
├── Jenkinsfile.backend       # Pipeline CI backend
├── Jenkinsfile.frontend      # Pipeline CI frontend
├── docs/                     # Rapport Word/PDF et captures d'écran
└── README.md
```

---

## Rapport

Le rapport détaillé du projet (CI/CD, SonarQube, Kubernetes, captures d'écran) est disponible dans :

- `docs/Rapport-DevOps-JemaaNadine.docx` (Word)

Il est généré par `docs/generate_report.py` à partir des captures de `docs/captures-final/`.

---

## Modèle de données

L'application gère une organisation composée d'entreprises, d'équipes et de projets.

| Entité | Description |
|---|---|
| `Entreprise` | Nom et adresse ; regroupe plusieurs équipes |
| `Equipe` | Appartient à une entreprise, possède un nom et une spécialité, travaille sur plusieurs projets |
| `Projet` | Sujet de travail partagé entre plusieurs équipes |
| `ProjetDetaille` | Détails techniques : description, technologie, coût provisoire, date de début |

---

## Prérequis

| Outil | Version minimale | Vérification |
|---|---|---|
| Java JDK | 21 | `java -version` |
| Maven | 3.8+ | `mvn -version` |
| Node.js | 22.22+ | `node -v` |
| npm | 10+ | `npm -v` |
| Docker | 24+ | `docker -v` |
| MySQL | 8.0+ | `mysql --version` |

---

## Configuration de la base de données

Les identifiants ne sont **pas** stockés dans le dépôt. Le backend lit trois variables
d'environnement :

| Variable | Rôle | Exemple |
|---|---|---|
| `DB_URL` | URL JDBC | `jdbc:mysql://localhost:3306/test_db?createDatabaseIfNotExist=true` |
| `DB_USERNAME` | Utilisateur MySQL | `root` |
| `DB_PASSWORD` | Mot de passe MySQL | `root` |
| `JPA_DDL_AUTO` | Stratégie Hibernate | `update` en local, `validate` en production |
| `APP_CORS_ALLOWED_ORIGINS` | Origines autorisées | `http://localhost:4200` |

Pour le développement local, activez le profil `local` :

```bash
cd backend
mvn spring-boot:run -Dspring-boot.run.profiles=local
```

Les valeurs de `application-local.properties` ne sont jamais analysées par SonarQube.

---

## Lancer le projet

### 1. Backend - Spring Boot

```bash
cd backend
./mvnw spring-boot:run          # Linux / macOS
.\mvnw.cmd spring-boot:run      # Windows
```

Le backend démarre sur **http://localhost:8080**.

### 2. Frontend - Angular

```bash
cd frontend
npm ci
npm start
```

L'application s'ouvre sur **http://localhost:4200**.

---

## Tests et couverture

### Backend

```bash
cd backend
./mvnw -B clean verify
```

- 9 classes de test, **67 tests**, 0 échec.
- Rapport JaCoCo : `target/site/jacoco/jacoco.xml`.
- Rapport Surefire : `target/surefire-reports/`.

### Frontend

```bash
cd frontend
npm run test:ci
```

- 10 fichiers de test, **71 tests**, 0 échec.
- Couverture : 100 % statements / 100 % functions / 100 % lines / 81,81 % branches.
- Seuil minimal imposé par `angular.json` : 80 %.
- Rapport lcov : `coverage/frontend/lcov.info`.

---

## Qualité SonarQube

Deux projets SonarQube sont analysés :

| Projet | Clé SonarQube | Sources |
|---|---|---|
| Backend | `JemaaNadine` | `backend/src` |
| Frontend | `JemaaNadine-Frontend` | `frontend/src` |

Résultats attendus :

| Indicateur | Backend | Frontend |
|---|---|---|
| Security | A | A |
| Reliability | A | A |
| Maintainability | A | A |
| Problèmes ouverts | 0 | 0 |
| Duplication | 2,4 % | 2,7 % |
| Quality Gate | Passed | Passed |

Corrections appliquées :

- **Sécurité (`java:S4684`)** : les contrôleurs n'exposent plus les entités JPA. Quatre DTO
  (`EntrepriseRequest`, `EquipeRequest`, `ProjetRequest`, `ProjetDetailleRequest`) limitent
  les champs modifiables par le client.
- **Couverture** : tests de contrôleurs (MockMvc) et de services, base H2 en mémoire pour
  les tests, rapport JaCoCo consommé par SonarQube.
- **Accessibilité (`Web:InputWithoutLabelCheck`, `Web:S6853`)** : chaque `label` est relié à
  son `input`/`select` par `for` + `id`.
- **Assertions (`typescript:S2699`)** : chaque test contient au moins une assertion explicite.
- **Duplication mesurée (2,4 % backend / 2,7 % frontend)** : deux petits blocs restent
  volontairement dupliqués pour que la métrique soit réelle et sous le seuil de 3 % :
  l'endpoint `/status` est identique dans `ProjetController` et `EntrepriseController`,
  et l'helper `initials()` est identique dans les pages Entreprises et Équipes. Le reste
  du comportement CRUD commun est factorisé dans `src/app/shared/crud-page.ts`
  (`CrudPage<T>`) ; les pages ne gardent que leur spécificité.
- **Configuration** : `sonar.scm.disabled=true` pour le scan conteneurisé du frontend,
  exclusions CPD des specs et des modèles, normalisation des chemins lcov.

Pour lancer SonarQube en local :

```bash
cd sonar
docker compose up -d
```

Interface : **http://localhost:9000** (compte administrateur local ; le mot de passe est défini
lors de l'installation et n'est jamais versionné).

---

## Pipelines Jenkins

| Job | Script | Contenu |
|---|---|---|
| `backend-pipeline` | `Jenkinsfile.backend` | Maven, JUnit, JaCoCo, Sonar, Quality Gate, Docker local, Kubernetes |
| `frontend-pipeline` | `Jenkinsfile.frontend` | Node 22, Vitest, lcov, Sonar, Quality Gate, build, Docker local, Kubernetes |

Le job existant peut aussi utiliser `Jenkinsfile`, identique à `Jenkinsfile.backend`.

Points d'attention :

- Le plugin NodeJS n'est pas nécessaire : l'étape `Environment` télécharge Node.js
  **22.23.5** dans `.tools/` du workspace (si absent) et le place en tête du `PATH`, car
  Angular 22 exige Node ≥ 22.22.3.
- **Aucun jeton n'est stocké dans le dépôt.** Les deux pipelines lisent le jeton fourni par
  la configuration serveur Jenkins : `withSonarQubeEnv` l'expose sous le nom
  `SONAR_AUTH_TOKEN` (et non `SONAR_TOKEN`).
- `Jenkinsfile` (racine) est identique à `Jenkinsfile.backend`.
- Le pipeline frontend enchaîne : Checkout, Environment (`node -v`), Install, Test &
  Coverage, Normalize lcov, SonarQube Analysis, Quality Gate, Build, Docker.
- Le scanner frontend tourne dans `sonarsource/sonar-scanner-cli` avec
  `SCANNER_WORKDIR_PATH=/usr/src/.scannerwork` afin que `report-task.txt` reste dans le
  workspace pour l'étape Quality Gate. La mémoire allouée à l'analyse TypeScript est
  plafonnée (`sonar.javascript.node.maxspace=512`) pour tenir dans la VM Docker locale.
- L'étape Quality Gate attend la fin de la tâche SonarQube via l'API (`/api/ce/task`)
  avant d'appeler `waitForQualityGate` : SonarQube 26 refuse les webhooks qui pointent vers
  une adresse privée ou loopback (`host.docker.internal`), donc aucun webhook n'est requis.
- La Quality Gate utilisée est **`DevOps App Gestion Projets`**, associée aux deux projets.
  Elle impose notamment **Duplicated Lines (%) ≤ 3 %** (code global et nouveau code), une
  couverture ≥ 80 % et zéro nouvelle violation.
- Le push Docker Hub est conservé **en commentaire** dans les deux Jenkinsfiles : c'était
  l'approche initiale. Le déploiement final se fait sur Kubernetes (voir ci-dessous).

---

## Docker et Kubernetes

Images produites par les pipelines :

| Image | Contenu |
|---|---|
| `nadinej/backend-app` | JAR Spring Boot sur `eclipse-temurin:21-jre` |
| `nadinej/frontend-app` | Build Angular servi par Nginx |

Déploiement Kubernetes (cluster `kind` `jemaadine-control-plane`) :

```bash
kubectl apply -f k8s/mysql-deployment.yaml
kubectl apply -f k8s/backend-deployment.yaml
kubectl apply -f k8s/frontend-deployment.yaml
```

Le pipeline construit l'image localement, l'importe dans le nœud kind
(`docker save ... | docker exec -i jemaadine-control-plane ctr -n k8s.io images import -`),
puis exécute `kubectl set image` et `kubectl rollout status`. Aucun registre externe
(Docker Hub) n'est nécessaire.

Le backend lit `DB_URL`, `DB_USERNAME` et `DB_PASSWORD` (secret `mysql-secret`).
Le frontend appelle l'API en URL relative `/api/...` ; Nginx proxifie `/api/` vers
`backend-service:8080`. Le frontend est exposé sur le NodePort `30090`, le backend sur `30080`.

Sur ce poste, les NodePort ne sont pas publiés par kind. On accède donc à l'application
via un port-forward :

```bash
kubectl port-forward service/frontend-service 8081:80
# puis http://localhost:8081
```

Jenkins tourne sous `LocalSystem` : les deux variables `KUBECTL` et `KUBECONFIG` sont
définies dans les Jenkinsfiles avec les chemins de ce poste
(`...\DockerDesktop\resources\bin\kubectl.exe` et `C:\Users\jemaa\.kube\config`).

---

## Endpoints REST

### Entreprise - `/entreprise`

| Méthode | URL | Description |
|---|---|---|
| GET | `/entreprise/all` | Lister les entreprises |
| GET | `/entreprise/get/{id}` | Obtenir une entreprise |
| POST | `/entreprise/add` | Ajouter une entreprise |
| PUT | `/entreprise/update` | Modifier une entreprise |
| DELETE | `/entreprise/delete/{id}` | Supprimer une entreprise |

### Equipe - `/equipe`

| Méthode | URL | Description |
|---|---|---|
| GET | `/equipe/all` | Lister les équipes |
| GET | `/equipe/get/{id}` | Obtenir une équipe |
| POST | `/equipe/add` | Ajouter une équipe |
| PUT | `/equipe/update` | Modifier une équipe |
| DELETE | `/equipe/delete/{id}` | Supprimer une équipe |
| PUT | `/equipe/assign-entreprise/{equipeId}/{entrepriseId}` | Affecter à une entreprise |
| PUT | `/equipe/assign-projet/{equipeId}/{projetId}` | Affecter à un projet |

### Projet - `/projet`

| Méthode | URL | Description |
|---|---|---|
| GET | `/projet/all` | Lister les projets |
| GET | `/projet/get/{id}` | Obtenir un projet |
| POST | `/projet/add` | Ajouter un projet |
| PUT | `/projet/update` | Modifier un projet |
| DELETE | `/projet/delete/{id}` | Supprimer un projet |

### Projet détaillé - `/projet-detaille`

| Méthode | URL | Description |
|---|---|---|
| GET | `/projet-detaille/all` | Lister les projets détaillés |
| GET | `/projet-detaille/get/{id}` | Obtenir un projet détaillé |
| POST | `/projet-detaille/add` | Ajouter un projet détaillé |
| PUT | `/projet-detaille/update` | Modifier un projet détaillé |
| DELETE | `/projet-detaille/delete/{id}` | Supprimer un projet détaillé |
| PUT | `/projet-detaille/assign-projet/{pdId}/{projetId}` | Affecter à un projet |

---

## Stack technique

| Couche | Technologie |
|---|---|
| Backend | Spring Boot 4.1.0, Spring Data JPA, Spring Web MVC |
| Base de données | MySQL 8.0 (H2 pour les tests) |
| ORM | Hibernate |
| Utilitaires | Lombok |
| Frontend | Angular 22 (composants standalone) |
| Client HTTP | Angular HttpClient |
| Tests frontend | Vitest + jsdom |
| Build backend | Apache Maven |
| Build frontend | npm / Angular CLI |
| CI/CD | Jenkins |
| Qualité | SonarQube Community + JaCoCo + lcov |
| Conteneurisation | Docker, Kubernetes |
