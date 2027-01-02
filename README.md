# ICIK Robot Brain API

![Illustration conceptuelle ICIK Robot Brain api / Concept artwork](assets/brain-api-hero.png)

*Concept illustration only; no operational product or security guarantee. / Illustration conceptuelle, sans produit opérationnel ni garantie de sécurité.*

**API contracts / Contrats API**

[English](#english) · [Français](#français)

## English

An Icikonshop Robotics initiative. ICIK Robot Brain aims to become a personalized, portable digital brain independent of physical robot hardware.

### Planned scope

Versioned API contracts, authorized conversation and capability discovery, consent-based memory portability, user-controlled access, device integration, event interfaces, synthetic examples, authentication, permissions, error handling and compatibility tests.

### Participation and status

Share requirements through [GitHub Issues](https://github.com/Icikonshop/icik-robot-brain-api/issues). Do not submit credentials, personal information, real memory exports or proprietary third-party code. Physical integrations require independent safety controls and explicit authorization.

Early-stage public presentation. No operational API, credentials, production endpoints or certified compatibility are announced. No manufacturer partnership is announced. Licensing remains under review; no open-source license is granted.

## Français

Une initiative d'Icikonshop Robotics. ICIK Robot Brain ambitionne de devenir un cerveau numérique personnel et portable, indépendant du matériel robotique.

### Périmètre envisagé

Contrats API versionnés, conversation autorisée et découverte des capacités, portabilité de la mémoire avec consentement, accès contrôlé par l'utilisateur, intégration des appareils, événements, exemples fictifs, authentification, permissions, gestion des erreurs et tests de compatibilité.

### Participation et statut

Proposez vos besoins via les [Issues GitHub](https://github.com/Icikonshop/icik-robot-brain-api/issues). Ne transmettez ni identifiants, ni données personnelles, ni exports réels de mémoire, ni code propriétaire tiers. Les intégrations physiques nécessitent des contrôles de sécurité indépendants et une autorisation explicite.

Présentation publique en phase initiale. Aucune API opérationnelle, aucun identifiant, endpoint de production ni compatibilité certifiée n'est annoncé. Aucun partenariat fabricant n'est annoncé. Les licences restent en étude ; aucune licence open source n'est accordée.

## Prototype / Brouillon v0.1.0

Draft v0.1.0 supplies an OpenAPI 3.1 document and an in-process Python mock with two operations: capability discovery and synthetic manifest shape validation. No HTTP listener, real endpoint or user authentication is implemented. No real memory or device data is accepted by the contract.

Le brouillon v0.1.0 fournit un document OpenAPI 3.1 et un mock Python en mémoire : découverte des capacités et validation de forme d’un manifeste fictif. Aucun serveur HTTP, endpoint réel ni authentification utilisateur n’est implémenté. Le contrat n’accepte pas les données réelles de mémoire ni de matériel.

Use an isolated Python environment / Utiliser un environnement Python isolé :

```sh
python -m pip install -r requirements.txt
python -c 'from mock_api import request; print(request("GET", "/v0/capabilities"))'
python -m unittest discover -s tests -v
```

[Local licensing / Licences](LICENSING.md) · [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md)

## Related projects / Projets associés

- [ICIK Robot Brain SDK](https://github.com/Icikonshop/icik-robot-brain-sdk)
- [ICIK Robot Brain PACKAGE](https://github.com/Icikonshop/icik-robot-brain-package)
- [ICIK Robotics Community](https://github.com/Icikonshop/icik-robotics-community)

## Community documents / Documents communautaires

- [CONTRIBUTING](https://github.com/Icikonshop/icik-robotics-community/blob/main/CONTRIBUTING.md)
- [CODE_OF_CONDUCT](https://github.com/Icikonshop/icik-robotics-community/blob/main/CODE_OF_CONDUCT.md)
- [SECURITY](https://github.com/Icikonshop/icik-robotics-community/blob/main/SECURITY.md)
- [GOVERNANCE](https://github.com/Icikonshop/icik-robotics-community/blob/main/GOVERNANCE.md)
- [LICENSING](https://github.com/Icikonshop/icik-robotics-community/blob/main/LICENSING.md)
- [ROADMAP](https://github.com/Icikonshop/icik-robotics-community/blob/main/ROADMAP.md)
- [SAFETY](https://github.com/Icikonshop/icik-robotics-community/blob/main/SAFETY.md)
- [PARTNERSHIPS](https://github.com/Icikonshop/icik-robotics-community/blob/main/PARTNERSHIPS.md)

© 2026–2027 Icikonshop SASU. See / Voir [LICENSING.md](LICENSING.md).
