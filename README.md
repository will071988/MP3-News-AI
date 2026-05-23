# MP3 News AI (Monorepo)

Plataforma SaaS para gerar vídeos curtos de notícias (YouTube Shorts / TikTok), começando por política.

## Stack (base)
- Web: Next.js + TypeScript + Tailwind + shadcn/ui
- API: FastAPI + Python
- Banco: PostgreSQL
- Fila: Redis + Celery
- IA: OpenRouter (gateway de modelos)
- Vídeo: FFmpeg + MoviePy

## Estrutura
```
apps/
  web/                 # Next.js (UI)
  api/                 # FastAPI (BFF / API)
services/
  news-collector/      # coleta/normalização de notícias (crawler/APIs)
  ai-gateway/          # clientes OpenRouter + políticas de modelos
  script-engine/       # roteiro + fact-check heurístico + prompts
  video-engine/        # renderização (FFmpeg/MoviePy)
  voice-engine/        # TTS e mixagem
  publisher/           # publicação/agendamento e metadados
packages/
  prompts/             # prompts versionados
  agents/              # “agentes” (pipelines) reutilizáveis
  templates/           # templates (roteiro, cenas, legendas)
  branding/            # assets/marcas/paletas
docs/
  ARCHITECTURE.md
  ROADMAP.md
```

## Começando (dev)
1) Copie variáveis:
   - `copy .env.example .env`
2) Suba infraestrutura:
   - `docker compose up -d db redis`
3) Rode API e Worker (opções):
   - via Docker: `docker compose up --build api worker`
   - local: ver `apps/api/README.md`
4) Rode Web:
   - `pnpm -w install`
   - `pnpm --filter @mp3news/web dev`

## Documentação
- `docs/ARCHITECTURE.md`
- `docs/ROADMAP.md`

