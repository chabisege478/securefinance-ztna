# SecureFinance — Architecture ZTNA et détection avancée

## Présentation

SecureFinance est un projet académique de cybersécurité
réalisé dans le cadre du Master 2 Infrastructures Cloud
et Systèmes Distribués à Avignon Université.

Le projet consiste à concevoir une architecture Zero Trust
Network Access (ZTNA) pour une entreprise fictive du secteur
financier, associée à une infrastructure de supervision
et de détection des événements de sécurité.

## Objectifs

- Centraliser la gestion des identités.
- Mettre en place le SSO et l'authentification multifacteur.
- Contrôler les accès selon les groupes et le contexte.
- Sécuriser les communications côté client avec TLS.
- Centraliser les journaux de sécurité.
- Détecter les activités sur des honeypots isolés.
- Appliquer des mesures de durcissement Docker.

## Technologies utilisées

| Technologie | Fonction |
|---|---|
| Docker Compose | Orchestration des services |
| Keycloak | Gestion des identités, SSO et MFA |
| Pomerium | Proxy ZTNA et contrôle des accès |
| PostgreSQL | Persistance des données Keycloak |
| Nginx | Applications métier et honeypot Web/API |
| Grafana Alloy | Collecte des journaux |
| Loki | Centralisation des journaux |
| Grafana | Visualisation et alertes |
| Cowrie | Honeypot SSH |
| OpenSSL | Vérification TLS |
| Wireshark | Analyse passive du trafic réseau |

## Architecture
![Architecture ZTNA SecureFinance](docs/architecture.png)

Le laboratoire comprend 12 services Docker et 7 réseaux.

Les applications CRM, Finance et RH sont accessibles
via Pomerium selon les habilitations des utilisateurs.

Les journaux sont centralisés dans Loki et visualisés
avec Grafana. Deux honeypots isolés complètent
le dispositif de détection.

## Résultats

- Authentification MFA vérifiée sur deux comptes.
- SSO et contrôle des accès par groupe validés.
- Contrôle contextuel testé sur l'application Finance.
- Négociation TLS 1.3 confirmée côté client.
- Détection et journalisation des événements SSH et Web/API.
- Quatre règles d'alerte Grafana configurées.
- Isolation des honeypots vérifiée.
- Douze conteneurs sans mode privilégié.

## Reproduction du laboratoire

Prérequis :

- Linux ou machine virtuelle Debian
- Docker Engine
- Docker Compose
- Git

Le fichier .env.example présente les variables nécessaires.

Avant le démarrage, créer un fichier .env avec des valeurs
propres au nouvel environnement, générer ses certificats
locaux et configurer le realm, les utilisateurs et le client
OIDC dans Keycloak.

Une fois ces prérequis configurés :

    docker compose up -d

Les secrets, clés privées, sauvegardes et données
persistantes ne sont pas distribués dans ce dépôt.

## Limites

Il s'agit d'une preuve de concept académique réalisée
dans un laboratoire isolé, et non d'une infrastructure
de production.

## Auteurs

- Serge Chabi
- Abdoulaye Diallo

Master 2 — Infrastructures Cloud et Systèmes Distribués
Avignon Université — 2026-2027
