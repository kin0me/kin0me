<p align="center">
<picture>
  <source media="(max-width: 600px)" srcset="assets/hero-small.svg">
  <img src="assets/hero.svg" width="720" alt="Kinomé. I build and defend systems. AI takes the night shift. Servers rise in a field at night, a bud opens into an eye, and its light drops hostile packets.">
</picture>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/kinome"><img src="assets/button-linkedin.svg" height="40" alt="LinkedIn"></a>
  <a href="https://github.com/kin0me/aisoc"><img src="assets/button-aisoc.svg" height="40" alt="AI SOC"></a>
</p>

I build infrastructure from the network up: firewalls, servers, virtual machines, clusters, and the pipelines that ship to them. Then I defend it, and I work out which part of that job AI can do well without holding the keys.

## What I do

<p align="center">
<picture>
  <source media="(max-width: 600px)" srcset="assets/stack-small.svg">
  <img src="assets/stack.svg" width="720" alt="Four floors, built from the ground up. Network: firewalls, switching, routing. Compute: servers, virtualisation, cloud. Platform: Kubernetes, MySQL, CI/CD. Defence: security, agentic AI.">
</picture>
</p>

| | What I build and run | An example |
|---|---|---|
| **Networks** | Firewalls, switching and routing | [Firewall rules that isolate one infected machine](https://github.com/kin0me/aisoc/blob/main/docs/setup/2-opnsense.md) |
| **Servers** | Physical and virtual machines, and the services on them | [A locked-down Linux service](https://github.com/kin0me/aisoc/blob/main/relay/claude-relay.service) |
| **Cloud and containers** | Applications in containers, on Kubernetes and in the cloud | [A full backend in Docker Compose](https://github.com/kin0me/schulnetz2.0/blob/main/docker-compose.yml) |
| **Databases** | MySQL, and PostgreSQL in my own projects | [Row-level security for a grades app](https://github.com/kin0me/schulnetz2.0/blob/main/supabase/migrations/20260430195000_add_efz_tables.sql) |
| **CI/CD** | Pipelines that test, deploy and roll back | [The pipeline of a live website](https://github.com/kin0me/uid/blob/main/.github/workflows/uid-dev.yml) |
| **Security** | Detection, investigation and response | [An AI SOC for my homelab](https://github.com/kin0me/aisoc) |
| **Agentic AI** | AI that does useful work inside strict limits | [What the model may and may not do](https://github.com/kin0me/aisoc/blob/main/docs/security-model.md) |

## Kinomé

<p align="center">
<picture>
  <source media="(max-width: 600px)" srcset="assets/name-small.svg">
  <img src="assets/name.svg" width="720" alt="木の芽, ki no me: tree, of, bud. The character for bud alternates with the one for eye, which is also read me.">
</picture>
</p>

*Kinome* is a tree bud in Japanese, and more precisely the young shoot of the sanshō, the Japanese pepper tree. It is one of the first signs of spring. *Me* means bud, and it also sounds like the word for eye, so I think of it as the eye of the tree.

The sanshō has another habit I like: it grows thorns in pairs, right where the leaves begin. A soft bud, well defended.

## This branch is my year

<p align="center">
<picture>
  <source media="(max-width: 600px)" srcset="assets/year-small.svg">
  <img src="assets/year.svg" width="720" alt="A branch with one leaf per active week and one leaflet per contribution. Quiet weeks are small dormant buds.">
</picture>
</p>

## Languages

<p align="center">
<picture>
  <source media="(max-width: 600px)" srcset="assets/languages-small.svg">
  <img src="assets/languages.svg" width="720" alt="French, native. Swiss German, Baslerdütsch. English, preparing for C1. Standard German, a little.">
</picture>
</p>

## Off duty

<p align="center">
<picture>
  <source media="(max-width: 600px)" srcset="assets/hobbies-small.svg">
  <img src="assets/hobbies.svg" width="720" alt="Four small scenes: a lifter with a barbell, a drum under carnival confetti, a hiker on a mountain trail, and a camera taking a picture of a leaf.">
</picture>
</p>

I play percussion in a wind orchestra, and in a clique at carnival. Otherwise I am at the gym, on a trail, or behind a camera.

## Also growing

- [schulnetz2.0](https://github.com/kin0me/schulnetz2.0): grade tracking and semester simulation for Swiss ICT apprentices
- [uid](https://github.com/kin0me/uid): the website of the Union Instrumentale, the wind band of Delémont

## The attacker left a note for my AI

<p align="center">
<a href="https://github.com/kin0me/aisoc">
<picture>
  <source media="(max-width: 600px)" srcset="assets/incident-small.svg">
  <img src="assets/incident.svg" width="720" alt="Terminal replay of an incident. Wazuh raises rule 100210 on web-01, and the log contains a note telling the AI analyst to answer false positive. Claude answers true positive, critical, 95 percent sure, and ignores the note. Code validates the quarantine, and a human has to approve it.">
</picture>
</a>
</p>

This is a replay of the sample incident in [aisoc](https://github.com/kin0me/aisoc), the AI SOC I run in my homelab. The attack is staged, the analysis is a real answer from Claude. The model has no tools and can only propose. Plain code checks each proposal, and the heavy actions wait for me.

<p align="center">
<picture>
  <source media="(max-width: 600px)" srcset="assets/quotes-small.svg">
  <img src="assets/quotes.svg" width="720" alt="Quotes about security, reliability and persistence, in a new order every day.">
</picture>
</p>

<p align="center">Every image here is <a href="src">drawn by code</a> and redrawn each morning. No scripts, no trackers, no external widgets.</p>
