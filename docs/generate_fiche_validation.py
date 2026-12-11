# -*- coding: utf-8 -*-
"""Generate a short, easy-to-memorise validation sheet (French)."""

from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
SHOTS = ROOT / "docs" / "captures-final"
OUT = ROOT / "docs" / "Fiche-Validation-JemaaNadine.docx"

BLUE = RGBColor(0x1F, 0x4E, 0x79)
MID = RGBColor(0x2E, 0x74, 0xB5)
GREY = RGBColor(0x59, 0x59, 0x59)


def base_styles(doc):
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    pf = normal.paragraph_format
    pf.space_after = Pt(3)
    pf.space_before = Pt(0)
    pf.line_spacing = 1.05


def h1(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(9)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(15)
    r.font.color.rgb = BLUE
    return p


def h2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(5)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = MID
    return p


def para(doc, text, size=10.5, italic=False, bold=False, color=None, align=None):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.italic = italic
    r.bold = bold
    if color is not None:
        r.font.color.rgb = color
    return p


def bullet(doc, label, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(1.5)
    p.paragraph_format.left_indent = Cm(0.55)
    r = p.add_run(label)
    r.bold = True
    p.add_run(text)
    for run in p.runs:
        run.font.size = Pt(10.5)
    return p


def shade(cell, hex_fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tc_pr.append(shd)


def keep(text):
    """Non-breaking spaces before %, : and after » to avoid ugly line breaks."""
    return text.replace(" %", "\u00a0%").replace(" :", "\u00a0:")


def table(doc, headers, rows, widths, header_fill="1F4E79", size=9.5):
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = "Table Grid"
    hdr = t.rows[0]
    for i, head in enumerate(headers):
        cell = hdr.cells[i]
        cell.width = Cm(widths[i])
        cell.text = ""
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(head)
        r.bold = True
        r.font.size = Pt(size)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        shade(cell, header_fill)
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].width = Cm(widths[i])
            cells[i].text = ""
            p = cells[i].paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(keep(str(val)))
            r.font.size = Pt(size)
    return t


def note_box(doc, lines, fill="DEEAF6"):
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = t.rows[0].cells[0]
    cell.width = Cm(17.4)
    shade(cell, fill)
    cell.text = ""
    first = True
    for line in lines:
        p = cell.paragraphs[0] if first else cell.add_paragraph()
        first = False
        p.paragraph_format.space_after = Pt(1.5)
        p.paragraph_format.space_before = Pt(1.5)
        r = p.add_run(line)
        r.font.size = Pt(10.5)
    t.rows[0].cells[0].paragraphs[0].paragraph_format.space_before = Pt(2)
    return t


def image_pair(doc, left, right, cap_left, cap_right, width=8.15):
    t = doc.add_table(rows=2, cols=2)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for col, (img, cap) in enumerate(((left, cap_left), (right, cap_right))):
        cell = t.rows[0].cells[col]
        cell.width = Cm(width + 0.35)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(1)
        p.add_run().add_picture(str(SHOTS / img), width=Cm(width))
        cp = t.rows[1].cells[col].paragraphs[0]
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp.paragraph_format.space_after = Pt(3)
        r = cp.add_run(cap)
        r.italic = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = GREY
    return t


def image_one(doc, name, caption, width=11.5):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(1)
    p.add_run().add_picture(str(SHOTS / name), width=Cm(width))
    cp = doc.add_paragraph()
    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cp.paragraph_format.space_after = Pt(4)
    r = cp.add_run(caption)
    r.italic = True
    r.font.size = Pt(8.5)
    r.font.color.rgb = GREY


def build():
    doc = Document()
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.PORTRAIT
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(1.6)
    sec.bottom_margin = Cm(1.6)
    sec.left_margin = Cm(1.8)
    sec.right_margin = Cm(1.8)
    base_styles(doc)

    # ------------------------------------------------------------------ #
    # Title
    # ------------------------------------------------------------------ #
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run("FICHE DE VALIDATION — PROJET DEVOPS")
    r.bold = True
    r.font.size = Pt(19)
    r.font.color.rgb = BLUE

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run("Application de gestion de projets  •  Jemaa Nadine")
    r.font.size = Pt(11)
    r.font.color.rgb = GREY

    note_box(
        doc,
        [
            "Le projet en 10 secondes : une application web de gestion de projets "
            "(entreprises, équipes, projets). Interface Angular, API Spring Boot, base MySQL. "
            "Chaque modification est testée, analysée par SonarQube, transformée en image Docker "
            "puis déployée automatiquement par Jenkins sur Kubernetes.",
        ],
    )

    h1(doc, "1. Les 3 idées à retenir")
    bullet(doc, "CI/CD : ", "un push sur GitHub déclenche build, tests, analyse qualité et déploiement, sans intervention manuelle.")
    bullet(doc, "Qualité : ", "99,2 % et 96,9 % de couverture, 2,4 % et 2,7 % de duplication ; Quality Gate au vert.")
    bullet(doc, "Conteneurs : ", "deux images que l'on construit (backend, frontend) + MySQL, exécutées dans un cluster Kubernetes local (kind).")

    h2(doc, "Architecture en une ligne")
    para(
        doc,
        "Navigateur  →  frontend-app (Angular + Nginx, port 30090)  →  /api  →  "
        "backend-service (Spring Boot, port 30080)  →  MySQL (3306, avec volume).",
        bold=False,
    )
    para(
        doc,
        "Le frontend sert les pages et proxifie les appels /api vers le backend ; le backend lit et écrit dans MySQL. "
        "Les trois tournent dans Kubernetes.",
        size=9.5,
        italic=True,
        color=GREY,
    )

    h2(doc, "Les chiffres à citer")
    table(
        doc,
        ["Indicateur", "Backend", "Frontend"],
        [
            ["Tests automatisés", "69", "71"],
            ["Couverture", "99,2 %", "96,9 %"],
            ["Duplication", "2,4 %", "2,7 %"],
            ["Quality Gate", "OK", "OK"],
            ["Image Docker", "nadinej/backend-app", "nadinej/frontend-app"],
        ],
        [5.4, 6.0, 6.0],
    )

    # ------------------------------------------------------------------ #
    # Tools
    # ------------------------------------------------------------------ #
    h1(doc, "2. Rôle de chaque outil (une phrase chacun)")
    table(
        doc,
        ["Outil", "À quoi il sert"],
        [
            ["Git / GitHub", "Stocker le code et déclencher les pipelines à chaque push."],
            ["Jenkins", "Exécuter le pipeline : build, tests, Sonar, image Docker, déploiement."],
            ["SonarQube", "Analyser la qualité du code et bloquer si la Quality Gate échoue."],
            ["Docker", "Fabriquer les images : l'application + son environnement, prêtes à exécuter."],
            ["Kubernetes (kind)", "Exécuter les conteneurs, les redémarrer, les exposer et les mettre à jour."],
            ["MySQL", "Stocker les données dans un volume persistant."],
        ],
        [3.6, 13.8],
    )

    # ------------------------------------------------------------------ #
    # Pipeline
    # ------------------------------------------------------------------ #
    h1(doc, "3. Le pipeline Jenkins en 7 étapes")
    table(
        doc,
        ["Étape", "Ce qui se passe"],
        [
            ["1. Checkout", "Récupère le code de la branche main depuis GitHub."],
            ["2. Environnement", "Prépare Maven / Node.js 22 pour le build."],
            ["3. Tests + couverture", "JUnit + JaCoCo (backend), Vitest + lcov (frontend)."],
            ["4. SonarQube", "Analyse le code et envoie les résultats au serveur SonarQube."],
            ["5. Quality Gate", "Jenkins attend le verdict : si la gate échoue, le build s'arrête."],
            ["6. Image Docker", "Construit nadinej/backend-app:<n°> ou nadinej/frontend-app:<n°>."],
            ["7. Déploiement", "Importe l'image dans kind, met à jour le Deployment et attend le rollout."],
        ],
        [3.9, 13.5],
    )
    para(
        doc,
        "Chaîne CI/CD : 6 étapes sur 7 réalisées ; la supervision continue (Prometheus + Grafana) n'est pas incluse.",
        size=9.5,
        italic=True,
        color=GREY,
    )

    h2(doc, "Un test unitaire, c'est quoi ?")
    para(
        doc,
        "Un test qui vérifie une seule fonction ou classe, isolée, sans base de données ni réseau : rapide et reproductible.",
        size=10,
    )
    bullet(doc, "Backend : ", "JUnit 5 + Mockito ; les contrôleurs sont testés avec MockMvc (le service est simulé).")
    bullet(doc, "Frontend : ", "Vitest + jsdom ; les appels HTTP sont simulés (aucun vrai serveur).")
    bullet(doc, "Non utilisés : ", "tests d'intégration avec vraie base, tests E2E (navigateur), tests de charge ; la sécurité est couverte par l'analyse statique de SonarQube.")

    h2(doc, "Pourquoi 6 étapes (backend) et 10 (frontend) ?")
    para(
        doc,
        "Même squelette : tests → SonarQube → Quality Gate → image → déploiement. "
        "Maven enchaîne build + tests + couverture en une commande ; avec Node/Angular, chaque opération est une étape.",
        size=10,
    )
    bullet(doc, "Environnement : ", "Node 22 est téléchargé (Angular 22 l'exige) ; le JDK et Maven sont déjà installés sur Jenkins.")
    bullet(doc, "npm ci : ", "il n'y a pas de pom.xml pour récupérer les dépendances automatiquement.")
    bullet(doc, "Normalize lcov : ", "Vitest écrit des \\ dans le rapport ; SonarQube exige des /.")
    bullet(doc, "Build : ", "compilation Angular de production ; côté backend, le jar est déjà créé par Maven.")
    para(
        doc,
        "À retenir : 6 stages backend, 10 frontend, et les 3 dernières étapes sont identiques.",
        size=9.5,
        italic=True,
        color=GREY,
    )

    image_one(
        doc,
        "jenkins-home.jpeg",
        "Les deux pipelines Jenkins sont au vert : le build, les tests, la Quality Gate et le déploiement ont réussi.",
        width=10.8,
    )

    # ------------------------------------------------------------------ #
    # Docker + Kubernetes
    # ------------------------------------------------------------------ #
    h1(doc, "4. Docker et Kubernetes")
    bullet(doc, "Image : ", "le modèle figé de l'application (système + runtime + code).")
    bullet(doc, "Conteneur : ", "une image en cours d'exécution. Une image peut lancer plusieurs conteneurs.")

    h2(doc, "Les 3 images du projet")
    table(
        doc,
        ["Image", "Contenu", "Port"],
        [
            ["nadinej/backend-app", "Java 21 + le jar Spring Boot (eclipse-temurin:21-jre)", "8080"],
            ["nadinej/frontend-app", "Build Angular avec node:22-alpine, puis servi par nginx:alpine", "80"],
            ["mysql:8.0", "Base de données officielle + volume persistant", "3306"],
        ],
        [4.4, 11.5, 1.5],
    )
    para(
        doc,
        "Le frontend est une image multi-étapes : Node sert uniquement à compiler, l'image finale ne contient que Nginx "
        "et les fichiers statiques, donc elle reste légère.",
        size=9.5,
        italic=True,
        color=GREY,
    )

    h2(doc, "Comment l'image arrive dans Kubernetes")
    para(
        doc,
        "Pas de Docker Hub pour le déploiement : docker build  →  docker save  →  docker cp vers le nœud kind  →  "
        "ctr images import  →  kubectl set image  →  kubectl rollout status. Le push Docker Hub reste en commentaire "
        "dans les Jenkinsfiles.",
    )

    h2(doc, "Ce que Kubernetes apporte (au-delà du déploiement)")
    table(
        doc,
        ["Fonction", "Dans le projet"],
        [
            ["Deployment", "Garde 1 pod par application et le recrée s'il tombe."],
            ["Probes", "readiness + liveness : le trafic n'arrive que sur un pod prêt."],
            ["Service", "backend-service et mysql joignables par leur nom ; NodePort 30080 / 30090."],
            ["Rolling update", "Le nouveau pod démarre avant la suppression de l'ancien : pas de coupure."],
            ["Volume (PVC)", "mysql-pvc conserve les données de la base."],
            ["Secret", "mysql-secret stocke les identifiants de la base."],
        ],
        [3.8, 13.6],
    )

    h2(doc, "Lien avec l'atelier Kubernetes guidé")
    para(
        doc,
        "Mêmes objectifs et mêmes objets Kubernetes ; écarts assumés pour un déploiement automatisé :",
        size=10,
    )
    bullet(doc, "Identique : ", "3 Deployments + 3 Services, Secret, PVC 1 Gi, probes, NodePort, images importées dans kind, base interne (ClusterIP), API exposée sous /api.")
    bullet(doc, "Différent : ", "cluster kind (pas Minikube), namespace default (pas devops), 1 réplica, variables d'environnement au lieu de ConfigMap, PV dynamique au lieu de hostPath, nginx de production au lieu de ng serve, ports 30080 / 30090.")
    bullet(doc, "À dire : ", "le principe demandé est respecté (3 couches, DNS par nom de Service, persistance PVC, exposition NodePort) ; la différence vient de l'automatisation Jenkins.")

    image_pair(
        doc,
        "jenkins-backend-deploy-import.jpeg",
        "jenkins-frontend-deploy-pods.jpeg",
        "Import de l'image dans le nœud kind (docker cp puis ctr images import).",
        "Rollout terminé et Service frontend-service exposé sur le NodePort 30090.",
    )

    # ------------------------------------------------------------------ #
    # Sonar
    # ------------------------------------------------------------------ #
    h1(doc, "5. SonarQube et la qualité")
    para(
        doc,
        "Deux projets SonarQube : JemaaNadine (backend) et JemaaNadine-Frontend. "
        "La Quality Gate personnalisée « DevOps App Gestion Projets » impose 6 conditions :",
    )
    table(
        doc,
        ["Périmètre", "Condition"],
        [
            ["Nouveau code", "0 nouveau problème ; 100 % des hotspots revus ; couverture ≥ 80 % ; duplication ≤ 3 %."],
            ["Code global", "couverture ≥ 80 % ; duplication ≤ 3 %."],
        ],
        [3.6, 13.8],
    )

    h2(doc, "Pourquoi la duplication n'est pas à 0 % (la question piège)")
    bullet(doc, "Backend 2,4 % : ", "le même endpoint /status existe dans ProjetController et EntrepriseController (24 lignes = 2 blocs de 12).")
    bullet(doc, "Frontend 2,7 % : ", "le même helper initials() est utilisé dans les pages Entreprises et Équipes (22 lignes = 2 blocs de 11).")
    bullet(doc, "À répondre : ", "0 % ferait douter du détecteur ; 2,4 % et 2,7 % prouvent que la mesure est réelle et restent sous la limite de 3 %.")

    h2(doc, "État initial → état final (capture demandée)")
    para(
        doc,
        "Duplication frontend : 0 % au départ, pic à 3,1 % (Quality Gate échouée), puis 2,7 % après correction. "
        "Backend : 2,4 %. Courbe issue de l'onglet Activity de SonarQube.",
        size=10,
    )
    image_one(
        doc,
        "sonar-frontend-duplication-history.jpeg",
        "Activité SonarQube : 0 % → 3,1 % (gate échouée) → 2,7 % après correction.",
        width=13.2,
    )

    image_pair(
        doc,
        "sonar-backend-overall.jpeg",
        "sonar-frontend-overall.jpeg",
        "Backend : 99,2 % de couverture, 2,4 % de duplication, gate Passed.",
        "Frontend : 96,9 % de couverture, 2,7 % de duplication, gate Passed.",
    )
    image_pair(
        doc,
        "sonar-quality-gate-new-code.jpeg",
        "app-entreprises.jpeg",
        "Quality Gate : la duplication du nouveau code est limitée à 3 %.",
        "Application déployée : écran Entreprises (données servies par l'API).",
    )

    # ------------------------------------------------------------------ #
    # Q&A
    # ------------------------------------------------------------------ #
    h1(doc, "6. Questions probables et réponses courtes")
    qa = [
        ("C'est quoi le projet ?", "Une application de gestion de projets : CRUD pour les entreprises, les équipes et les projets."),
        ("Pourquoi Jenkins ?", "Pour automatiser : un push = build + tests + analyse + image + déploiement. Pas d'étape manuelle."),
        ("Image ou conteneur ?", "L'image est le modèle figé ; le conteneur est l'image en cours d'exécution."),
        ("Pourquoi deux images ?", "Un service = une image : une pour le frontend, une pour le backend. MySQL utilise l'image officielle."),
        ("Pourquoi Kubernetes ?", "Pour exécuter, redémarrer, exposer et mettre à jour les conteneurs sans coupure."),
        ("Pourquoi kind ?", "C'est un cluster Kubernetes local qui tourne dans Docker : gratuit et parfait pour la démonstration."),
        ("La gate sert à quoi ?", "À bloquer un build de mauvaise qualité. Elle a déjà bloqué des builds, donc elle est réellement appliquée."),
        ("Pourquoi la duplication ?", "Deux petits blocs identiques assumés (endpoint /status et helper initials), sous le seuil de 3 %."),
        ("Comment le front parle au back ?", "Nginx proxifie /api vers backend-service ; Kubernetes route vers le pod backend."),
        ("Où sont les données ?", "Dans MySQL, avec un volume persistant (mysql-pvc)."),
        ("Si le backend tombe ?", "Les probes le détectent et le Deployment recrée le pod automatiquement."),
        ("Pourquoi pas Docker Hub ?", "Déploiement 100 % local : l'image est importée directement dans kind. Le push Hub est gardé en commentaire."),
        ("Combien de tests ?", "140 : 69 backend (34 contrôleurs HTTP + 34 services + 1 contexte) et 71 frontend (44 pages + 22 services + 5 navbar/app)."),
        ("Que vérifient les tests ?", "Contrat HTTP (201/204/200/404), règles métier, comportement UI, appels HTTP. Par fonctionnalité : Projets 28, Entreprises 29, Équipes 41, Projets détaillés 36, commun 6."),
        ("Combien d'images ?", "4 : backend et frontend construites par nous, MySQL et SonarQube officielles ; seules les 2 nôtres sont publiées sur Docker Hub."),
        ("Combien de pods et de services ?", "3 pods (backend, frontend, mysql) et 3 services : frontend NodePort 30090, backend NodePort 30080, mysql ClusterIP interne."),
        ("Quel pod est exposé et comment ?", "Frontend sur 30090, backend sur 30080 (NodePort) ; MySQL n'est pas exposé. Démo : kubectl port-forward (kind sans mapping de ports)."),
        ("PVC ou pas ?", "PVC uniquement pour MySQL (mysql-pvc, 1 Gi, Bound) ; backend et frontend sont stateless."),
        ("Comment tester le déploiement ?", "kubectl get deploy/pods/svc, wget interne vers backend-service, suppression d'un pod (self-healing), navigateur via port-forward."),
        ("Le pipeline est-il automatique ?", "Oui : le webhook GitHub déclenche les deux pipelines à chaque push (Jenkins exposé par un tunnel ngrok). Vérifié : builds « Started by GitHub push », sans clic manuel."),
    ]
    table(doc, ["Question", "Réponse"], [[q, a] for q, a in qa], [5.2, 12.2], size=9)

    # ------------------------------------------------------------------ #
    # Pitch
    # ------------------------------------------------------------------ #
    h1(doc, "7. Le pitch à dire en 1 minute (à mémoriser)")
    note_box(
        doc,
        [
            "1. « Mon projet est une application de gestion de projets : entreprises, équipes et projets. »",
            "2. « Le frontend est en Angular, servi par Nginx ; le backend est en Spring Boot ; les données sont dans MySQL. »",
            "3. « Jenkins automatise tout : build, tests, analyse SonarQube, Quality Gate, image Docker et déploiement Kubernetes. »",
            "4. « Résultats : 99,2 % et 96,9 % de couverture, 2,4 % et 2,7 % de duplication, Quality Gate au vert. »",
            "5. « Les images sont construites par le pipeline puis importées dans le cluster kind, sans passer par Docker Hub. »",
            "6. « Kubernetes garde l'application disponible : redémarrage automatique, rolling update, services et volume pour la base. »",
        ],
        fill="E2EFDA",
    )

    h2(doc, "Si on te demande de montrer quelque chose")
    bullet(doc, "Jenkins : ", "les deux jobs verts (build + tests + gate + déploiement).")
    bullet(doc, "SonarQube : ", "les deux dashboards et la Quality Gate.")
    bullet(doc, "Déploiement : ", "l'import de l'image puis le rollout et le Service.")
    bullet(doc, "Application : ", "l'écran Entreprises qui prouve que l'application tourne.")

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    r = p.add_run("Phrase finale à retenir : Docker fabrique l'image, Kubernetes l'exécute et la maintient en vie, "
                  "Jenkins enchaîne le tout automatiquement, SonarQube garantit la qualité.")
    r.bold = True
    r.font.size = Pt(10.5)
    r.font.color.rgb = BLUE

    doc.save(OUT)
    print(f"Fiche écrite : {OUT}")


if __name__ == "__main__":
    build()
