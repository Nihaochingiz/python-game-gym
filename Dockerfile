FROM node:24-bookworm-slim AS editor-build
WORKDIR /editor
COPY editor/package.json editor/package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY editor/main.js ./
RUN ./node_modules/.bin/esbuild main.js --bundle --format=esm --minify --outfile=/editor.bundle.js

FROM python:3.12-slim
WORKDIR /app
COPY study.py runner.py web.py curriculum.json references.json ./
COPY tasks ./tasks
COPY lessons ./lessons
COPY checks ./checks
COPY frontend ./frontend
COPY --from=editor-build /editor.bundle.js ./frontend/editor.bundle.js
RUN install -d -m 755 -o 65534 -g 65534 /exchange
