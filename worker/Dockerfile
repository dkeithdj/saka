FROM node:22-alpine

WORKDIR /app

RUN npm install -g pnpm@10.25.0

COPY package.json pnpm-lock.yaml ./
RUN pnpm install --frozen-lockfile

COPY src/ src/
COPY migrations/ migrations/

ENV DB_PATH=/data/saka.db
ENV PORT=8000

EXPOSE 8000

CMD ["pnpm", "start"]
