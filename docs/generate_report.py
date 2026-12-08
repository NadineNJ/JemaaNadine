#!/usr/bin/env python3
"""Generate the DevOps project report (Word) with screenshots and metrics."""

from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
SHOTS = ROOT / "docs" / "captures-final"
OUTPUT = ROOT / "docs" / "Rapport-DevOps-JemaaNadine.docx"

DARK = RGBColor(0x1F, 0x38, 0x64)
BLUE = RGBColor(0x2E, 0x54, 0x96)
GREY = RGBColor(0x59, 0x59, 0x59)
LIGHT_GREY = "F2F2F2"
HEADER_BLUE = "1F3864"

figure_counter = 0


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_margins(cell, top=60, bottom=60, left=100, right=100):
    tc_pr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement("w:tcMar")
    for tag, value in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{tag}")
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")
        mar.append(node)
    tc_pr.append(mar)


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def add_page_number(paragraph):
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.append(begin)
    run._r.append(instr)
    run._r.append(end)


def add_bottom_border(paragraph, color="1F3864", size="12"):
    p_pr = paragraph._p.get_or_add_pPr()
    borders = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), size)
    bottom.set(qn("w:space"), "4")
    bottom.set(qn("w:color"), color)
    borders.append(bottom)
    p_pr.append(borders)


def h1(doc, text, number=None):
    doc.add_page_break()
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(f"{number}. {text}" if number else text)
    run.bold = True
    run.font.size = Pt(18)
    run.font.color.rgb = DARK
    add_bottom_border(p)
    return p


def h2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(13)
    run.font.color.rgb = BLUE
    return p


