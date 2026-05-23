# Roadmap

## Fase 0 — Fundação (agora)
- Estrutura do monorepo
- `docker-compose` (Postgres + Redis + API + Worker + Web)
- Esqueleto da API (healthcheck + celery app)
- Esqueleto da Web (landing simples + setup Tailwind/shadcn)

## Fase 1 — MVP (política)
- Coletor: RSS + scraping básico + deduplicação
- Pipeline: notícia -> roteiro -> narração (placeholder) -> vídeo (template simples)
- Render: legendas, cortes, B-roll (placeholder), música (opcional)
- Export: arquivo final + storage local (depois S3)

## Fase 2 — Multiusuário
- Auth (email/OAuth), organizações, permissões
- Projetos, filas por usuário, limites de uso

## Fase 3 — Assinaturas
- Planos, billing, limites, webhooks, downgrade/upgrade

## Fase 4 — Publicação
- Integrações: YouTube/TikTok (onde possível) e agendamento
- Analytics: views, CTR, retenção (import/export)

