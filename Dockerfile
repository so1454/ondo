FROM node:24-alpine AS build
WORKDIR /app
COPY package.json pnpm-lock.yaml ./
RUN npm install -g pnpm@11.25.0 && pnpm install --frozen-lockfile --ignore-scripts
COPY src ./src
COPY public ./public
COPY index.html vite.config.js ./
RUN pnpm run build
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY server.py .
COPY --from=build /app/dist ./dist
CMD ["python","-m","uvicorn","server:app","--host","0.0.0.0","--port","8111"]
