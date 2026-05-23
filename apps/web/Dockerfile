FROM node:20-alpine

WORKDIR /app

COPY package.json pnpm-workspace.yaml turbo.json /app/
COPY apps/web/package.json /app/apps/web/package.json

RUN corepack enable && pnpm -w install --frozen-lockfile=false

COPY apps/web /app/apps/web

WORKDIR /app/apps/web
EXPOSE 3000
CMD ["pnpm", "dev"]