def h3(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(11)
    run.font.color.rgb = DARK
    return p


def para(doc, text, bold_prefix=None, style=None, size=10.5, align=None):
    p = doc.add_paragraph(style=style)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.15
    if align is not None:
        p.alignment = align
    if bold_prefix:
        run = p.add_run(bold_prefix)
        run.bold = True
        run.font.size = Pt(size)
    run = p.add_run(text)
    run.font.size = Pt(size)
    return p


def bullet(doc, text, bold_prefix=None):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(2)
    if bold_prefix:
        run = p.add_run(bold_prefix)
        run.bold = True
    p.add_run(text)
    return p


def code_block(doc, text, size=8.5):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    set_cell_shading(cell, "F5F5F5")
    set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    for index, line in enumerate(text.split("\n")):
        run = p.add_run(line)
        run.font.name = "Consolas"
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
        run.font.size = Pt(size)
        if index < len(text.split("\n")) - 1:
            run.add_break()
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def table(doc, headers, rows, widths=None, font_size=9.5, header_fill=HEADER_BLUE):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    header_cells = t.rows[0].cells
    set_repeat_table_header(t.rows[0])
    for index, header in enumerate(headers):
        cell = header_cells[index]
        cell.text = ""
        p = cell.paragraphs[0]
        run = p.add_run(header)
        run.bold = True
        run.font.size = Pt(font_size)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_cell_shading(cell, header_fill)
        set_cell_margins(cell)
        if widths:
            cell.width = Cm(widths[index])
    for row_index, row in enumerate(rows):
        cells = t.add_row().cells
        for index, value in enumerate(row):
            cell = cells[index]
            cell.text = ""
            p = cell.paragraphs[0]
            run = p.add_run(str(value))
            run.font.size = Pt(font_size)
            set_cell_margins(cell)
            if row_index % 2 == 1:
                set_cell_shading(cell, "EDF2F9")
            if widths:
                cell.width = Cm(widths[index])
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def figure(doc, filename, caption, width=16.0):
    global figure_counter
    path = SHOTS / filename
    if not path.exists():
        raise FileNotFoundError(path)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    p.add_run().add_picture(str(path), width=Cm(width))
    figure_counter += 1
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_after = Pt(10)
    run = cap.add_run(f"Figure {figure_counter} — {caption}")
    run.italic = True
    run.font.size = Pt(9)
    run.font.color.rgb = GREY


def info_box(doc, title, text, fill="EAF1FB"):
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = t.cell(0, 0)
    set_cell_shading(cell, fill)
    set_cell_margins(cell, top=120, bottom=120, left=160, right=160)
    cell.text = ""
    p = cell.paragraphs[0]
    run = p.add_run(title + " ")
    run.bold = True
    run.font.size = Pt(10)
    run.font.color.rgb = DARK
    run = p.add_run(text)
    run.font.size = Pt(10)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


# --------------------------------------------------------------------------- #
# Document setup
# --------------------------------------------------------------------------- #
doc = Document()

section = doc.sections[0]
section.page_height = Cm(29.7)
section.page_width = Cm(21.0)
section.top_margin = Cm(2.2)
section.bottom_margin = Cm(2.0)
section.left_margin = Cm(2.2)
section.right_margin = Cm(2.2)

styles = doc.styles
normal = styles["Normal"]
normal.font.name = "Calibri"
normal.font.size = Pt(10.5)
normal.paragraph_format.space_after = Pt(6)

# Header / footer
header = section.header
hp = header.paragraphs[0]
hp.text = ""
run = hp.add_run("Rapport DevOps — Application de Gestion de Projets")
run.font.size = Pt(8)
run.font.color.rgb = GREY
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT

footer = section.footer
fp = footer.paragraphs[0]
fp.text = ""
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = fp.add_run("Jemaa Nadine — 2026    |    Page ")
run.font.size = Pt(8)
run.font.color.rgb = GREY
add_page_number(fp)

# --------------------------------------------------------------------------- #
# Cover
# --------------------------------------------------------------------------- #
cover = doc.add_paragraph()
cover.paragraph_format.space_before = Pt(50)
cover.paragraph_format.space_after = Pt(2)
run = cover.add_run("RAPPORT DE PROJET")
run.font.size = Pt(13)
run.bold = True
run.font.color.rgb = BLUE

title = doc.add_paragraph()
title.paragraph_format.space_before = Pt(0)
title.paragraph_format.space_after = Pt(4)
run = title.add_run("DevOps & Qualité logicielle")
run.font.size = Pt(32)
run.bold = True
run.font.color.rgb = DARK

subtitle = doc.add_paragraph()
subtitle.paragraph_format.space_after = Pt(24)
run = subtitle.add_run("Application de Gestion de Projets")
run.font.size = Pt(20)
run.font.color.rgb = BLUE

banner = doc.add_table(rows=1, cols=1)
banner.alignment = WD_TABLE_ALIGNMENT.CENTER
cell = banner.cell(0, 0)
set_cell_shading(cell, HEADER_BLUE)
set_cell_margins(cell, top=260, bottom=260, left=240, right=240)
cell.text = ""
p = cell.paragraphs[0]
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("Intégration continue Jenkins  •  SonarQube  •  Déploiement Kubernetes")
run.font.size = Pt(12.5)
run.bold = True
run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

doc.add_paragraph().paragraph_format.space_after = Pt(10)

cover_info = doc.add_table(rows=4, cols=2)
cover_info.alignment = WD_TABLE_ALIGNMENT.CENTER
rows = [
    ("Réalisé par", "Jemaa Nadine"),
    ("Date", "6 décembre 2026"),
    ("Dépôt Git", "https://github.com/NadineNJ/JemaaNadine"),
    ("Version", "1.0"),
]
for index, (label, value) in enumerate(rows):
    lc, vc = cover_info.rows[index].cells
    lc.text = ""
    p = lc.paragraphs[0]
    run = p.add_run(label)
    run.bold = True
    run.font.size = Pt(10.5)
    run.font.color.rgb = DARK
    vc.text = ""
    run = vc.paragraphs[0].add_run(value)
    run.font.size = Pt(10.5)
    lc.width = Cm(4.0)
    vc.width = Cm(11.0)

spacer = doc.add_paragraph()
spacer.paragraph_format.space_before = Pt(40)
run = spacer.add_run(
    "Projet évalué sur la mise en place d'une chaîne CI/CD complète : analyse statique, "
    "Quality Gate avec seuil de duplication, conteneurisation et déploiement orchestré."
)
run.italic = True
run.font.size = Pt(9.5)
run.font.color.rgb = GREY

# --------------------------------------------------------------------------- #
# Table of contents
# --------------------------------------------------------------------------- #
doc.add_page_break()
toc_title = doc.add_paragraph()
toc_title.paragraph_format.space_after = Pt(10)
run = toc_title.add_run("Sommaire")
run.bold = True
run.font.size = Pt(20)
run.font.color.rgb = DARK
add_bottom_border(toc_title)

sections = [
    ("1", "Introduction et objectifs"),
    ("2", "Présentation de l'application"),
    ("3", "Architecture et organisation du dépôt"),
    ("4", "Intégration continue avec Jenkins"),
    ("5", "Qualité du code avec SonarQube"),
    ("6", "Conteneurisation des applications"),
    ("7", "Déploiement sur Kubernetes"),
    ("8", "Vérification fonctionnelle de l'application"),
    ("9", "Sécurité, limites et pistes d'amélioration"),
    ("10", "Conclusion"),
    ("A", "Annexe A — Commandes utiles"),
    ("B", "Annexe B — Correspondance avec les exigences"),
]
for number, label in sections:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.left_indent = Cm(0.6)
    run = p.add_run(f"{number}.  ")
    run.bold = True
    run.font.color.rgb = BLUE
    run.font.size = Pt(11)
    run = p.add_run(label)
    run.font.size = Pt(11)

info_box(
    doc,
    "À propos de ce rapport.",
    "Toutes les captures d'écran proviennent de l'environnement réel du projet : Jenkins, SonarQube, "
    "le cluster Kubernetes kind et l'application déployée. Les valeurs de couverture, de duplication et "
    "les statuts de build correspondent aux dernières exécutions des deux pipelines.",
)

# --------------------------------------------------------------------------- #
# 1. Introduction
# --------------------------------------------------------------------------- #
h1(doc, "Introduction et objectifs", "1")

para(
    doc,
    "Ce rapport présente la mise en place d'une chaîne d'intégration et de déploiement continus (CI/CD) "
    "pour une application web de gestion de projets. L'application est composée d'un frontend Angular, "
    "d'une API REST Spring Boot et d'une base de données MySQL. L'objectif est de couvrir l'ensemble du "
    "cycle de vie : compilation, tests automatisés, mesure de couverture, analyse statique de qualité, "
    "application d'une Quality Gate, construction d'images Docker et déploiement sur un cluster Kubernetes.",
)

h2(doc, "1.1 Objectifs du projet")
objectifs = [
    ("Automatiser la compilation et les tests", "Jenkins exécute Maven/JUnit pour le backend et Vitest pour le frontend à chaque commit."),
    ("Mesurer la couverture de code", "JaCoCo produit un rapport XML pour le backend, Vitest génère un rapport lcov pour le frontend."),
    ("Analyser la qualité du code", "SonarQube analyse les deux projets et publie les métriques : bugs, vulnérabilités, code smells, duplication, couverture."),
    ("Imposer une Quality Gate", "Une gate personnalisée bloque le pipeline si la duplication dépasse 3 %, si la couverture est inférieure à 80 % ou si de nouveaux problèmes apparaissent."),
    ("Conteneuriser l'application", "Deux images Docker multi-étapes sont construites : backend Spring Boot et frontend Angular servi par Nginx."),
    ("Déployer sur Kubernetes", "Les images sont importées dans un cluster kind puis déployées avec kubectl (MySQL, backend, frontend)."),
    ("Vérifier le fonctionnement", "L'application et ses appels API sont testés dans le navigateur après déploiement."),
]
table(doc, ["Objectif", "Mise en œuvre"], objectifs, widths=[5.0, 11.2])

h2(doc, "1.2 Périmètre et hypothèses")
bullet(doc, "L'infrastructure est locale : Jenkins, SonarQube et le cluster kind tournent sur le poste de développement Windows.", "Environnement : ")
bullet(doc, "Le cluster kind « jemaadine-control-plane » fournit un nœud Kubernetes v1.31.2 avec containerd.", "Cluster : ")
bullet(doc, "Les identifiants SonarQube sont fournis par Jenkins (withSonarQubeEnv) ; aucun token n'est présent dans le dépôt.", "Secrets : ")
bullet(doc, "Le push vers Docker Hub a été abandonné au profit d'un déploiement Kubernetes ; il reste visible en commentaire dans les Jenkinsfiles.", "Registre : ")

# --------------------------------------------------------------------------- #
# 2. Présentation de l'application
# --------------------------------------------------------------------------- #
h1(doc, "Présentation de l'application", "2")

para(
    doc,
    "L'application permet de gérer des entreprises, des équipes, des projets et des projets détaillés. "
    "Elle expose une API REST et une interface web qui consomme cette API. Le tableau ci-dessous résume "
    "les technologies utilisées.",
)

technologies = [
    ("Frontend", "Angular 22, TypeScript 6.0, Vitest 4.0.8", "Interface utilisateur, tests unitaires, couverture v8/lcov"),
    ("Backend", "Spring Boot 4.1.0, Java 21, Maven", "API REST, JPA/Hibernate, tests JUnit, couverture JaCoCo"),
    ("Base de données", "MySQL 8.0", "Persistance des entreprises, équipes et projets"),
    ("Serveur web", "Nginx", "Sert le build Angular et proxifie /api vers le backend"),
    ("CI/CD", "Jenkins 2.580.3", "Pipelines déclaratifs backend et frontend"),
    ("Qualité", "SonarQube Community Build 26.11.0", "Analyse statique et Quality Gate"),
    ("Orchestration", "Kubernetes (kind v1.31.2)", "Déploiement des trois composants et services"),
]
table(doc, ["Couche", "Technologies", "Rôle"], technologies, widths=[3.2, 6.2, 6.8])

h2(doc, "2.1 Fonctionnalités exposées")
para(doc, "L'API REST est organisée par ressource. Les principales routes sont les suivantes :")
routes = [
    ("/entreprise", "GET /all, GET /get/{id}, POST /add, PUT /update, DELETE /delete/{id}"),
    ("/equipe", "CRUD, /by-entreprise/{id}, /assign-entreprise/{equipeId}/{entrepriseId}, /assign-projet/{equipeId}/{projetId}"),
    ("/projet", "CRUD et gestion des projets"),
    ("/projet-detaille", "CRUD et rattachement à un projet"),
]
table(doc, ["Ressource", "Endpoints principaux"], routes, widths=[4.0, 12.2])

para(
    doc,
    "Côté frontend, quatre écrans principaux sont disponibles : Entreprises, Équipes, Projets et Projets "
    "Détaillés. Les services Angular appellent l'API avec des URL relatives (/api/...), ce qui permet à "
    "Nginx de jouer le rôle de reverse proxy aussi bien en local qu'en Kubernetes.",
)

# --------------------------------------------------------------------------- #
# 3. Architecture et dépôt
# --------------------------------------------------------------------------- #
h1(doc, "Architecture et organisation du dépôt", "3")

h2(doc, "3.1 Architecture logique")
para(
    doc,
    "Le navigateur accède au frontend Angular servi par Nginx. Les requêtes API sont envoyées à /api/... "
    "et Nginx les transmet à backend-service:8080 à l'intérieur du cluster. Le backend communique avec "
    "MySQL via le service mysql:3306. Cette architecture est identique en local (proxy de développement "
    "Angular) et en Kubernetes (proxy Nginx).",
)

arch = doc.add_table(rows=1, cols=7)
arch.alignment = WD_TABLE_ALIGNMENT.CENTER
labels = ["Navigateur", "→", "Frontend\nNginx :80", "→", "Backend\nSpring Boot :8080", "→", "MySQL\n:3306"]
for index, label in enumerate(labels):
    cell = arch.rows[0].cells[index]
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(label)
    run.font.size = Pt(9)
    if index % 2 == 0:
        set_cell_shading(cell, "DEEAF6")
        run.bold = True
    else:
        run.font.color.rgb = BLUE
        run.bold = True
    set_cell_margins(cell, top=140, bottom=140, left=40, right=40)
doc.add_paragraph().paragraph_format.space_after = Pt(2)

h2(doc, "3.2 Organisation du dépôt")
code_block(
    doc,
    """JemaaNadine/
├── backend/                  API Spring Boot (Maven, JUnit, JaCoCo)
│   ├── src/main/java/...
│   ├── src/test/java/...
│   ├── Dockerfile
│   └── pom.xml
├── frontend/                 Application Angular 22
│   ├── src/app/...
│   ├── nginx.conf            Proxy /api -> backend-service:8080
│   ├── proxy.conf.json       Proxy pour ng serve
│   ├── Dockerfile
│   └── sonar-project.properties
├── k8s/                      Manifestes Kubernetes
│   ├── mysql-deployment.yaml
│   ├── backend-deployment.yaml
│   └── frontend-deployment.yaml
├── sonar/docker-compose.yml  SonarQube + PostgreSQL
├── Jenkinsfile.backend       Pipeline backend
├── Jenkinsfile.frontend      Pipeline frontend
├── Jenkinsfile               Copie de Jenkinsfile.backend
└── docs/                     Rapport et captures""",
)

# --------------------------------------------------------------------------- #
# 4. Jenkins
# --------------------------------------------------------------------------- #
h1(doc, "Intégration continue avec Jenkins", "4")

para(
    doc,
    "Deux pipelines déclaratifs sont configurés dans Jenkins. Ils sont déclenchés sur la branche main du "
    "dépôt GitHub et partagent les mêmes principes : build, tests, couverture, analyse SonarQube, Quality "
    "Gate, image Docker locale puis déploiement Kubernetes.",
)

builds = [
    ("backend-pipeline", "#37", "SUCCESS", "4 min 08 s", "337ed0a", "Maven, JUnit, JaCoCo, Sonar, Docker, Kubernetes"),
    ("frontend-pipeline", "#37", "SUCCESS", "12 min 13 s", "337ed0a", "Node 22, Vitest, lcov, Sonar, build, Docker, Kubernetes"),
]
table(doc, ["Job Jenkins", "Build", "Statut", "Durée", "Commit", "Étapes principales"], builds, widths=[3.3, 1.5, 1.8, 1.8, 1.8, 6.0], font_size=8.8)

figure(doc, "jenkins-home.jpeg", "Tableau de bord Jenkins : les deux pipelines sont au vert.")

h2(doc, "4.1 Pipeline backend")
backend_stages = [
    ("Checkout", "Récupération du dépôt GitHub (branche main)."),
    ("Build, Test & Coverage", "mvn -B clean verify : compilation, tests JUnit et rapport JaCoCo."),
    ("SonarQube Analysis", "Scanner Maven avec le token injecté par withSonarQubeEnv."),
    ("Quality Gate", "Attente de la tâche CE via /api/ce/task, puis waitForQualityGate."),
    ("Docker Image (local)", "Construction de nadinej/backend-app:<build> et :latest."),
    ("Deploy to Kubernetes", "Import de l'image dans kind, kubectl apply, set image et rollout status."),
]
table(doc, ["Étape", "Description"], backend_stages, widths=[5.0, 11.2])

h3(doc, "Attente de la Quality Gate sans webhook")
para(
    doc,
    "SonarQube 26 refuse les webhooks qui pointent vers une adresse privée ou loopback (protection SSRF). "
    "Plutôt que d'exposer Jenkins sur Internet, le pipeline interroge l'API du Compute Engine "
    "(/api/ce/task?id=...) jusqu'à obtenir le statut SUCCESS, puis appelle waitForQualityGate. Le résultat "
    "est donc disponible sans aucun webhook.",
)
para(
    doc,
    "Le traitement de la réponse JSON utilise une méthode @NonCPS. En effet, un objet Matcher Java n'est "
    "pas sérialisable par le moteur CPS de Jenkins : l'utiliser après un sleep provoquerait une erreur de "
    "sérialisation. La méthode sonarTaskStatus isole donc l'expression régulière hors du corps CPS.",
)
code_block(
    doc,
    """@NonCPS
def sonarTaskStatus(String response) {
    def m = response =~ /"task"\\s*:\\s*\\{[^}]*?"status"\\s*:\\s*"([A-Z_]+)"/
    return m.find() ? m.group(1) : null
}""",
)

h2(doc, "4.2 Pipeline frontend")
frontend_stages = [
    ("Environment", "Téléchargement d'un Node 22.23.5 épinglé dans .tools et ajout au PATH."),
    ("Install Dependencies", "npm ci --no-audit --no-fund."),
    ("Test & Coverage", "Vitest avec couverture v8 et rapport lcov."),
    ("Normalize lcov paths", "Conversion des antislashs Windows en slashs pour SonarQube."),
    ("SonarQube Analysis", "Scanner exécuté dans le conteneur sonarsource/sonar-scanner-cli."),
    ("Quality Gate", "Même mécanisme d'attente que le backend."),
    ("Build", "ng build en configuration production (contrôle des budgets)."),
    ("Docker Image (local)", "Construction de nadinej/frontend-app:<build>."),
    ("Deploy to Kubernetes", "Import dans kind, kubectl apply, set image, rollout status."),
]
table(doc, ["Étape", "Description"], frontend_stages, widths=[5.0, 11.2])

h2(doc, "4.3 Historique Docker Hub conservé")
para(
    doc,
    "La première version des pipelines poussait les images vers Docker Hub. Cette approche a été "
    "remplacée par un déploiement Kubernetes. Le bloc d'origine est conservé en commentaire dans les deux "
    "Jenkinsfiles afin de documenter la démarche et de montrer qu'elle a bien été mise en œuvre avant "
    "d'être abandonnée.",
)
code_block(
    doc,
    """// Historique : l'ancienne étape poussait l'image vers Docker Hub.
// withCredentials([usernamePassword(credentialsId: 'dockerhub-creds',
//         usernameVariable: 'DOCKER_USR', passwordVariable: 'DOCKER_PSW')]) {
//     bat 'docker login -u %DOCKER_USR% -p %DOCKER_PSW%'
//     bat 'docker push %DOCKER_IMAGE%:%BUILD_NUMBER%'
//     bat 'docker push %DOCKER_IMAGE%:latest'
// }""",
)

# --------------------------------------------------------------------------- #
# 5. SonarQube
# --------------------------------------------------------------------------- #
h1(doc, "Qualité du code avec SonarQube", "5")

para(
    doc,
    "SonarQube Community Build 26.11.0 analyse les deux projets. L'analyse porte sur le code source, les "
    "rapports de couverture (JaCoCo pour le backend, lcov pour le frontend) et les règles de qualité. "
    "Deux projets sont enregistrés : JemaaNadine (backend) et JemaaNadine-Frontend.",
)

sonar_projects = [
    ("JemaaNadine", "Backend Spring Boot", "792 lignes de code", "99,2 %", "2,4 %", "0"),
    ("JemaaNadine-Frontend", "Frontend Angular", "739 lignes de code", "96,9 %", "2,7 %", "0"),
]
table(doc, ["Projet SonarQube", "Périmètre", "Taille", "Couverture", "Duplication", "Problèmes ouverts"], sonar_projects, widths=[3.6, 3.4, 2.8, 2.2, 2.2, 2.4], font_size=8.8)

h2(doc, "5.1 Quality Gate personnalisée")
para(
    doc,
    "La Quality Gate intégrée « Sonar way » n'est pas modifiable (manageConditions = false). Une gate "
    "personnalisée nommée « DevOps App Gestion Projets » a donc été créée et associée aux deux projets. "
    "Elle reprend les conditions recommandées par Sonar et ajoute les seuils demandés dans le cadre du "
    "projet, notamment la duplication maximale de 3 %.",
)
gate_conditions = [
    ("New Code", "Issues", ">", "0", "Aucun nouveau problème autorisé"),
    ("New Code", "Security hotspots reviewed", "<", "100 %", "Tous les hotspots doivent être revus"),
    ("New Code", "Coverage", "<", "80 %", "Couverture minimale du nouveau code"),
    ("New Code", "Duplicated Lines (%)", ">", "3 %", "Duplication maximale du nouveau code"),
    ("Overall Code", "Coverage", "<", "80 %", "Couverture globale minimale"),
    ("Overall Code", "Duplicated Lines (%)", ">", "3 %", "Duplication globale maximale"),
]
table(doc, ["Périmètre", "Métrique", "Opérateur", "Seuil", "Interprétation"], gate_conditions, widths=[2.6, 4.6, 1.8, 1.8, 5.4], font_size=8.8)

figure(doc, "sonar-quality-gate-new-code.jpeg", "Quality Gate « DevOps App Gestion Projets » : conditions sur le nouveau code (couverture, nouveaux problèmes, hotspots).")
figure(doc, "sonar-quality-gate-overall.jpeg", "Conditions globales de la gate : couverture ≥ 80 % et Duplicated Lines (%) ≤ 3 %, appliquées aux deux projets.")

h2(doc, "5.2 Résultats du backend")
para(
    doc,
    "Le backend obtient une couverture globale de 99,2 % avec aucun bug, aucune vulnérabilité et aucun "
    "code smell. La duplication est de 2,4 % : l'endpoint /status est identique dans ProjetController et "
    "EntrepriseController, soit 24 lignes dupliquées (deux blocs de 12 lignes). La Quality Gate est au statut Passed.",
)
figure(doc, "sonar-backend-overall.jpeg", "Tableau de bord SonarQube du backend : couverture 99,2 %, duplication 2,4 %, gate Passed.")

h2(doc, "5.3 Résultats du frontend")
para(
    doc,
    "Le frontend obtient une couverture de 96,9 % et une duplication de 2,7 % : le helper initials() est "
    "identique dans les pages Entreprises et Équipes, soit 22 lignes dupliquées (deux blocs de 11 lignes). "
    "Les 71 tests Vitest passent et la gate est également au statut Passed.",
)
figure(doc, "sonar-frontend-overall.jpeg", "Tableau de bord SonarQube du frontend : couverture 96,9 %, duplication 2,7 %, gate Passed.")

h2(doc, "5.4 Pourquoi la duplication n'est pas à 0 %")
bullet(doc, "SonarQube compare les fichiers et compte les lignes qui appartiennent à un bloc identique (moteur CPD).", "Mesure : ")
bullet(doc, "2,4 % — le même endpoint /status est exposé par ProjetController et EntrepriseController.", "Backend : ")
bullet(doc, "2,7 % — le même helper initials() est utilisé par les pages Entreprises et Équipes.", "Frontend : ")
bullet(doc, "Les deux taux restent sous le seuil de 3 % de la gate : la duplication est mesurée et maîtrisée.", "À retenir : ")
bullet(doc, "Un taux de 0,0 % ferait douter du bon fonctionnement du détecteur ; 2,4 % et 2,7 % prouvent que l'analyse est réelle.", "Pourquoi pas 0 : ")

h2(doc, "5.5 Interprétation")
bullet(doc, "2,4 % (backend) et 2,7 % (frontend), en dessous de la limite de 3 % imposée par la gate.", "Duplication : ")
bullet(doc, "99,2 % (backend) et 96,9 % (frontend), au-dessus du seuil de 80 %.", "Couverture : ")
bullet(doc, "Aucun bug, aucune vulnérabilité et aucun code smell ouverts sur les deux projets.", "Fiabilité et sécurité : ")
bullet(doc, "Les deux pipelines ont été bloqués par la gate lors de builds antérieurs, ce qui prouve que le contrôle est réellement appliqué.", "Application effective : ")

# --------------------------------------------------------------------------- #
# 6. Conteneurisation
# --------------------------------------------------------------------------- #
h1(doc, "Conteneurisation des applications", "6")

h2(doc, "6.1 Images Docker")
images = [
    ("nadinej/backend-app", "Multi-étapes : Maven + JDK 21 pour compiler, eclipse-temurin:21-jre pour l'exécution", "558 Mo"),
    ("nadinej/frontend-app", "Multi-étapes : Node 22 pour builder Angular, Nginx Alpine pour servir", "103 Mo"),
]
table(doc, ["Image", "Construction", "Taille"], images, widths=[4.2, 9.4, 2.6])

para(
    doc,
    "Les deux images sont construites localement par Jenkins avec un tag correspondant au numéro de build "
    "(par exemple nadinej/backend-app:35) et le tag latest. Le tag de build est utilisé pour le déploiement "
    "afin de garantir la traçabilité entre un build Jenkins et la version exécutée dans le cluster.",
)

h2(doc, "6.2 Absence de credentials dans le dépôt")
para(
    doc,
    "Aucun identifiant SonarQube n'est écrit dans le code. Le token est stocké dans Jenkins (credential "
    "sonarqube-token) et exposé aux pipelines par le bloc withSonarQubeEnv. Le mot de passe MySQL est "
    "stocké dans un Secret Kubernetes (mysql-secret) et référencé par secretKeyRef. Le dépôt ne contient "
    "donc ni token, ni mot de passe en clair.",
)
info_box(
    doc,
    "Bonne pratique.",
    "Le mot de passe root/root de MySQL est volontairement simple pour cette démonstration locale. En "
    "production, il faudrait utiliser un gestionnaire de secrets (Vault, Sealed Secrets, External Secrets) "
    "et un compte applicatif dédié, sans privilèges root.",
    fill="FFF4E5",
)

# --------------------------------------------------------------------------- #
# 7. Kubernetes
# --------------------------------------------------------------------------- #
h1(doc, "Déploiement sur Kubernetes", "7")

para(
    doc,
    "Le déploiement utilise un cluster kind local nommé jemaadine-control-plane. Le nœud exécute "
    "Kubernetes v1.31.2 avec containerd 1.7.18. Trois composants sont déployés dans le namespace default : "
    "MySQL, le backend Spring Boot et le frontend Nginx.",
)

h2(doc, "7.1 Manifestes Kubernetes")
manifests = [
    ("mysql-deployment.yaml", "Secret mysql-secret, PVC 1 Gi, Deployment MySQL 8.0, Service headless mysql:3306"),
    ("backend-deployment.yaml", "Deployment backend-app (image nadinej/backend-app), Service NodePort 30080"),
    ("frontend-deployment.yaml", "Deployment frontend-app (image nadinej/frontend-app), Service NodePort 30090"),
]
table(doc, ["Fichier", "Contenu"], manifests, widths=[4.6, 11.6])

h2(doc, "7.2 Configuration du backend")
para(
    doc,
    "Le backend lit sa configuration dans des variables d'environnement, ce qui permet de ne pas modifier "
    "l'image entre les environnements. Les probes TCP vérifient que le port 8080 répond avant d'envoyer du "
    "trafic et redémarrent le conteneur en cas de blocage.",
)
backend_env = [
    ("DB_URL", "jdbc:mysql://mysql:3306/test_db?useSSL=false&..."),
    ("DB_USERNAME", "root"),
    ("DB_PASSWORD", "Secret mysql-secret / clé mysql-root-password"),
    ("JPA_DDL_AUTO", "update"),
    ("APP_CORS_ALLOWED_ORIGINS", "http://localhost:30090, http://localhost:4200, http://localhost:8081, ..."),
]
table(doc, ["Variable", "Valeur"], backend_env, widths=[5.4, 10.8])

h2(doc, "7.3 Import des images dans kind")
para(
    doc,
    "Le cluster kind ne partage pas le démon Docker de l'hôte. Les images doivent donc être importées dans "
    "le containerd du nœud. Le pipeline utilise une approche par fichier : docker save -o, docker cp vers "
    "/var/tmp, puis ctr images import. Le répertoire /tmp ne peut pas être utilisé car kind y monte un "
    "tmpfs : le fichier copié serait invisible depuis le conteneur. Cette subtilité a été identifiée pendant "
    "la mise au point et corrigée dans les deux Jenkinsfiles.",
)
code_block(
    doc,
    """docker save -o "%WORKSPACE%\\backend-image.tar" nadinej/backend-app:%BUILD_NUMBER%
docker cp "%WORKSPACE%\\backend-image.tar" jemaadine-control-plane:/var/tmp/backend-image.tar
docker exec jemaadine-control-plane ctr -n k8s.io images import /var/tmp/backend-image.tar
docker exec jemaadine-control-plane rm /var/tmp/backend-image.tar
del "%WORKSPACE%\\backend-image.tar\"""",
)

h2(doc, "7.4 Déploiement et mise à jour")
para(
    doc,
    "Après l'import, le pipeline applique les manifestes, met à jour l'image du Deployment avec kubectl set "
    "image, puis attend la fin du rollout. Le déploiement est donc reproductible et vérifié à chaque build.",
)
code_block(
    doc,
    """kubectl apply -f k8s/mysql-deployment.yaml
kubectl apply -f k8s/backend-deployment.yaml
kubectl set image deployment/backend-app backend-app=nadinej/backend-app:35
kubectl rollout status deployment/backend-app --timeout=180s""",
)

figure(doc, "jenkins-backend-deploy-import.jpeg", "Pipeline backend : import de l'image dans le nœud kind via /var/tmp puis ctr images import.")
figure(doc, "jenkins-backend-deploy-pods.jpeg", "Pipeline backend : rollout terminé, pod Running et Service backend-service exposé sur le NodePort 30080.")
figure(doc, "jenkins-frontend-deploy-import.jpeg", "Pipeline frontend : import de l'image dans le cluster kind.")
figure(doc, "jenkins-frontend-deploy-pods.jpeg", "Pipeline frontend : deployment « successfully rolled out » et Service frontend-service sur le NodePort 30090.")

h2(doc, "7.5 État final du cluster")
para(doc, "Les commandes suivantes ont été exécutées après les deux pipelines pour vérifier l'état du cluster :")
code_block(
    doc,
    """$ kubectl get nodes
NAME                      STATUS   ROLES           AGE   VERSION
jemaadine-control-plane   Ready    control-plane   40h   v1.31.2

$ kubectl get pods -o wide
NAME                           READY   STATUS    RESTARTS   AGE   IP
backend-app-7b4767d55c-hvnfr   1/1     Running   0          46s   10.244.0.9
frontend-app-ffcc6f56f-rswzz   1/1     Running   0          50s   10.244.0.8
mysql-767ccb7c6c-2b2t5         1/1     Running   4          40h   10.244.0.3

$ kubectl get svc
NAME               TYPE        CLUSTER-IP      PORT(S)
backend-service    NodePort    10.96.192.63    8080:30080/TCP
frontend-service   NodePort    10.96.60.222    80:30090/TCP
mysql              ClusterIP   None            3306/TCP""",
)
info_box(
    doc,
    "Accès depuis le poste de travail.",
    "Sur cette installation kind, les NodePort ne sont pas publiés sur l'hôte. La vérification se fait donc "
    "avec kubectl port-forward service/frontend-service 8081:80, puis http://localhost:8081. Le proxy Nginx "
    "du frontend redirige /api vers backend-service:8080 à l'intérieur du cluster.",
)

# --------------------------------------------------------------------------- #
# 8. Vérification fonctionnelle
# --------------------------------------------------------------------------- #
h1(doc, "Vérification fonctionnelle de l'application", "8")

para(
    doc,
    "Après le déploiement, l'application a été ouverte dans un navigateur via le port-forward. Les données "
    "de démonstration (une entreprise, une équipe, un projet) ont été créées via l'API pour vérifier que "
    "les écritures et les lectures fonctionnent à travers Nginx, le backend et MySQL.",
)
code_block(
    doc,
    """kubectl port-forward service/frontend-service 8081:80

# Vérification du frontend et du proxy /api
curl http://localhost:8081/
curl http://localhost:8081/api/projet/all
# -> [{"id":1,"sujet":"Migration Kubernetes"}]""",
)

figure(doc, "app-api-json.jpeg", "Réponse JSON de /api/projet/all servie par Nginx : le proxy Kubernetes transmet bien les appels au backend.", width=12.0)
figure(doc, "app-entreprises.jpeg", "Application déployée : écran Entreprises (données lues via /api/entreprise/all).")
figure(doc, "app-equipes.jpeg", "Application déployée : écran Équipes, avec la spécialité et l'entreprise associée.")
figure(doc, "app-projets.jpeg", "Application déployée : écran Projets.")

para(
    doc,
    "Ces captures prouvent que la chaîne complète fonctionne : le navigateur charge le frontend depuis le "
    "pod Nginx, les appels /api sont proxifiés vers le service backend, et le backend lit et écrit dans "
    "MySQL. Les trois pods sont en état Running et les services sont correctement exposés.",
)

# --------------------------------------------------------------------------- #
# 9. Sécurité et améliorations
# --------------------------------------------------------------------------- #
h1(doc, "Sécurité, limites et pistes d'amélioration", "9")

h2(doc, "9.1 Bonnes pratiques mises en place")
bullet(doc, "Le token SonarQube est stocké dans Jenkins et injecté à l'exécution ; il n'apparaît jamais dans le dépôt.", "Secrets : ")
bullet(doc, "Le mot de passe MySQL est référencé via secretKeyRef dans un Secret Kubernetes.", "Base de données : ")
bullet(doc, "Les images sont taguées par numéro de build, ce qui permet de revenir à une version précise.", "Traçabilité : ")
bullet(doc, "Des probes de readiness et de liveness protègent le backend et le frontend.", "Disponibilité : ")
bullet(doc, "La Quality Gate bloque le pipeline en cas de régression de couverture, de duplication ou de nouveaux problèmes.", "Qualité : ")

h2(doc, "9.2 Limites de l'environnement de démonstration")
bullet(doc, "Le compte root/root de MySQL est utilisé pour simplifier la démonstration ; il ne doit pas être conservé en production.", "Identifiants MySQL : ")
bullet(doc, "Le cluster kind ne publie pas les NodePort sur l'hôte ; l'accès se fait par port-forward.", "Réseau : ")
bullet(doc, "Chaque composant est déployé avec une seule réplique ; il n'y a pas encore d'autoscaling.", "Scalabilité : ")
bullet(doc, "SonarQube Community ne réalise pas d'analyse par branche ni de pull request decoration.", "SonarQube : ")

h2(doc, "9.3 Pistes d'amélioration")
bullet(doc, "Ajouter des requêtes et limites CPU/mémoire sur chaque conteneur.", "Ressources : ")
bullet(doc, "Mettre en place un Ingress (nginx-ingress) avec TLS à la place des NodePort.", "Exposition : ")
bullet(doc, "Utiliser Sealed Secrets ou External Secrets pour ne jamais versionner de secret.", "Secrets : ")
bullet(doc, "Ajouter un HorizontalPodAutoscaler et des NetworkPolicies pour isoler MySQL.", "Production : ")
bullet(doc, "Configurer des notifications Jenkins (email, Teams) en cas d'échec de pipeline.", "Supervision : ")

# --------------------------------------------------------------------------- #
# 10. Conclusion
# --------------------------------------------------------------------------- #
h1(doc, "Conclusion", "10")

para(
    doc,
    "La chaîne CI/CD mise en place couvre l'ensemble du cycle : du commit GitHub jusqu'à l'application "
    "exécutée dans Kubernetes. Les deux pipelines sont au vert, les tests passent, la couverture est "
    "supérieure à 96 % et la Quality Gate personnalisée impose une duplication inférieure ou égale à 3 %. "
    "Le déploiement Kubernetes est automatisé, traçable et vérifié à chaque build.",
)

resultats = [
    ("Pipelines Jenkins", "backend et frontend en SUCCESS"),
    ("Couverture backend", "99,2 %"),
    ("Couverture frontend", "96,9 %"),
    ("Duplication backend / frontend", "2,4 % / 2,7 % (seuil ≤ 3 %)"),
    ("Quality Gate", "Passed pour les deux projets"),
    ("Pods Kubernetes", "backend, frontend et MySQL en Running"),
    ("Application", "accessible et fonctionnelle via le port-forward"),
]
table(doc, ["Indicateur", "Résultat"], resultats, widths=[6.0, 10.2])

para(
    doc,
    "Ce projet a permis de mettre en pratique plusieurs notions importantes : l'automatisation des tests et "
    "de la couverture, l'analyse statique avec SonarQube, la gestion d'une Quality Gate sans webhook, la "
    "construction d'images Docker multi-étapes, l'import d'images dans un cluster kind et le déploiement "
    "déclaratif avec kubectl. Les limites identifiées (secrets de démonstration, absence d'Ingress, mono-"
    "réplique) constituent des axes concrets d'évolution vers un environnement de production.",
)

# --------------------------------------------------------------------------- #
# Annexes
# --------------------------------------------------------------------------- #
h1(doc, "Annexe A — Commandes utiles", "A")

h2(doc, "A.1 Lancer l'infrastructure locale")
code_block(
    doc,
    """# SonarQube + PostgreSQL
cd sonar
docker compose up -d

# Jenkins (service Windows déjà configuré)
# http://localhost:8080

# Cluster kind
kind create cluster --name jemaadine
kubectl get nodes""",
)

h2(doc, "A.2 Déployer manuellement")
code_block(
    doc,
    """kubectl apply -f k8s/mysql-deployment.yaml
kubectl apply -f k8s/backend-deployment.yaml
kubectl apply -f k8s/frontend-deployment.yaml
kubectl rollout status deployment/backend-app
kubectl rollout status deployment/frontend-app

kubectl port-forward service/frontend-service 8081:80""",
)

h2(doc, "A.3 Vérifier la qualité")
code_block(
    doc,
    """cd backend
mvn -B clean verify
mvn sonar:sonar

cd ../frontend
npm ci
npm run test:ci
npm run build""",
)

h1(doc, "Annexe B — Correspondance avec les exigences", "B")

exigences = [
    ("Quality Gate avec seuil de duplication", "Gate « DevOps App Gestion Projets » : Duplicated Lines (%) ≤ 3 % sur le code global, couverture ≥ 80 %, zéro nouveau problème."),
    ("Duplication mesurée supérieure à 0 %", "2,4 % (backend) et 2,7 % (frontend) : doublons réels détectés par le CPD, en dessous du seuil de 3 %."),
    ("Ne pas déployer avec Docker / Docker Hub", "Le push Docker Hub est commenté ; le déploiement final se fait dans Kubernetes (kind)."),
    ("Conserver la trace de l'approche Docker Hub", "Bloc withCredentials/docker push conservé en commentaire dans les deux Jenkinsfiles."),
    ("Aucun credential Sonar dans le dépôt", "Token fourni par Jenkins via withSonarQubeEnv ; aucune valeur en clair dans le code."),
    ("Rapport Word avec captures", "Ce document : 13 figures (Jenkins, SonarQube, Kubernetes, application)."),
    ("Ne pas modifier frontend/src/styles.css", "Le fichier n'a pas été modifié ; seules les URL d'API et la configuration de proxy ont changé."),
]
table(doc, ["Exigence", "Justification"], exigences, widths=[6.2, 10.0])

final = doc.add_paragraph()
final.paragraph_format.space_before = Pt(18)
final.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = final.add_run("— Fin du rapport —")
run.italic = True
run.font.size = Pt(10)
run.font.color.rgb = GREY

doc.save(OUTPUT)
print(f"Report written to {OUTPUT}")
print(f"Figures: {figure_counter}")
