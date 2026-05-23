# Arquitetura (v0)

## Visão geral
O MP3 News AI é um monorepo com:
- `apps/web`: UI e painel (Next.js)
- `apps/api`: API principal (FastAPI) e orquestração
- `services/*`: serviços “internos” (podem virar workers/microservices)
- `packages/*`: recursos compartilhados (prompts, templates, branding)

## Fluxo (MVP)
1) `news-collector` coleta/normaliza notícias -> persiste no Postgres
2) `script-engine` gera roteiro/estrutura de vídeo via `ai-gateway` (OpenRouter)
3) `voice-engine` gera narração (TTS futuro) e assets de áudio
4) `video-engine` renderiza vídeo curto (FFmpeg/MoviePy)
5) `publisher` prepara publicação (metadados, títulos, hashtags) e agenda

## Separação de responsabilidades
- `apps/api` expõe endpoints e dispara jobs (Celery) para pipelines.
- `services/*` contém a lógica de domínio por área (coleta, roteiro, vídeo etc.).
- `packages/prompts` versiona prompts e parâmetros (modelos, estilos, políticas).

## Componentes de infraestrutura
- Postgres: dados (usuários, projetos, fontes, roteiros, assets, jobs)
- Redis: broker/result backend do Celery e cache simples

## Convenções (iniciais)
- Python: `pyproject.toml` por app/serviço, import path `app.*` no `apps/api`.
- Web: `@mp3news/*` como escopo de pacotes.
- Config via `.env` e `docker-compose.yml` para dev.

